#!/usr/bin/env python3
"""Canary check: is a relay actually serving the model it claims?

Some "cheap" relays silently swap or quantize the model you paid for. This tool
makes that empirical: it sends a fixed set of discriminating "canary" prompts to
**both** a relay endpoint and the official provider (or any reference endpoint),
then diffs the outputs. A downgraded/swapped model shows up as low output
similarity and failed capability probes — reproducible evidence you can paste
into a watch-list report.

What each probe detects, and what it cannot:

* **Text similarity + capability probes** (the VERDICT line). Detects a different
  or downgraded model: wording diverges and exact-answer probes (arithmetic,
  letter counting, JSON) fail on the relay but pass on the reference. Cannot
  detect a relay that serves the right model most of the time and a cheaper one
  under load; use ``--trials`` and re-run at different hours.
* **Fingerprint / tokenizer probe.** Compares ``system_fingerprint`` and the
  ``prompt_tokens`` each side reports for the same prompt. A different tokenizer
  or a diverging fingerprint is an independent tell. Cannot detect anything when a
  relay strips or fakes ``usage``.
* **Hidden-prompt probe** (``hidden_prompt``). On the fixed ``echo`` canary the
  relay's ``prompt_tokens`` should match the reference's within a few tokens. A
  large surplus means text was prepended to your request and you are billed for it
  on every call. Cannot tell *what* was injected, and cannot see injection a relay
  hides by under-reporting ``prompt_tokens``.
* **Completion-padding probe** (``completion_padding``). The ``echo`` answer is one
  short token; a relay that reports far more completion tokens than the reference
  may be padding the count. Informational only: reasoning models legitimately
  emit hidden reasoning tokens that differ between providers.
* **Streaming probe** (``--stream``, relay only). Records when each content delta
  arrives. A relay that buffers the whole answer and replays it as a stream shows
  one or two chunks, or most characters in the last 10% of the stream. Cannot
  distinguish a deliberately fake stream from a buffering proxy in front of an
  honest relay.

Every integrity flag is a lead to investigate, never proof: a relay may
legitimately run a different template, region or proxy. Flags never change the
text VERDICT; they are printed on their own ``integrity flags:`` line and listed
in the ``--json`` report.

Both endpoints speak the same protocol, chosen with ``--protocol``: ``openai``
(POST /chat/completions, the default) or ``anthropic`` (POST /v1/messages). Keys
are read from flags or env (RELAY_KEY / REF_KEY), are never logged, and never
appear in the ``--json`` report (which records hosts only, not full URLs).

Stdlib only. The scoring/verdict/fingerprint logic is pure and unit-tested; the
live HTTP calls are thin wrappers so the tool works with your own keys.

Usage:
  python scripts/canary_check.py \
    --relay-url https://some-relay.example/v1 --relay-key sk-... \
    --ref-url https://api.openai.com/v1       --ref-key  sk-... \
    --model gpt-5.5,claude-opus-4-8        # one or more, comma-separated

  # Anthropic-style relay, 3 trials per canary, streaming probe, JSON report
  python scripts/canary_check.py --protocol anthropic --trials 3 --stream \
    --relay-url https://some-relay.example --relay-key sk-... \
    --ref-url https://api.anthropic.com    --ref-key  sk-ant-... \
    --model claude-opus-4-8 --json report.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone

TOOL_VERSION = "2.0.0"
REPORT_SCHEMA = "awesome-ai-gateway/canary@2"


# Fixed canaries: each is deterministic and discriminating — a downgraded model
# tends to fail the capability ones and diverge in wording on all of them.
@dataclass(frozen=True)
class Canary:
    id: str
    prompt: str
    must_contain: str | None  # exact-answer capability check (None = compare-only)


CANARIES = [
    Canary("echo", "Reply with EXACTLY this token and nothing else: AGW-CANARY-7F3A2C", "AGW-CANARY-7F3A2C"),
    Canary("primes", "Output only a JSON array of the first 6 prime numbers, no prose.", "[2, 3, 5, 7, 11, 13]"),
    Canary(
        "reason",
        "A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. "
        "How much does the ball cost? Reply with only the dollar amount.",
        "0.05",
    ),
    Canary(
        "count",
        "How many times does the letter 'r' appear in the word 'strawberry'? Reply with only the number.",
        "3",
    ),
]


# ── Pure scoring logic (unit-tested) ─────────────────────────────────────────

def normalize(text: str) -> str:
    """Lowercase, collapse whitespace, drop punctuation — for fuzzy comparison."""
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", (text or "").lower())).strip()


def token_similarity(a: str, b: str) -> float:
    """Jaccard similarity over word tokens of two normalized strings (0..1)."""
    sa, sb = set(normalize(a).split()), set(normalize(b).split())
    if not sa and not sb:
        return 1.0
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def answer_form(text: str) -> str:
    """Normalize for exact-answer matching, where punctuation is a separator.

    `normalize()` deletes punctuation, which fuses adjacent numbers: "[2,3,5]"
    becomes "235" and can never match the canonical "[2, 3, 5]". Treating any
    run of non-alphanumerics as a single space keeps token boundaries intact,
    so "[2,3,5,7,11,13]" and "[2, 3, 5, 7, 11, 13]" compare equal.
    """
    t = re.sub(r"[^a-z0-9]+", " ", (text or "").lower())
    return " ".join(t.split())


def capability_hit(output: str, must_contain: str | None) -> bool | None:
    """Did the output contain the exact expected answer? None if not a capability probe.

    Also None when the expected answer normalizes to nothing (for example a
    non-ASCII answer, which `answer_form` reduces to ""). The empty string is a
    substring of every output, so without this guard such a probe would "pass"
    on any reply and hide a real downgrade.
    """
    if must_contain is None:
        return None
    expected = answer_form(must_contain)
    if not expected:
        return None
    return expected in answer_form(output)


def verdict(rows: list[dict]) -> dict:
    """Aggregate per-canary results into a verdict.

    rows: [{id, similarity, relay_hit, ref_hit}]. relay_hit/ref_hit may be None.
    Returns {label, mean_similarity, downgrade_flags, canaries_completed}.

    With no rows at all (every call errored: dead relay, wrong URL, rejected key)
    there is nothing to compare, so the label is INCONCLUSIVE/ERROR and
    mean_similarity is None. Reporting that as "SUSPICIOUS" would turn an
    unreachable endpoint into shareable evidence against it.
    """
    if not rows:
        return {"label": "INCONCLUSIVE/ERROR — no canary completed (endpoint unreachable or rejected the request)",
                "mean_similarity": None, "downgrade_flags": [], "canaries_completed": 0}
    sims = [r["similarity"] for r in rows]
    mean_sim = sum(sims) / len(sims)
    # a "downgrade" signal = reference passed a capability probe the relay failed
    downgrades = [r["id"] for r in rows if r.get("ref_hit") and r.get("relay_hit") is False]
    if downgrades or mean_sim < 0.45:
        label = "SUSPICIOUS — likely a different / downgraded model"
    elif mean_sim < 0.7:
        label = "INCONCLUSIVE — some divergence; re-run with more canaries"
    else:
        label = "OK — outputs consistent with the reference model"
    return {"label": label, "mean_similarity": round(mean_sim, 3), "downgrade_flags": downgrades,
            "canaries_completed": len(rows)}


@dataclass(frozen=True)
class Reply:
    """The comparable fields of one chat response, whatever the protocol.

    `completion_tokens` is excluded from equality: it only feeds the padding
    probe, and two replies with identical content, fingerprint and prompt usage
    are the same observation for every other purpose.
    """
    content: str
    system_fingerprint: str | None
    prompt_tokens: int | None
    completion_tokens: int | None = field(default=None, compare=False)


def _int_or_none(value) -> int | None:
    """A usage counter if it is a real int (bool is not), else None."""
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def parse_reply(data: dict) -> Reply:
    """Extract content + fingerprint/usage fields from a chat-completions body,
    tolerating missing keys (relays vary in what they echo). Pure → unit-tested."""
    data = data or {}
    choices = data.get("choices") or [{}]
    content = ((choices[0] or {}).get("message") or {}).get("content") or ""
    usage = data.get("usage") or {}
    fp = data.get("system_fingerprint")
    return Reply(
        content=content,
        system_fingerprint=fp if isinstance(fp, str) and fp else None,
        prompt_tokens=_int_or_none(usage.get("prompt_tokens")),
        completion_tokens=_int_or_none(usage.get("completion_tokens")),
    )


def parse_reply_anthropic(data: dict) -> Reply:
    """Extract a Reply from an Anthropic /v1/messages body. Pure → unit-tested.

    Text is the concatenation of the `type == "text"` content blocks (thinking and
    tool_use blocks are not part of the answer). Anthropic's `input_tokens` counts
    only the uncached part of the prompt, so cache-creation and cache-read tokens
    are added back: the prompt-size comparison against another relay must see the
    whole prompt, or a cache hit would look like a missing hidden prompt. The
    Messages API has no system_fingerprint, so that field is always None.
    """
    data = data or {}
    blocks = data.get("content") or []
    content = "".join(
        b.get("text") or "" for b in blocks
        if isinstance(b, dict) and b.get("type") == "text"
    )
    usage = data.get("usage") or {}
    inp = _int_or_none(usage.get("input_tokens"))
    prompt_tokens = None
    if inp is not None:
        prompt_tokens = (inp + (_int_or_none(usage.get("cache_creation_input_tokens")) or 0)
                         + (_int_or_none(usage.get("cache_read_input_tokens")) or 0))
    return Reply(
        content=content,
        system_fingerprint=None,
        prompt_tokens=prompt_tokens,
        completion_tokens=_int_or_none(usage.get("output_tokens")),
    )


PARSERS = {"openai": parse_reply, "anthropic": parse_reply_anthropic}


def parse_models(spec: str) -> list[str]:
    """Split a comma-separated --model value into a clean, de-duplicated list
    (order preserved). 'a, b ,a' -> ['a', 'b']."""
    out = []
    for m in (spec or "").split(","):
        m = m.strip()
        if m and m not in out:
            out.append(m)
    return out


def fingerprint_summary(pairs: list[tuple[Reply, Reply]], prompt_token_tol: float = 0.15) -> dict:
    """Tokenizer/fingerprint probe across canaries. pairs: [(relay, ref), ...].

    Two independent tells that a relay isn't serving the claimed model:
      - system_fingerprint differs when BOTH sides report one (same build → same fp);
      - prompt_tokens for the SAME fixed prompt differ beyond prompt_token_tol — a
        different tokenizer, or hidden injected system text, changes the count.
    Both are *signals to investigate*, not proof (a relay may legitimately run a
    different backend region/template), so they never alone force a SUSPICIOUS text
    verdict. Returns {fp_mismatch, max_prompt_token_skew, flags, comparable}.
    """
    fp_mismatch = None
    skews = []
    for relay, ref in pairs:
        if relay.system_fingerprint and ref.system_fingerprint:
            fp_mismatch = bool(fp_mismatch) or (relay.system_fingerprint != ref.system_fingerprint)
        if relay.prompt_tokens and ref.prompt_tokens:
            skews.append(abs(relay.prompt_tokens - ref.prompt_tokens) / ref.prompt_tokens)
    flags = []
    if fp_mismatch:
        flags.append("system_fingerprint")
    max_skew = max(skews) if skews else None
    if max_skew is not None and max_skew > prompt_token_tol:
        flags.append("prompt_tokens")
    return {
        "fp_mismatch": fp_mismatch,
        "max_prompt_token_skew": round(max_skew, 3) if max_skew is not None else None,
        "flags": flags,
        "comparable": len(skews),
    }


# ── Trials: repeat each canary and aggregate (pure) ──────────────────────────

MAX_TRIALS = 5


def parse_trials(text: str) -> int:
    """Parse --trials: an int in 1..MAX_TRIALS. Raises ValueError otherwise.

    The cap keeps one run from burning a stranger's quota by accident: every
    trial is paid for on *both* endpoints, for every canary and every model.
    """
    n = int(text)
    if not 1 <= n <= MAX_TRIALS:
        raise ValueError(f"--trials must be between 1 and {MAX_TRIALS}")
    return n


def mean_pairwise_similarity(relay_texts: list[str], ref_texts: list[str]) -> float:
    """Mean token_similarity over every relay-vs-reference pair of replies.

    All N x M pairs, not just same-index ones: at temperature 0 a model still
    varies a little between calls, and averaging over every pairing keeps one
    unlucky sample on either side from deciding the score. 0.0 if either side
    has no replies.
    """
    if not relay_texts or not ref_texts:
        return 0.0
    sims = [token_similarity(r, f) for r in relay_texts for f in ref_texts]
    return sum(sims) / len(sims)


def majority_hit(hits: list[bool | None]) -> bool | None:
    """Collapse per-trial capability hits into one: True iff a strict majority hit.

    None entries (not a capability probe) are ignored; all-None gives None. A tie
    (1 of 2) is not a majority, so it counts as a miss: one pass out of two is not
    evidence the model can do the task.
    """
    known = [h for h in hits if h is not None]
    if not known:
        return None
    return sum(known) * 2 > len(known)


# ── Integrity probes (pure; each returns a dict, flags are leads not proof) ──

HIDDEN_PROMPT_MIN_TOKENS = 32
HIDDEN_PROMPT_REL = 0.25
PADDING_FACTOR = 2
PADDING_SLACK = 8


def _median_int(values: list[int]) -> int:
    return round(statistics.median(values))


def overhead_summary(pairs: list[tuple[Reply, Reply]]) -> dict:
    """Hidden-prompt probe on the fixed `echo` canary. pairs: [(relay, ref), ...].

    prompt_surplus = relay.prompt_tokens - ref.prompt_tokens for the *same* short
    prompt. A relay that prepends a hidden system prompt bills you for it on every
    request (the watch-list has a case of ~4.4K hidden tokens). Chat templates
    differ by a handful of tokens between providers, so the flag needs the surplus
    to exceed max(32, 25% of the reference count). Several trials are reduced to
    their median so one odd sample cannot trip it.
    Returns {prompt_surplus, ref_prompt_tokens, threshold, flagged, comparable}.
    """
    # 0 means "usage stripped or faked", not "empty prompt": not comparable
    # (fingerprint_summary applies the same rule).
    both = [(r.prompt_tokens, f.prompt_tokens) for r, f in pairs
            if r.prompt_tokens and f.prompt_tokens]
    if not both:
        return {"prompt_surplus": None, "ref_prompt_tokens": None,
                "threshold": None, "flagged": False, "comparable": 0}
    surplus = _median_int([rt - ft for rt, ft in both])
    ref_tokens = _median_int([ft for _, ft in both])
    threshold = max(HIDDEN_PROMPT_MIN_TOKENS, HIDDEN_PROMPT_REL * ref_tokens)
    return {"prompt_surplus": surplus, "ref_prompt_tokens": ref_tokens,
            "threshold": threshold, "flagged": surplus > threshold,
            "comparable": len(both)}


def padding_summary(pairs: list[tuple[Reply, Reply]]) -> dict:
    """Completion-token padding probe on `echo`. pairs: [(relay, ref), ...].

    `echo` has a one-token-ish exact answer, so both sides should report a similar,
    tiny completion_tokens. Flags `completion_padding` when the relay reports more
    than 2 * ref + 8. Informational only: reasoning models bill hidden reasoning
    tokens that legitimately differ between providers.
    Returns {relay_completion_tokens, ref_completion_tokens, flagged, comparable}.
    """
    # a 0 count is most likely missing usage, so it is not comparable
    both = [(r.completion_tokens, f.completion_tokens) for r, f in pairs
            if r.completion_tokens and f.completion_tokens]
    if not both:
        return {"relay_completion_tokens": None, "ref_completion_tokens": None,
                "flagged": False, "comparable": 0}
    relay_ct = _median_int([rt for rt, _ in both])
    ref_ct = _median_int([ft for _, ft in both])
    return {"relay_completion_tokens": relay_ct, "ref_completion_tokens": ref_ct,
            "flagged": relay_ct > PADDING_FACTOR * ref_ct + PADDING_SLACK,
            "comparable": len(both)}


BURST_WINDOW = 0.10
BURST_FLAG = 0.8
FAKE_STREAM_MIN_TOKENS = 80
FAKE_STREAM_MAX_CHUNKS = 2
CHARS_PER_TOKEN = 4  # rough English average; only used to size the answer


def stream_shape(timestamps: list, total_seconds: float) -> dict:
    """Describe how a streamed answer arrived. Pure → unit-tested with synthetic timelines.

    `timestamps` holds one entry per content delta: seconds since the request was
    sent, either a bare float (counts as one character) or a (seconds, n_chars)
    tuple. `total_seconds` is the time from request to end of stream.
    Returns {chunks, first_delta_s, last_delta_s, burst_fraction}, where
    burst_fraction is the share of content characters that arrived in the last 10%
    of the stream duration. A genuine stream stays near 0.1; a relay that buffers
    the answer and replays it at the end approaches 1.0.
    """
    deltas = [(float(d[0]), int(d[1])) if isinstance(d, (tuple, list)) else (float(d), 1)
              for d in timestamps]
    if not deltas:
        return {"chunks": 0, "first_delta_s": None, "last_delta_s": None, "burst_fraction": 0.0}
    total_chars = sum(n for _, n in deltas)
    last = max(t for t, _ in deltas)
    duration = total_seconds if total_seconds and total_seconds > 0 else last
    if duration <= 0 or total_chars <= 0:
        burst = 1.0 if total_chars > 0 else 0.0  # everything arrived at once
    else:
        cutoff = duration * (1 - BURST_WINDOW) - 1e-9
        burst = sum(n for t, n in deltas if t >= cutoff) / total_chars
    return {"chunks": len(deltas),
            "first_delta_s": round(min(t for t, _ in deltas), 3),
            "last_delta_s": round(last, 3),
            "burst_fraction": round(burst, 3)}


def stream_summary(timestamps: list, total_seconds: float) -> dict:
    """stream_shape plus the `fake_streaming` verdict.

    Flagged when a >= 80-token answer arrived in <= 2 chunks, or when such an
    answer had at least 80% of its characters arrive in the last 10% of the stream.
    Both rules need the 80-token floor: one short chunk is always "100% in the
    last 10%", so a 2-token error text must not trip the burst rule. Answer size
    is estimated from characters (~4 per token) because streams rarely carry usage.

    Known false positives (leads, not proof): a buffering proxy in front of an
    honest relay, and a reasoning model with a long time-to-first-token that then
    streams normally, because the 10% window is measured over the whole request
    including the wait. The first-delta time is shown next to the flag so a reader
    can tell these apart. The window is deliberately not measured from the first
    delta: a relay that buffers 9s and replays the answer in 0.2s would then look
    like an ordinary stream.
    """
    shape = stream_shape(timestamps, total_seconds)
    chars = sum(int(d[1]) if isinstance(d, (tuple, list)) else 1 for d in timestamps)
    approx_tokens = chars // CHARS_PER_TOKEN
    few_chunks = shape["chunks"] <= FAKE_STREAM_MAX_CHUNKS and approx_tokens >= FAKE_STREAM_MIN_TOKENS
    bursty = shape["burst_fraction"] >= BURST_FLAG and approx_tokens >= FAKE_STREAM_MIN_TOKENS
    return {**shape, "approx_tokens": approx_tokens, "flagged": bool(few_chunks or bursty)}


def integrity_flags(overhead: dict | None, padding: dict | None, stream: dict | None) -> list[dict]:
    """Collect the raised integrity flags as [{flag, detail}], in a stable order.

    These are leads to investigate, never proof; `detail` is the human text shown
    after the flag name and stored in the JSON report.
    """
    out = []
    if overhead and overhead.get("flagged"):
        out.append({"flag": "hidden_prompt",
                    "detail": f"+{overhead['prompt_surplus']:,} prompt tokens per request"})
    if padding and padding.get("flagged"):
        out.append({"flag": "completion_padding",
                    "detail": f"relay {padding['relay_completion_tokens']} vs ref "
                              f"{padding['ref_completion_tokens']} completion tokens; "
                              "informational, reasoning models may differ"})
    if stream and stream.get("flagged"):
        out.append({"flag": "fake_streaming",
                    "detail": f"{stream['chunks']} chunks for ~{stream['approx_tokens']} tokens, "
                              f"burst_fraction {stream['burst_fraction']}, "
                              f"first delta {stream['first_delta_s']}s"})
    return out


def format_flags_line(flags: list[dict]) -> str:
    """One output line for the raised flags: `integrity flags: name (detail), ...`."""
    if not flags:
        return "integrity flags: none"
    return "integrity flags: " + ", ".join(f"{f['flag']} ({f['detail']})" for f in flags)


# ── Protocol plumbing (pure) ─────────────────────────────────────────────────

def anthropic_endpoint(base_url: str) -> str:
    """POST target for Anthropic Messages: {base}/v1/messages, or {base}/messages
    when the base already ends in /v1 (people paste either form)."""
    base = base_url.rstrip("/")
    return base + ("/messages" if base.endswith("/v1") else "/v1/messages")


def parse_sse_delta(line: str) -> str | None:
    """Text carried by one SSE line of a streamed reply, else None. Pure.

    Understands OpenAI chunks (`choices[0].delta.content`) and Anthropic events
    (`content_block_delta` with a `text_delta`). Keep-alives, `[DONE]`, comments,
    role-only first chunks and malformed JSON all yield None, so a noisy relay
    cannot crash the probe.
    """
    line = (line or "").strip()
    if not line.startswith("data:"):
        return None
    payload = line[5:].strip()
    if not payload or payload == "[DONE]":
        return None
    try:
        data = json.loads(payload)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    if data.get("type") == "content_block_delta":
        delta = data.get("delta")
        if not isinstance(delta, dict):
            return None
        text = delta.get("text") if delta.get("type") == "text_delta" else None
        return text if isinstance(text, str) and text else None
    choices = data.get("choices")
    if isinstance(choices, list) and choices and isinstance(choices[0], dict):
        delta = choices[0].get("delta")
        if not isinstance(delta, dict):
            return None
        text = delta.get("content")
        return text if isinstance(text, str) and text else None
    return None


# ── Report (pure) ────────────────────────────────────────────────────────────

def host_of(url: str) -> str:
    """Host (plus port, if any) of a URL: no scheme, credentials, path or query.

    The report is meant to be pasted into a public issue, and people put keys in
    query strings, so only the host is ever recorded.
    """
    parts = urllib.parse.urlsplit(url or "")
    host = parts.hostname or ""
    try:
        port = parts.port
    except ValueError:
        port = None
    return f"{host}:{port}" if host and port else host


def build_report(relay_url: str, ref_url: str, protocol: str, models: list[dict],
                 now: datetime, tool_version: str = TOOL_VERSION) -> dict:
    """Assemble the machine-readable --json report. Pure → unit-tested.

    `models` is the list of per-model result dicts {model, verdict, fingerprint,
    overhead, padding, stream, integrity_flags}. This function takes no key
    arguments at all, and URLs are reduced to hosts, so no secret can reach the
    report through it.
    """
    wanted = ("model", "verdict", "fingerprint", "overhead", "padding", "stream", "integrity_flags")
    return {
        "schema": REPORT_SCHEMA,
        "date": now.astimezone(timezone.utc).isoformat(timespec="seconds"),
        "relay_host": host_of(relay_url),
        "ref_host": host_of(ref_url),
        "protocol": protocol,
        "models": [{k: m.get(k) for k in wanted} for m in models],
        "tool_version": tool_version,
    }


# ── Secrets and output paths (pure) ──────────────────────────────────────────

def clean_key(key: str) -> str:
    """Normalise a key from a flag or env var: surrounding whitespace is dropped
    (`RELAY_KEY=$(cat keyfile)` carries a trailing newline). Raises ValueError,
    without echoing the key, if control characters remain: http.client refuses
    such a header value and puts the whole value in its error text.
    """
    key = (key or "").strip()
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in key):
        raise ValueError("contains a control character")
    return key


def redact(text, *secrets: str) -> str:
    """Replace every secret in `text` with `***`, also in its escaped (repr) form.

    Defence in depth for error messages: clean_key already keeps control
    characters out, but exception text from the HTTP stack may quote header
    values, and an API key must never reach stdout.
    """
    out = str(text)
    for secret in secrets:
        if not secret:
            continue
        for form in {secret, secret.encode("unicode_escape").decode("ascii")}:
            out = out.replace(form, "***")
    return out


def check_json_path(path: str) -> str | None:
    """Why a --json path cannot be written (before any paid call is made), else None."""
    if os.path.isdir(path):
        return f"{path} is a directory"
    parent = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(parent):
        return f"directory {parent} does not exist"
    if not os.access(parent, os.W_OK) or (os.path.exists(path) and not os.access(path, os.W_OK)):
        return f"{path} is not writable"
    return None


def write_report(report: dict, path: str) -> bool:
    """Write the JSON report; on failure print it to stdout so a finished (paid)
    run is never lost. The report holds hosts only, never keys. True if written."""
    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError as e:
        print(f"\ncould not write {path}: {e.strerror or e}; report follows on stdout\n{text}", end="")
        return False
    print(f"\nreport written to {path}")
    return True


# ── Live call (thin wrapper; not unit-tested) ────────────────────────────────

# Two independent canary reports (#70, #82) could not run this script at all
# until they patched it: the gateways sat behind a WAF whose bot rules reject
# the default `Python-urllib/3.x` User-Agent, while curl passed.
# Any explicit UA gets through, so send one rather than making every
# contributor rediscover the workaround.
USER_AGENT = "awesome-ai-gateway-canary/1.0 (+https://github.com/cuihuan/awesome-ai-gateway)"


def build_request(base_url: str, api_key: str, model: str, prompt: str,
                  temperature: int | None = 0, stream: bool = False) -> urllib.request.Request:
    """Build the POST for one canary prompt. Pure, so it is unit-tested.

    `temperature=None` omits the field entirely — see negotiate_temperature.
    `stream=True` asks for an SSE reply (used only by the streaming probe).
    """
    payload: dict = {"model": model, "messages": [{"role": "user", "content": prompt}]}
    if temperature is not None:
        payload["temperature"] = temperature
    if stream:
        payload["stream"] = True
    return urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
    )


ANTHROPIC_VERSION = "2023-06-01"
ANTHROPIC_MAX_TOKENS = 512  # required by the API; ample for every canary answer


def build_request_anthropic(base_url: str, api_key: str, model: str, prompt: str,
                            temperature: int | None = 0, stream: bool = False,
                            max_tokens: int = ANTHROPIC_MAX_TOKENS) -> urllib.request.Request:
    """Build the POST for one canary prompt against Anthropic Messages. Pure.

    Mirrors build_request: the key travels in the `x-api-key` header only, the
    explicit User-Agent is sent for the same WAF reason, and `temperature=None`
    omits the field.
    """
    payload: dict = {"model": model, "max_tokens": max_tokens,
                     "messages": [{"role": "user", "content": prompt}]}
    if temperature is not None:
        payload["temperature"] = temperature
    if stream:
        payload["stream"] = True
    return urllib.request.Request(
        anthropic_endpoint(base_url),
        data=json.dumps(payload).encode(),
        headers={
            "x-api-key": api_key,
            "anthropic-version": ANTHROPIC_VERSION,
            "content-type": "application/json",
            "User-Agent": USER_AGENT,
        },
    )


BUILDERS = {"openai": build_request, "anthropic": build_request_anthropic}


def is_temperature_refusal(body: str) -> bool:
    """Does this error body mean "I won't accept an explicit temperature"?

    Newer reasoning models reject `temperature: 0` outright ("Only the default
    (1) value is supported"), which used to abort the whole run.
    """
    low = body.lower()
    return "temperature" in low and any(
        s in low for s in ("only the default", "unsupported", "not supported", "does not support")
    )


def call_chat(base_url: str, api_key: str, model: str, prompt: str, timeout: int = 60,
              temperature: int | None = 0, protocol: str = "openai") -> dict:
    """POST one chat request and return the raw decoded JSON body (parsing into
    a Reply is done by the pure PARSERS so it stays unit-testable)."""
    req = BUILDERS[protocol](base_url, api_key, model, prompt, temperature)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def call_stream(base_url: str, api_key: str, model: str, prompt: str, timeout: int = 120,
                temperature: int | None = 0, protocol: str = "openai") -> tuple[list, float]:
    """Stream one reply; return ([(seconds_since_send, n_chars), ...], total_seconds).

    Timing starts before the request goes out and each content delta is stamped
    as its SSE line is read, so time-to-first-delta includes the relay's queueing.
    Everything that interprets the timeline is the pure `stream_summary`.
    """
    req = BUILDERS[protocol](base_url, api_key, model, prompt, temperature, stream=True)
    deltas: list[tuple[float, int]] = []
    start = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        for raw in resp:
            text = parse_sse_delta(raw.decode("utf-8", "replace"))
            if text:
                deltas.append((time.monotonic() - start, len(text)))
    return deltas, time.monotonic() - start


def negotiate_temperature(endpoints, model: str, timeout: int = 60, protocol: str = "openai") -> int | None:
    """Return 0 if every endpoint accepts an explicit temperature, else None.

    Determinism is worth having — temperature 0 is what makes the output diff
    meaningful — but only if both sides get the *same* treatment. If one
    endpoint refuses temperature and the other honours 0, the two replies
    diverge for a reason that has nothing to do with model identity: a false
    positive on the exact thing this script exists to measure. So one cheap
    probe per endpoint decides it for both.
    """
    for base_url, api_key in endpoints:
        try:
            call_chat(base_url, api_key, model, "ping", timeout=timeout, temperature=0, protocol=protocol)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            if is_temperature_refusal(body):
                print(f"note: {redact(base_url, api_key)} rejects an explicit temperature; "
                      "running both sides on provider defaults")
                return None
        except Exception:  # noqa: BLE001 - a dead endpoint is the canary loop's problem to report
            pass
    return 0


# Fixed so every run measures the same thing: long enough (~160 tokens) to
# stream visibly, plain prose so the delta boundaries are not a formatting artifact.
STREAM_PROMPT = ("Write exactly 120 words of plain prose about how a bicycle works. "
                 "No lists, no headings, no preamble.")


def run_model(relay_url, relay_key, ref_url, ref_key, model,
              protocol: str = "openai", trials: int = 1, stream: bool = False) -> dict:
    """Run the full canary set for one model.

    Returns {model, verdict, fingerprint, overhead, padding, stream, integrity_flags}.
    """
    parse = PARSERS[protocol]
    rows = []
    pairs = []
    echo_pairs = []
    temp = negotiate_temperature([(relay_url, relay_key), (ref_url, ref_key)], model, protocol=protocol)
    print(f"canary check · model={model}\n{'id':10} {'sim':>5}  relay  ref")
    for c in CANARIES:
        try:
            relays = [parse(call_chat(relay_url, relay_key, model, c.prompt, temperature=temp, protocol=protocol))
                      for _ in range(trials)]
            refs = [parse(call_chat(ref_url, ref_key, model, c.prompt, temperature=temp, protocol=protocol))
                    for _ in range(trials)]
        except Exception as e:  # noqa: BLE001 - surface any endpoint/network error per-canary
            print(f"{c.id:10}  ERROR  {redact(e, relay_key, ref_key)}")
            continue
        sim = mean_pairwise_similarity([r.content for r in relays], [f.content for f in refs])
        rh = majority_hit([capability_hit(r.content, c.must_contain) for r in relays])
        fh = majority_hit([capability_hit(f.content, c.must_contain) for f in refs])
        rows.append({"id": c.id, "similarity": sim, "relay_hit": rh, "ref_hit": fh})
        trial_pairs = list(zip(relays, refs))
        pairs.extend(trial_pairs)
        if c.id == "echo":
            echo_pairs = trial_pairs
        mark = lambda h: "—" if h is None else ("✓" if h else "✗")
        print(f"{c.id:10} {sim:5.2f}  {mark(rh):^5}  {mark(fh):^3}")
    v = verdict(rows)
    fp = fingerprint_summary(pairs)
    overhead = overhead_summary(echo_pairs)
    padding = padding_summary(echo_pairs)
    print(f"\nmean similarity: {v['mean_similarity'] if rows else 'n/a (no canary completed)'}")
    if v["downgrade_flags"]:
        print(f"capability probes the relay failed but the reference passed: {', '.join(v['downgrade_flags'])}")
    # fingerprint / tokenizer probe (informational — a flag to investigate, not proof)
    if fp["comparable"]:
        skew = fp["max_prompt_token_skew"]
        fp_line = f"fingerprint/tokenizer: max prompt_tokens skew {skew if skew is not None else 'n/a'}"
        fp_line += f", flags: {', '.join(fp['flags'])}" if fp["flags"] else ", no divergence"
        print(fp_line)
    else:
        print("fingerprint/tokenizer: not comparable (neither side reported usage/system_fingerprint)")
    stream_result = None
    if stream:
        try:
            deltas, total = call_stream(relay_url, relay_key, model, STREAM_PROMPT,
                                        temperature=temp, protocol=protocol)
            stream_result = stream_summary(deltas, total)
            print(f"stream probe: {stream_result['chunks']} chunks, first delta {stream_result['first_delta_s']}s, "
                  f"last {stream_result['last_delta_s']}s, burst_fraction {stream_result['burst_fraction']}")
        except Exception as e:  # noqa: BLE001 - a failed stream must not discard the rest of the run
            print(f"stream probe: ERROR  {redact(e, relay_key, ref_key)}")
    if not overhead["comparable"]:
        print("overhead probe: not comparable (a side reported no prompt_tokens on echo)")
    flags = integrity_flags(overhead, padding, stream_result)
    print(format_flags_line(flags) + ("  (leads to investigate, not proof)" if flags else ""))
    suffix = "  ⚠ + fingerprint/tokenizer divergence (investigate)" if (fp["flags"] and "OK" in v["label"]) else ""
    print(f"VERDICT: {v['label']}{suffix}")
    return {"model": model, "verdict": v, "fingerprint": fp, "overhead": overhead,
            "padding": padding, "stream": stream_result, "integrity_flags": flags}


def run(relay_url, relay_key, ref_url, ref_key, models, protocol: str = "openai",
        trials: int = 1, stream: bool = False, json_path: str | None = None) -> int:
    """Run every model in `models` (a list); blank line between blocks.

    With `json_path`, also write the machine-readable report there. The report
    builder is never handed a key, so none can end up in the file.
    """
    results = []
    for i, model in enumerate(models):
        if i:
            print()
        results.append(run_model(relay_url, relay_key, ref_url, ref_key, model,
                                 protocol=protocol, trials=trials, stream=stream))
    if json_path:
        report = build_report(relay_url, ref_url, protocol, results, datetime.now(timezone.utc))
        if not write_report(report, json_path):
            return 1
    return 0


def _trials_arg(text: str) -> int:
    try:
        return parse_trials(text)
    except ValueError as e:
        raise argparse.ArgumentTypeError(str(e)) from None


def main() -> int:
    p = argparse.ArgumentParser(description="Detect a relay silently swapping/downgrading a model.")
    p.add_argument("--relay-url", required=True)
    p.add_argument("--relay-key", default=os.environ.get("RELAY_KEY", ""))
    p.add_argument("--ref-url", required=True)
    p.add_argument("--ref-key", default=os.environ.get("REF_KEY", ""))
    p.add_argument("--model", required=True, help="model id, or several comma-separated")
    p.add_argument("--protocol", choices=sorted(PARSERS), default="openai",
                   help="wire format of both endpoints (default: openai)")
    p.add_argument("--trials", type=_trials_arg, default=1,
                   help=f"send each canary N times per side, 1..{MAX_TRIALS} (default: 1)")
    p.add_argument("--stream", action="store_true",
                   help="also run the streaming probe against the relay (fake-streaming check)")
    p.add_argument("--json", dest="json_path", metavar="PATH",
                   help="write a machine-readable report (hosts only, never keys)")
    a = p.parse_args()
    try:
        a.relay_key = clean_key(a.relay_key)
        a.ref_key = clean_key(a.ref_key)
    except ValueError as e:  # the message never contains the key
        p.error(f"an API key {e}; check the key (or the file/variable it came from)")
    if not a.relay_key or not a.ref_key:
        p.error("provide --relay-key/--ref-key or set RELAY_KEY/REF_KEY env vars")
    models = parse_models(a.model)
    if not models:
        p.error("--model must name at least one model")
    if a.json_path:
        why = check_json_path(a.json_path)
        if why:
            p.error(f"--json: {why}")
    return run(a.relay_url, a.relay_key, a.ref_url, a.ref_key, models,
               protocol=a.protocol, trials=a.trials, stream=a.stream, json_path=a.json_path)


if __name__ == "__main__":
    sys.exit(main())
