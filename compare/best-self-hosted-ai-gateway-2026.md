# Best Self-Hosted AI Gateway in 2026 (LiteLLM vs Bifrost vs Portkey vs Kong)

*Last updated 2026-11-30 · Part of [Awesome AI Gateway](../README.md). [⭐ Star it](https://github.com/cuihuan/awesome-ai-gateway).*

> 📊 **Key numbers** · Self-hosting adds **$0** per-token markup — but the model still dominates the bill: a 100K-token report costs **$0.12** on DeepSeek V4-Flash, **$3.01** on GPT-5.5 (**~25×**) and **$5.02** on the priciest model in the table (**~42×**, [computed](../BENCHMARKS.md#part-3--real-world-token-cost-computed), 2026-11-30). And star count ≠ safety — **LiteLLM** (<!--s:BerriAI/litellm-->⭐ 64.7k<!--/s-->) shipped 2026 CVEs, so weigh [patch discipline](../BENCHMARKS.md#part-4--gateway-scorecard-compliance--price--security--stability--observability), not just popularity. Self-hosting the gateway doesn't exempt you from provider outages: peer-reviewed measurements show the OpenAI/Anthropic APIs fail **~every 2 days** with ~1h median recovery ([ICPE 2025](https://arxiv.org/abs/2501.12469)) — cross-provider fallback in your gateway config is the fix.

If you want one OpenAI-compatible endpoint for every model — but on **your own infrastructure, with $0 markup** — you're choosing a self-hosted AI gateway. Here are the four that matter in 2026, and how to pick.

## Quick comparison

| Gateway | Language | Best at | Overhead (measured¹) | License | Stars |
|---|---|---|---|---|---|
| **LiteLLM** | Python | Breadth (100+ providers), features | 6.62 ms | MIT | <!--s:BerriAI/litellm-->⭐ 64.7k<!--/s--> |
| **Bifrost** | Go | Raw throughput | 0.57 ms | Apache-2.0 | <!--s:maximhq/bifrost-->⭐ 10.3k<!--/s--> |
| **Portkey Gateway** | TypeScript | Guardrails + governance built in | 1.27 ms | MIT | <!--s:Portkey-AI/gateway-->⭐ 13.5k<!--/s--> |
| **Kong AI Gateway** | Lua/Go | Enterprise K8s + mature plugins | low | Apache-2.0 | <!--s:Kong/kong-->⭐ 44.5k<!--/s--> |

¹ Independently measured median added latency per request ([llm-gateway-bench data](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/overhead.json), self-hosted defaults; one 2026-11-30 run for all three: LiteLLM v1.111.1, which now runs with the master key it requires, Bifrost transports v2.7 and Portkey OSS 1.15.2; absolute figures shift between runners, so compare within a run). The vendor-marketed figures — Bifrost "~11µs @ 5k RPS", Portkey "<1ms" — did not reproduce in that harness; treat cross-vendor "Nx faster" claims as marketing until independently reproduced. Kong: not yet measured ("low" per vendor).

## Pick by what you care about

- **Broadest features, fastest to adopt → LiteLLM.** The default. Virtual keys, budgets, load balancing, guardrails, 100+ providers. Python, huge community. Downside: it's feature-heavy and its broad surface has been a security target (see below).
- **Maximum throughput, minimal footprint → Bifrost.** Go, weighted key load balancing and fallbacks (adaptive load balancing and clustering are Enterprise-only); sub-millisecond independently measured overhead (0.62 ms added per request in 2026-07, 0.71 ms on 2026-10-03 and 0.57 ms on 2026-11-30, when GoModel measured 0.41 ms and Kaeso 0.22 ms with request logging off in the same run; its marketed ~11µs did not reproduce). Pick it when the gateway must not be your bottleneck.
- **Guardrails and governance built in → Portkey Gateway (OSS).** TypeScript, MIT, 1.27 ms measured overhead on 2026-11-30, 2.65 ms in 2026-07 (marketed "<1ms" did not reproduce in any run), with guardrail plugins and fallbacks free to self-hosters (circuit breaking and the MCP gateway are not in the OSS tree). The repo has been frozen since 2026-05-25, so weigh that before choosing it. Pick it when you want policy enforcement *in* the gateway, with a clean upgrade path to the managed cloud if you scale.
- **Already run Kubernetes / need mature governance → Kong AI Gateway.** OSS AI plugins (ai-proxy, prompt guard, prompt decorator/template; semantic caching and PII sanitization are Enterprise-only) on a battle-tested gateway. One less new service if Kong is already in your stack. (Higress and Apache APISIX are strong alternatives here.)

## What about TensorZero?

You'll still see TensorZero (Rust; gateway + observability + evals in one binary) in older comparisons — it once hit #1 GitHub Trending. **As of June 2026 its repo is archived / read-only** (the company wound down). The Apache-2.0 code and community forks remain usable, but there's **no upstream maintenance or security response**, so it's not a safe default for a new project. If TensorZero's single-binary "gateway + observability" pitch was the draw, the closest maintained paths today are **Bifrost** (throughput) or **Portkey** (governance + observability hooks), with a dedicated tool like MLflow or Helicone for evals.

## Security: patch discipline matters more than the logo

Self-hosting means **you own the security**. Honest 2026 facts:

- **LiteLLM** published **thirty advisories in 2026**, five critical — including a pre-auth SQLi (CVE-2026-42208) and an authenticated command-execution flaw on CISA's exploited list (CVE-2026-42271) — **both patched in v1.83.7**, with many further advisories since (four LiteLLM CVEs are now on the KEV list) — treat ≥1.111.0 as the floor. It's fine *if* you pin to current stable, restrict egress, and never expose the admin panel publicly.
- **Bifrost**: three 2026 advisories, one critical (unauthenticated MCP stdio RCE, default management API has auth off) and two high, fixed in 2.1.0 and 1.5.16 — pin ≥2.1.0 and turn on management auth. **Portkey OSS**: an unpatched high SSRF (CVE-2026-110719, affects 1.14.0-1.15.2) on top of an older medium one. **Higress**: 10 advisories on 2026-11-06 (3 critical). **Envoy AI Gateway**: 23 advisories since September, fixed by 1.2.1. **APISIX**: 14 CVEs since October, run ≥3.20.0. Thinner than LiteLLM's, but the quiet projects are not clean.
- **Kong**: inherits Kong's mature auth plugins (RBAC is Enterprise-only); one high SQLi in hybrid-mode clustering (CVE-2026-1907, needs a client certificate) was fixed in OSS 3.9.4, and the OSS line is 3.9.x patch-only.

Full ★1–5 compliance/security/stability scores for 23 gateways: [gateway scorecard](../BENCHMARKS.md#part-4--gateway-scorecard-compliance--price--security--stability--observability).

## Don't forget the model cost

The gateway is $0-markup; your bill is the **model**. Same 100K-token report: **$0.12 on DeepSeek vs $3.01 on GPT-5.5** (25×). A self-hosted gateway's biggest win is routing cheap-by-default and escalating only when needed — see the [computed cost tables](../BENCHMARKS.md).

## Verdict

- **Most teams → LiteLLM** (then tune for security).
- **Performance-critical → Bifrost.**
- **Guardrails/governance in the gateway → Portkey.**
- **K8s / enterprise governance → Kong / Higress / Envoy AI Gateway.**

Still deciding *whether* to self-host at all? The condensed [self-hosted gateway how-to-choose guide](https://cuihuan.github.io/awesome-ai-gateway/self-hosted-llm-gateway.html) covers the why and the one-line picks.

See all 100+ gateways organized by need, with decision tree and data:
👉 **[Awesome AI Gateway](https://github.com/cuihuan/awesome-ai-gateway)** · [interactive site](https://cuihuan.github.io/awesome-ai-gateway/)
