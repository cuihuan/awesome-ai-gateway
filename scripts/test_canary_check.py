"""Unit tests for canary_check.py pure logic (no network)."""

import contextlib
import io
import json
import os
import tempfile
import unittest
import urllib.request
from datetime import datetime, timedelta, timezone

from canary_check import (
    MAX_TRIALS,
    REPORT_SCHEMA,
    USER_AGENT,
    Reply,
    anthropic_endpoint,
    build_report,
    build_request,
    build_request_anthropic,
    capability_hit,
    check_json_path,
    clean_key,
    fingerprint_summary,
    format_flags_line,
    host_of,
    integrity_flags,
    is_temperature_refusal,
    majority_hit,
    mean_pairwise_similarity,
    normalize,
    overhead_summary,
    padding_summary,
    parse_models,
    parse_reply,
    parse_reply_anthropic,
    parse_sse_delta,
    parse_trials,
    redact,
    stream_shape,
    stream_summary,
    token_similarity,
    verdict,
    write_report,
)


class TestNormalize(unittest.TestCase):
    def test_lowercase_collapse_strip_punct(self):
        self.assertEqual(normalize("  The  Ball: $0.05!! "), "the ball 005")

    def test_empty(self):
        self.assertEqual(normalize(""), "")
        self.assertEqual(normalize(None), "")


