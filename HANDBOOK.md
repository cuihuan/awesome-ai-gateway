# The AI Gateway Handbook 📖

> Learn how AI gateways actually work — the same way this repo does everything else: **dated, sourced, reproducible**. The [list](README.md) tells you *which* gateway; the handbook teaches you *how they work and why they fail*, so the picks stop being magic.
>
> **Languages:** English · 中文版每章随英文版同步(见各章内语言切换)

## The contract every chapter keeps

- Every claim is **dated and linked** — primary sources, real GitHub issues, or our own measured data ([llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench)), never "everyone knows".
- Three levels of truth are always labeled: **standard/spec** · **vendor claim** · **our own measurement or synthesis**.
- Each chapter ends with **how to verify this yourself** — if you can't check it, we shouldn't have written it.
- Failure modes come with receipts: the incident, the issue number, the bill.

**Translation conventions** (so the Chinese twins stay consistent with each other):
the switcher line is `**语言：** [English](…) · 简体中文` directly under the H1; vendor
quotations stay in English inside the quote marks with the Chinese explanation around
them; field names, function names, file paths and commit hashes stay in English; tables,
code fences and URLs are structurally identical to the English source. Body punctuation
in the chapters is the halfwidth-mixed style the first chapters established — a
mechanical conversion to fullwidth was tried and rejected on 2026-07-29 because this
content interleaves CJK and Latin so heavily that any positional rule produces a mix of
both inside single sentences.

## Chapters

| # | Chapter | Status | What you'll understand |
|---|---|---|---|
| 1 | [The Compatibility Surface — why gateways break Claude Code](docs/protocol-translation.md) | ✅ **live** (2026-07-29) | The three wire protocols, field-by-field; the five translation failure modes (each anchored to a verified issue); the measured fidelity results; a 10-minute self-test |
| 2 | [Routing & model selection: the research landscape](docs/routing-landscape.md) | ✅ **live** | Cost-aware cascades, learned routers, ensembling, self-routing — and the honest counter-evidence on when routing *doesn't* pay |
| 3 | [Observability: what to measure and why](docs/observability-landscape.md) | ✅ **live** | The OTel GenAI conventions, the metric tiers that separate instrumented from blind, silent model drift |
| 4 | [Anatomy of an AI gateway](docs/gateway-anatomy.md) | ✅ **live** (2026-07-29) | The canonical request lifecycle read from seven gateways' source at pinned commits — where the cache, the budget check and the retry boundary actually sit, why metering rarely survives a crash, and the honest six-condition case for running no gateway at all |
| 5 | [Failover & reliability](docs/failover-reliability.md) | ✅ **live** (2026-07-29) | Only one of six gateways retries by default; what bytes actually go back on the wire; cooldowns and why health checks lie; what a client sees when the upstream dies after the first token; whether a retry can be billed twice; three providers' incompatible 429 contracts |
| 6 | [Caching economics](docs/caching-economics.md) | ✅ **live** (2026-07-29) | Why caching *costs* money below a break-even hit rate (21.7% Anthropic 5m, 52.6% at 1h); what the savings formula's dominant term actually is; the four providers' non-portable cache contracts; semantic-cache false hits with receipts; KV-aware routing is not a cache |
| 7 | [Virtual keys, budgets & metering](docs/virtual-keys-metering.md) | ✅ **live** (2026-07-29) | What a virtual key actually scopes across gateways; pre-spend reservation vs post-hoc metering under concurrency; how streamed, reasoning and cached tokens get counted (and mis-counted); what spend is lost when the process dies; and the billing bugs that reached production |
| 8 | [MCP & agent gateways](docs/mcp-agent-gateways.md) | ✅ **live** (2026-07-29) | Six properties of a request that change when the caller is an agent; the 2026-07-28 stateless MCP rewrite and what it does to a gateway; tool-level authorization and secret brokering; the DNS-rebinding CVE class that hit five codebases; what the listed MCP gateways actually implement |
| 9 | [Testing and auditing a gateway](docs/gateway-testing.md) | ✅ **live** (2026-11-30) | The six properties a gateway can change (latency, availability, protocol fidelity, which model answers, the bill, who sees your prompts) and a test for each; twelve measurement pitfalls, from coordinated omission to a "p99" taken from 30 samples to test keys that get special-cased; what 2026's audits found (24 of 103 serverless endpoints scoring below a self-hosted reference, a 53-hour model swap that capability benchmarks missed, canary-credential studies of routers) and what each method cannot detect; a 30-minute self-audit with `canary_check.py`, llm-gateway-bench and a cache check, and how to report a result with your affiliation disclosed |

Reading order: 1 → 4 → 5 → 6 pick up the core; 2, 3, 7, 8 stand alone; 9 turns the others into tests you can run and reads best after 1 and 5. **All nine chapters are live: 1–8 since 2026-07-29, chapter 9 since 2026-11-30.** The freshest evidence still lives in the list; the freshest evidence always lives in the [list](README.md) and [BENCHMARKS](BENCHMARKS.md) — chapters link into both rather than duplicating them.

## Why a handbook inside an awesome list

Because "which gateway" is unanswerable without "how do gateways fail", and every existing explanation is written by a vendor selling one. The list supplies the evidence base (reproducible cost tables, scorecards, incident receipts, a canary you can run); the handbook supplies the theory that makes the evidence legible. Corrections and chapter requests: [open an issue](https://github.com/cuihuan/awesome-ai-gateway/issues) — every chapter is falsifiable by design.