class TestTokenSimilarity(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(token_similarity("the ball is 5", "the ball is 5"), 1.0)

    def test_disjoint(self):
        self.assertEqual(token_similarity("alpha beta", "gamma delta"), 0.0)

    def test_both_empty_is_one(self):
        self.assertEqual(token_similarity("", ""), 1.0)

    def test_one_empty_is_zero(self):
        self.assertEqual(token_similarity("hello", ""), 0.0)

    def test_partial_jaccard(self):
        # {a,b,c} vs {a,b,d} -> intersection 2 / union 4 = 0.5
        self.assertAlmostEqual(token_similarity("a b c", "a b d"), 0.5)

    def test_punctuation_ignored(self):
        self.assertEqual(token_similarity("0.05", "$0.05!"), 1.0)


class TestCapabilityHit(unittest.TestCase):
    def test_hit_substring_normalized(self):
        self.assertTrue(capability_hit("The ball costs $0.05.", "0.05"))

    def test_miss(self):
        self.assertFalse(capability_hit("The ball costs $0.10.", "0.05"))

    def test_hit_ignores_punctuation_spacing(self):
        # regression: a JSON-array answer must match regardless of spaces
        self.assertTrue(capability_hit("[2,3,5,7,11,13]", "[2, 3, 5, 7, 11, 13]"))
        self.assertTrue(capability_hit("[2, 3, 5, 7, 11, 13]", "[2, 3, 5, 7, 11, 13]"))

    def test_hit_wrong_numbers_still_miss(self):
        self.assertFalse(capability_hit("[2,3,5,7,17,13]", "[2, 3, 5, 7, 11, 13]"))

    def test_compare_only_returns_none(self):
        self.assertIsNone(capability_hit("anything", None))

    def test_empty_normalized_expected_answer_is_not_a_pass(self):
        # regression (PR #213 review): a non-ASCII expected answer normalizes to ""
        # and "" is a substring of every output, so it used to "pass" on anything
        self.assertIsNone(capability_hit("totally unrelated output", "北京"))
        self.assertIsNone(capability_hit("", "!!!"))
        self.assertIsNone(capability_hit("anything", ""))


class TestVerdict(unittest.TestCase):
    def test_downgrade_when_relay_fails_a_probe_ref_passes(self):
        rows = [
            {"id": "reason", "similarity": 0.8, "relay_hit": False, "ref_hit": True},
            {"id": "echo", "similarity": 0.9, "relay_hit": True, "ref_hit": True},
        ]
        v = verdict(rows)
        self.assertIn("SUSPICIOUS", v["label"])
        self.assertEqual(v["downgrade_flags"], ["reason"])

    def test_suspicious_on_low_similarity(self):
        rows = [{"id": "a", "similarity": 0.2, "relay_hit": None, "ref_hit": None}]
        self.assertIn("SUSPICIOUS", verdict(rows)["label"])

    def test_inconclusive_mid_band(self):
        rows = [{"id": "a", "similarity": 0.6, "relay_hit": None, "ref_hit": None}]
        self.assertIn("INCONCLUSIVE", verdict(rows)["label"])

    def test_ok_high_similarity(self):
        rows = [
            {"id": "a", "similarity": 0.95, "relay_hit": True, "ref_hit": True},
            {"id": "b", "similarity": 0.85, "relay_hit": None, "ref_hit": None},
        ]
        v = verdict(rows)
        self.assertIn("OK", v["label"])
        self.assertEqual(v["downgrade_flags"], [])

    def test_mean_similarity_reported(self):
        rows = [{"id": "a", "similarity": 0.4, "relay_hit": None, "ref_hit": None},
                {"id": "b", "similarity": 0.6, "relay_hit": None, "ref_hit": None}]
        self.assertEqual(verdict(rows)["mean_similarity"], 0.5)


class TestParseReply(unittest.TestCase):
    def test_full_body(self):
        r = parse_reply({
            "choices": [{"message": {"content": "hello"}}],
            "usage": {"prompt_tokens": 42, "completion_tokens": 3},
            "system_fingerprint": "fp_abc",
        })
        self.assertEqual(r, Reply(content="hello", system_fingerprint="fp_abc", prompt_tokens=42))

    def test_missing_fields_tolerated(self):
        r = parse_reply({"choices": [{}]})
        self.assertEqual(r, Reply(content="", system_fingerprint=None, prompt_tokens=None))
        self.assertEqual(parse_reply({}), Reply(content="", system_fingerprint=None, prompt_tokens=None))
        self.assertEqual(parse_reply(None), Reply(content="", system_fingerprint=None, prompt_tokens=None))

    def test_blank_fingerprint_is_none(self):
        r = parse_reply({"choices": [{"message": {"content": "x"}}], "system_fingerprint": ""})
        self.assertIsNone(r.system_fingerprint)


class TestParseModels(unittest.TestCase):
    def test_splits_trims_dedupes_preserving_order(self):
        self.assertEqual(parse_models("gpt-5.5, claude-opus-4-8 ,gpt-5.5"), ["gpt-5.5", "claude-opus-4-8"])

    def test_single(self):
        self.assertEqual(parse_models("gpt-4o"), ["gpt-4o"])

    def test_empty(self):
        self.assertEqual(parse_models(""), [])
        self.assertEqual(parse_models(" , "), [])


class TestFingerprintSummary(unittest.TestCase):
    def _r(self, fp=None, pt=None):
        return Reply(content="x", system_fingerprint=fp, prompt_tokens=pt)

    def test_no_metadata_is_not_comparable(self):
        s = fingerprint_summary([(self._r(), self._r())])
        self.assertEqual(s["comparable"], 0)
        self.assertEqual(s["flags"], [])
        self.assertIsNone(s["fp_mismatch"])
        self.assertIsNone(s["max_prompt_token_skew"])

    def test_matching_fingerprint_and_tokens_clean(self):
        s = fingerprint_summary([(self._r("fp_a", 100), self._r("fp_a", 100))])
        self.assertEqual(s["flags"], [])
        self.assertFalse(s["fp_mismatch"])
        self.assertEqual(s["max_prompt_token_skew"], 0.0)
        self.assertEqual(s["comparable"], 1)

    def test_fingerprint_mismatch_flagged(self):
        s = fingerprint_summary([(self._r("fp_a", 100), self._r("fp_b", 100))])
        self.assertTrue(s["fp_mismatch"])
        self.assertIn("system_fingerprint", s["flags"])

    def test_prompt_token_skew_beyond_tolerance_flagged(self):
        # 100 vs 130 = 30% skew > default 15% tolerance → tokenizer tell
        s = fingerprint_summary([(self._r(pt=130), self._r(pt=100))])
        self.assertIn("prompt_tokens", s["flags"])
        self.assertEqual(s["max_prompt_token_skew"], 0.3)

    def test_small_skew_within_tolerance_not_flagged(self):
        s = fingerprint_summary([(self._r(pt=105), self._r(pt=100))])
        self.assertEqual(s["flags"], [])
        self.assertEqual(s["max_prompt_token_skew"], 0.05)

    def test_max_skew_across_canaries(self):
        s = fingerprint_summary([
            (self._r(pt=102), self._r(pt=100)),  # 2%
            (self._r(pt=140), self._r(pt=100)),  # 40%
        ])
        self.assertEqual(s["max_prompt_token_skew"], 0.4)
        self.assertIn("prompt_tokens", s["flags"])


class TestBuildRequest(unittest.TestCase):
    """Two canary reporters had to patch this script before it would run at all
    (#70, #82). These tests pin the two things they had to change."""

    def _req(self, **kw):
        return build_request("https://relay.example/v1/", "sk-secret", "gpt-5.5", "hi", **kw)

    def test_sends_an_explicit_user_agent(self):
        # the default Python-urllib UA is what the WAFs rejected
        self.assertEqual(self._req().get_header("User-agent"), USER_AGENT)
        self.assertNotIn("urllib", USER_AGENT.lower())

    def test_url_joined_without_double_slash(self):
        self.assertEqual(self._req().full_url, "https://relay.example/v1/chat/completions")

    def test_temperature_zero_by_default(self):
        self.assertEqual(json.loads(self._req().data)["temperature"], 0)

    def test_temperature_omitted_entirely_when_none(self):
        # not "temperature": null — models that refuse the field reject that too
        self.assertNotIn("temperature", json.loads(self._req(temperature=None).data))

    def test_key_travels_in_the_header_not_the_body(self):
        self.assertNotIn("sk-secret", self._req().data.decode())


class TestIsTemperatureRefusal(unittest.TestCase):
    def test_openai_wording(self):
        self.assertTrue(is_temperature_refusal(
            '{"error":{"message":"Unsupported value: \'temperature\' does not support 0 '
            'with this model. Only the default (1) value is supported."}}'))

    def test_generic_unsupported_wording(self):
        self.assertTrue(is_temperature_refusal("temperature is not supported for this model"))

    def test_unrelated_error_is_not_a_refusal(self):
        # a dead key or a missing model must not silently drop temperature
        self.assertFalse(is_temperature_refusal('{"error":{"message":"Invalid API key"}}'))
        self.assertFalse(is_temperature_refusal('{"error":{"message":"model not found"}}'))

    def test_unsupported_but_not_about_temperature(self):
        self.assertFalse(is_temperature_refusal("unsupported value: 'top_k' is not supported"))


def _r(pt=None, ct=None, content="x", fp=None):
    return Reply(content=content, system_fingerprint=fp, prompt_tokens=pt, completion_tokens=ct)


class TestReplyCompletionTokens(unittest.TestCase):
    def test_openai_completion_tokens_parsed(self):
        r = parse_reply({"choices": [{"message": {"content": "hi"}}],
                         "usage": {"prompt_tokens": 20, "completion_tokens": 5}})
        self.assertEqual(r.completion_tokens, 5)

    def test_missing_or_non_int_usage_is_none(self):
        self.assertIsNone(parse_reply({"choices": [{}]}).completion_tokens)
        self.assertIsNone(parse_reply({"usage": {"completion_tokens": "5"}}).completion_tokens)
        self.assertIsNone(parse_reply({"usage": {"completion_tokens": True}}).completion_tokens)


class TestParseReplyAnthropic(unittest.TestCase):
    BODY = {
        "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
        "type": "message",
        "role": "assistant",
        "model": "claude-opus-4-8",
        "content": [
            {"type": "thinking", "thinking": "The user wants the token.", "signature": "EqQB"},
            {"type": "text", "text": "AGW-CANARY-"},
            {"type": "text", "text": "7F3A2C"},
        ],
        "stop_reason": "end_turn",
        "usage": {"input_tokens": 21, "cache_creation_input_tokens": 100,
                  "cache_read_input_tokens": 40, "output_tokens": 9},
    }

    def test_text_blocks_joined_and_other_blocks_ignored(self):
        self.assertEqual(parse_reply_anthropic(self.BODY).content, "AGW-CANARY-7F3A2C")

    def test_usage_includes_cache_tokens_and_no_fingerprint(self):
        r = parse_reply_anthropic(self.BODY)
        self.assertEqual(r.prompt_tokens, 161)  # 21 + 100 + 40: the whole prompt
        self.assertEqual(r.completion_tokens, 9)
        self.assertIsNone(r.system_fingerprint)

    def test_plain_usage_without_cache_fields(self):
        r = parse_reply_anthropic({"content": [{"type": "text", "text": "ok"}],
                                   "usage": {"input_tokens": 12, "output_tokens": 2}})
        self.assertEqual((r.prompt_tokens, r.completion_tokens), (12, 2))

    def test_missing_fields_tolerated(self):
        for body in ({}, None, {"content": None}, {"content": [{"type": "text"}]}):
            r = parse_reply_anthropic(body)
            self.assertEqual((r.content, r.prompt_tokens, r.completion_tokens), ("", None, None))


class TestBuildRequestAnthropic(unittest.TestCase):
    def _req(self, base="https://relay.example", **kw):
        return build_request_anthropic(base, "sk-ant-secret", "claude-opus-4-8", "hi", **kw)

    def test_endpoint_with_and_without_v1(self):
        self.assertEqual(anthropic_endpoint("https://relay.example"), "https://relay.example/v1/messages")
        self.assertEqual(anthropic_endpoint("https://relay.example/"), "https://relay.example/v1/messages")
        self.assertEqual(anthropic_endpoint("https://relay.example/v1"), "https://relay.example/v1/messages")
        self.assertEqual(anthropic_endpoint("https://relay.example/v1/"), "https://relay.example/v1/messages")
        self.assertEqual(self._req("https://relay.example/v1").full_url, "https://relay.example/v1/messages")

    def test_headers_and_key_only_in_header(self):
        req = self._req()
        self.assertEqual(req.get_header("X-api-key"), "sk-ant-secret")
        self.assertEqual(req.get_header("Anthropic-version"), "2023-06-01")
        self.assertEqual(req.get_header("Content-type"), "application/json")
        self.assertEqual(req.get_header("User-agent"), USER_AGENT)
        self.assertNotIn("sk-ant-secret", req.data.decode())

    def test_body_shape(self):
        body = json.loads(self._req().data)
        self.assertEqual(body["model"], "claude-opus-4-8")
        self.assertEqual(body["messages"], [{"role": "user", "content": "hi"}])
        self.assertIsInstance(body["max_tokens"], int)
        self.assertEqual(body["temperature"], 0)
        self.assertNotIn("stream", body)

    def test_temperature_omitted_and_stream_flag(self):
        body = json.loads(self._req(temperature=None, stream=True).data)
        self.assertNotIn("temperature", body)
        self.assertTrue(body["stream"])

    def test_openai_stream_flag(self):
        req = build_request("https://relay.example/v1", "sk", "m", "hi", stream=True)
        self.assertTrue(json.loads(req.data)["stream"])
        self.assertNotIn("stream", json.loads(build_request("https://r/v1", "sk", "m", "hi").data))


class TestTrials(unittest.TestCase):
    def test_parse_trials_bounds(self):
        self.assertEqual(parse_trials("1"), 1)
        self.assertEqual(parse_trials(str(MAX_TRIALS)), MAX_TRIALS)
        for bad in ("0", str(MAX_TRIALS + 1), "-2", "many"):
            with self.assertRaises(ValueError):
                parse_trials(bad)

    def test_mean_pairwise_similarity_covers_every_pair(self):
        # relay [a, b] vs ref [a]: pairs (a,a)=1.0 and (b,a)=0.0 -> mean 0.5
        self.assertAlmostEqual(mean_pairwise_similarity(["alpha", "beta"], ["alpha"]), 0.5)

    def test_single_trial_equals_plain_similarity(self):
        self.assertEqual(mean_pairwise_similarity(["a b c"], ["a b d"]), token_similarity("a b c", "a b d"))

    def test_mean_pairwise_empty_side_is_zero(self):
        self.assertEqual(mean_pairwise_similarity([], ["x"]), 0.0)
        self.assertEqual(mean_pairwise_similarity(["x"], []), 0.0)

    def test_majority_hit(self):
        self.assertTrue(majority_hit([True, True, False]))
        self.assertFalse(majority_hit([True, False, False]))
        self.assertTrue(majority_hit([True]))
        self.assertFalse(majority_hit([False]))

    def test_majority_tie_is_a_miss(self):
        self.assertFalse(majority_hit([True, False]))

    def test_majority_ignores_none_and_all_none_is_none(self):
        self.assertTrue(majority_hit([True, None, None]))
        self.assertIsNone(majority_hit([None, None]))
        self.assertIsNone(majority_hit([]))


class TestOverheadSummary(unittest.TestCase):
    def test_hidden_prompt_flagged_with_absolute_surplus(self):
        s = overhead_summary([(_r(pt=4437), _r(pt=25))])
        self.assertEqual(s["prompt_surplus"], 4412)
        self.assertTrue(s["flagged"])

    def test_small_template_difference_not_flagged(self):
        s = overhead_summary([(_r(pt=32), _r(pt=25))])
        self.assertEqual(s["prompt_surplus"], 7)
        self.assertFalse(s["flagged"])

    def test_threshold_is_max_of_32_and_quarter_of_ref(self):
        # ref 400 -> threshold 100: +100 is not above it, +101 is
        self.assertFalse(overhead_summary([(_r(pt=500), _r(pt=400))])["flagged"])
        self.assertTrue(overhead_summary([(_r(pt=501), _r(pt=400))])["flagged"])
        # ref 25 -> floor 32: +32 is not above it, +33 is
        self.assertFalse(overhead_summary([(_r(pt=57), _r(pt=25))])["flagged"])
        self.assertTrue(overhead_summary([(_r(pt=58), _r(pt=25))])["flagged"])

    def test_negative_surplus_not_flagged(self):
        self.assertFalse(overhead_summary([(_r(pt=10), _r(pt=25))])["flagged"])

    def test_median_over_trials_resists_one_outlier(self):
        s = overhead_summary([(_r(pt=26), _r(pt=25)), (_r(pt=900), _r(pt=25)), (_r(pt=26), _r(pt=25))])
        self.assertEqual(s["prompt_surplus"], 1)
        self.assertFalse(s["flagged"])
        self.assertEqual(s["comparable"], 3)

    def test_not_comparable_without_usage(self):
        s = overhead_summary([(_r(pt=None), _r(pt=25)), (_r(pt=30), _r(pt=None))])
        self.assertEqual(s["comparable"], 0)
        self.assertIsNone(s["prompt_surplus"])
        self.assertFalse(s["flagged"])
        self.assertFalse(overhead_summary([])["flagged"])


class TestPaddingSummary(unittest.TestCase):
    def test_padding_flagged_above_2x_plus_8(self):
        self.assertFalse(padding_summary([(_r(ct=18), _r(ct=5))])["flagged"])  # 18 == 2*5+8
        self.assertTrue(padding_summary([(_r(ct=19), _r(ct=5))])["flagged"])

    def test_fewer_relay_tokens_never_flagged(self):
        self.assertFalse(padding_summary([(_r(ct=1), _r(ct=40))])["flagged"])

    def test_reports_both_counts(self):
        s = padding_summary([(_r(ct=120), _r(ct=5))])
        self.assertEqual((s["relay_completion_tokens"], s["ref_completion_tokens"]), (120, 5))

    def test_not_comparable(self):
        s = padding_summary([(_r(ct=None), _r(ct=5))])
        self.assertEqual(s["comparable"], 0)
        self.assertFalse(s["flagged"])


def _true_stream():
    """~160 chars of text, one 8-char chunk every 0.1s over 8s of generation."""
    return [(0.5 + 0.1 * i, 8) for i in range(80)]


class TestStreamShape(unittest.TestCase):
    def test_true_stream_is_smooth(self):
        deltas = _true_stream()
        s = stream_shape(deltas, total_seconds=8.5)
        self.assertEqual(s["chunks"], 80)
        self.assertEqual(s["first_delta_s"], 0.5)
        self.assertAlmostEqual(s["last_delta_s"], 8.4)
        self.assertLess(s["burst_fraction"], 0.2)
        self.assertFalse(stream_summary(deltas, 8.5)["flagged"])

    def test_burst_at_end_is_flagged(self):
        # relay buffers 9s, then replays 40 chunks in the last 0.2s
        deltas = [(9.0 + 0.005 * i, 16) for i in range(40)]
        s = stream_shape(deltas, total_seconds=9.2)
        self.assertGreaterEqual(s["burst_fraction"], 0.8)
        summary = stream_summary(deltas, 9.2)
        self.assertTrue(summary["flagged"])
        self.assertEqual(summary["chunks"], 40)

    def test_single_chunk_for_long_answer_is_flagged(self):
        deltas = [(6.0, 640)]  # ~160 tokens in one go
        summary = stream_summary(deltas, 6.0)
        self.assertEqual(summary["chunks"], 1)
        self.assertEqual(summary["burst_fraction"], 1.0)
        self.assertTrue(summary["flagged"])

    def test_two_chunks_with_no_burst_still_flagged_for_long_answer(self):
        # first chunk early, second mid-stream: few chunks alone is the tell
        summary = stream_summary([(1.0, 400), (5.0, 400)], 10.0)
        self.assertLess(summary["burst_fraction"], 0.8)
        self.assertTrue(summary["flagged"])

    def test_few_chunks_for_a_short_answer_is_fine(self):
        # an 80-token floor: ~40 chars in one chunk is just a short reply
        self.assertFalse(stream_summary([(1.0, 20), (1.2, 20)], 2.0)["flagged"])

    def test_bare_float_timestamps_count_one_char_each(self):
        s = stream_shape([0.1, 0.2, 9.8, 9.9, 10.0], total_seconds=10.0)
        self.assertEqual(s["chunks"], 5)
        self.assertAlmostEqual(s["burst_fraction"], 0.6)

    def test_no_deltas(self):
        s = stream_shape([], 3.0)
        self.assertEqual(s, {"chunks": 0, "first_delta_s": None, "last_delta_s": None, "burst_fraction": 0.0})
        self.assertFalse(stream_summary([], 3.0)["flagged"])

    def test_zero_duration_falls_back_to_last_delta(self):
        self.assertEqual(stream_shape([(2.0, 10)], 0)["burst_fraction"], 1.0)


class TestParseSseDelta(unittest.TestCase):
    def test_openai_chunk(self):
        line = 'data: {"choices":[{"delta":{"content":"Hel"}}]}\n'
        self.assertEqual(parse_sse_delta(line), "Hel")

    def test_anthropic_text_delta(self):
        line = 'data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"Hi"}}'
        self.assertEqual(parse_sse_delta(line), "Hi")

    def test_non_content_lines_are_none(self):
        for line in ("", ": keep-alive", "event: message_start", "data: [DONE]", "data: not json",
                     'data: {"choices":[{"delta":{"role":"assistant"}}]}',
                     'data: {"type":"content_block_delta","delta":{"type":"input_json_delta","partial_json":"{"}}',
                     'data: {"choices":[]}', "data: 42", None):
            self.assertIsNone(parse_sse_delta(line), line)


class TestIntegrityFlags(unittest.TestCase):
    def test_flags_and_line_format(self):
        flags = integrity_flags(
            overhead_summary([(_r(pt=4437), _r(pt=25))]),
            padding_summary([(_r(ct=120), _r(ct=5))]),
            stream_summary([(6.0, 640)], 6.0),
        )
        self.assertEqual([f["flag"] for f in flags], ["hidden_prompt", "completion_padding", "fake_streaming"])
        line = format_flags_line(flags)
        self.assertTrue(line.startswith("integrity flags: hidden_prompt (+4,412 prompt tokens per request), "))
        self.assertIn("informational", line)

    def test_clean_run_has_no_flags(self):
        self.assertEqual(integrity_flags(overhead_summary([(_r(pt=26), _r(pt=25))]),
                                         padding_summary([(_r(ct=5), _r(ct=5))]), None), [])
        self.assertEqual(format_flags_line([]), "integrity flags: none")

    def test_missing_probes_tolerated(self):
        self.assertEqual(integrity_flags(None, None, None), [])


class TestHostOf(unittest.TestCase):
    def test_strips_scheme_path_query_and_credentials(self):
        self.assertEqual(host_of("https://user:pw@relay.example:8443/v1?key=sk-abc#x"), "relay.example:8443")
        self.assertEqual(host_of("https://relay.example/v1/"), "relay.example")

    def test_garbage_is_empty(self):
        self.assertEqual(host_of(""), "")
        self.assertEqual(host_of("not a url"), "")


class TestBuildReport(unittest.TestCase):
    NOW = datetime(2026, 11, 29, 12, 30, 5, tzinfo=timezone(timedelta(hours=8)))

    def _models(self):
        return [{
            "model": "gpt-5.5",
            "verdict": verdict([{"id": "a", "similarity": 0.9, "relay_hit": True, "ref_hit": True}]),
            "fingerprint": fingerprint_summary([(_r(pt=25, fp="fp_a"), _r(pt=25, fp="fp_a"))]),
            "overhead": overhead_summary([(_r(pt=4437), _r(pt=25))]),
            "padding": padding_summary([(_r(ct=5), _r(ct=5))]),
            "stream": None,
            "integrity_flags": [{"flag": "hidden_prompt", "detail": "+4,412 prompt tokens per request"}],
            "scratch": "not part of the schema",
        }]

    def test_shape_and_utc_date(self):
        rep = build_report("https://relay.example/v1?x=1", "https://api.openai.com/v1", "openai",
                           self._models(), self.NOW, tool_version="2.0.0")
        self.assertEqual(rep["schema"], REPORT_SCHEMA)
        self.assertEqual(rep["schema"], "awesome-ai-gateway/canary@2")
        self.assertEqual(rep["date"], "2026-11-29T04:30:05+00:00")
        self.assertEqual((rep["relay_host"], rep["ref_host"]), ("relay.example", "api.openai.com"))
        self.assertEqual(rep["protocol"], "openai")
        self.assertEqual(rep["tool_version"], "2.0.0")
        m = rep["models"][0]
        self.assertEqual(set(m), {"model", "verdict", "fingerprint", "overhead", "padding", "stream", "integrity_flags"})
        self.assertEqual(m["overhead"]["prompt_surplus"], 4412)
        self.assertEqual(m["integrity_flags"][0]["flag"], "hidden_prompt")

    def test_keys_never_in_report(self):
        relay_key, ref_key = "sk-relay-SECRET-123", "sk-ref-SECRET-456"
        # the worst case: keys pasted into the URLs themselves (query / userinfo)
        rep = build_report(f"https://x:{relay_key}@relay.example/v1?api_key={relay_key}",
                           f"https://api.example/v1?key={ref_key}", "anthropic", self._models(), self.NOW)
        blob = json.dumps(rep)
        self.assertNotIn(relay_key, blob)
        self.assertNotIn(ref_key, blob)
        self.assertNotIn("SECRET", blob)
        self.assertNotIn("api_key", blob)
        self.assertEqual(rep["relay_host"], "relay.example")


class TestVerdictNoRows(unittest.TestCase):
    def test_no_completed_canary_is_inconclusive_error_not_suspicious(self):
        v = verdict([])
        self.assertTrue(v["label"].startswith("INCONCLUSIVE/ERROR"))
        self.assertNotIn("SUSPICIOUS", v["label"])
        self.assertIsNone(v["mean_similarity"])
        self.assertEqual(v["canaries_completed"], 0)
        self.assertEqual(v["downgrade_flags"], [])

    def test_completed_count_is_reported(self):
        rows = [{"id": "a", "similarity": 0.9, "relay_hit": None, "ref_hit": None}]
        self.assertEqual(verdict(rows)["canaries_completed"], 1)

    def test_report_carries_the_error_verdict(self):
        models = [{"model": "m1", "verdict": verdict([])}]
        rep = build_report("http://x/v1", "http://y/v1", "openai", models, datetime.now(timezone.utc))
        self.assertTrue(rep["models"][0]["verdict"]["label"].startswith("INCONCLUSIVE/ERROR"))


class TestKeyHandling(unittest.TestCase):
    def test_clean_key_strips_surrounding_whitespace(self):
        self.assertEqual(clean_key("sk-abc\n"), "sk-abc")
        self.assertEqual(clean_key("  sk-abc \r\n"), "sk-abc")
        self.assertEqual(clean_key(""), "")

    def test_clean_key_rejects_inner_control_characters_without_echoing_them(self):
        for bad in ("sk-LEAKME\nX", "sk-LEAKME\x00", "sk-LEAK\tME", "sk-LEAK\x7fME"):
            with self.assertRaises(ValueError) as cm:
                clean_key(bad)
            self.assertNotIn("LEAK", str(cm.exception))

    def test_redact_removes_raw_and_escaped_forms(self):
        key = "sk-LEAKME\n"
        err = ValueError("Invalid header value b'Bearer sk-LEAKME\\n'")
        out = redact(err, key)
        self.assertNotIn("LEAKME", out)
        self.assertIn("***", out)
        self.assertNotIn("LEAKME", redact("raw sk-LEAKME here", "sk-LEAKME", ""))

    def test_redact_without_secrets_is_identity(self):
        self.assertEqual(redact("boom", "", ""), "boom")

    def test_http_client_error_text_is_fully_redacted(self):
        # the real failure mode: http.client quotes the whole header value
        key = "sk-LEAKME\n"
        req = build_request("http://127.0.0.1:1/v1", key, "m", "hi")
        with self.assertRaises(ValueError) as cm:
            urllib.request.urlopen(req, timeout=1)
        self.assertIn("LEAKME", str(cm.exception))  # the raw error does quote the key
        self.assertNotIn("LEAKME", redact(cm.exception, key))


class TestJsonOutput(unittest.TestCase):
    def test_missing_directory_is_rejected_up_front(self):
        self.assertIn("does not exist", check_json_path("/nonexistent-dir-xyz/x.json"))

    def test_directory_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("directory", check_json_path(d))

    def test_writable_path_is_accepted(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(check_json_path(os.path.join(d, "r.json")))

    def test_write_report_writes_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "r.json")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertTrue(write_report({"a": 1}, path))
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(json.load(fh), {"a": 1})

    def test_unwritable_path_prints_report_instead_of_losing_it(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok = write_report({"relay_host": "relay.example"}, "/nonexistent-dir-xyz/x.json")
        self.assertFalse(ok)
        self.assertIn('"relay_host": "relay.example"', buf.getvalue())


class TestStreamEdgeCases(unittest.TestCase):
    def test_single_short_chunk_is_not_flagged(self):
        s = stream_summary([(2.0, 10)], 2.0)
        self.assertEqual(s["burst_fraction"], 1.0)
        self.assertFalse(s["flagged"])

    def test_short_burst_is_not_flagged(self):
        self.assertFalse(stream_summary([(1.0, 8), (9.5, 8), (9.8, 8), (10.0, 8)], 10.0)["flagged"])

    def test_buffered_replay_still_flagged(self):
        deltas = [(9.0 + 0.005 * i, 16) for i in range(40)]
        self.assertTrue(stream_summary(deltas, 9.2)["flagged"])

    def test_slow_first_token_is_a_documented_false_positive_with_first_delta_shown(self):
        deltas = [(30 + i * 0.02, 5) for i in range(100)]
        s = stream_summary(deltas, 32.0)
        self.assertTrue(s["flagged"])
        flags = integrity_flags(None, None, s)
        self.assertIn("first delta 30.0s", flags[0]["detail"])
        self.assertIn("long time-to-first-token", stream_summary.__doc__)


class TestParseSseDeltaNonDict(unittest.TestCase):
    def test_string_delta_is_none(self):
        self.assertIsNone(parse_sse_delta('data: {"choices":[{"delta":"x"}]}'))
        self.assertIsNone(parse_sse_delta('data: {"type":"content_block_delta","delta":"x"}'))

    def test_odd_choices_shapes_are_none(self):
        for line in ('data: {"choices":"x"}', 'data: {"choices":{"0":{}}}',
                     'data: {"choices":[null]}', 'data: {"choices":[{"delta":null}]}',
                     'data: {"type":"content_block_delta","delta":null}'):
            self.assertIsNone(parse_sse_delta(line), line)


class TestZeroReferenceUsage(unittest.TestCase):
    def test_overhead_with_zero_ref_prompt_tokens_is_not_comparable(self):
        s = overhead_summary([(_r(pt=40), _r(pt=0))])
        self.assertEqual(s["comparable"], 0)
        self.assertFalse(s["flagged"])

    def test_overhead_with_zero_relay_prompt_tokens_is_not_comparable(self):
        self.assertEqual(overhead_summary([(_r(pt=0), _r(pt=25))])["comparable"], 0)

    def test_padding_with_zero_ref_completion_tokens_is_not_comparable(self):
        s = padding_summary([(_r(ct=9), _r(ct=0))])
        self.assertEqual(s["comparable"], 0)
        self.assertFalse(s["flagged"])

    def test_real_surplus_still_flagged(self):
        self.assertTrue(overhead_summary([(_r(pt=4437), _r(pt=25))])["flagged"])
        self.assertTrue(padding_summary([(_r(ct=120), _r(ct=5))])["flagged"])


if __name__ == "__main__":
    unittest.main()
