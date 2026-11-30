# LiteLLM Alternatives (2026): 8 AI Gateways Compared by Cost, Security & Self-Hosting

*Last updated 2026-07-07 · Part of [Awesome AI Gateway](../README.md) — the only AI-gateway list with a [reproducible cost benchmark](../BENCHMARKS.md) and a [security-honest scorecard](../BENCHMARKS.md#part-4--gateway-scorecard-compliance--price--security--stability--observability). [⭐ Star it](https://github.com/cuihuan/awesome-ai-gateway).*

> 📊 **Key numbers** · **LiteLLM** is the most-starred OSS gateway (<!--s:BerriAI/litellm-->⭐ 64.1k<!--/s-->) but shipped two serious 2026 CVEs — a pre-auth SQL injection and a command injection on CISA's KEV list (both fixed in v1.83.7; 30 advisories in 2026, five critical, so pin the current stable and don't expose the admin panel) ([security scorecard](../BENCHMARKS.md#part-4--gateway-scorecard-compliance--price--security--stability--observability)). On cost the model dominates, not the gateway: a 100K-token report ranges **$0.12–$3.01** (a **~25×** spread, [computed](../BENCHMARKS.md#part-3--real-world-token-cost-computed) 2026-11-30). Whatever alternative you pick, configure fallback: **rate limits alone caused ~⅓ of all LLM errors** in production telemetry ([Datadog, Mar 2026](https://www.datadoghq.com/state-of-ai-engineering/)).

**[LiteLLM](https://github.com/BerriAI/litellm)** is the default self-hosted LLM gateway — one OpenAI-compatible proxy in front of 100+ providers, virtual keys, budgets, load balancing. It's popular for good reason. But people go looking for alternatives for three honest reasons:

1. **Security posture.** LiteLLM published thirty advisories in 2026, five of them critical — including a pre-auth SQL injection (CVE-2026-42208) and a command-execution flaw reachable by any authenticated key that landed on CISA's Known-Exploited-Vulnerabilities list (CVE-2026-42271), with four LiteLLM CVEs now on that list. **Those two are fixed in `v1.83.7-stable`; run v1.111.0 or later** — if you run LiteLLM, pin to current stable and never expose the admin panel — but the track record sends some teams looking.
2. **They don't want to run a server at all** → a *hosted* gateway.
3. **They want lower latency or a different governance model** → a Go/Rust-native proxy, or an enterprise guardrail platform.

Here's the honest, data-backed map. Scores are ★1–5 from the [scorecard rubric](../BENCHMARKS.md#part-4--gateway-scorecard-compliance--price--security--stability--observability) (snapshot 2026-06).

## TL;DR — pick by your actual constraint

| Alternative | Type | Markup | Security | Reach for it when |
|---|---|---|---|---|
| **Bifrost** | Self-hosted (Go) | $0 | ★3.0 · 1 critical + 2 high advisories, fixed | You want LiteLLM's job but faster and with a far thinner advisory record |
| **Portkey Gateway (OSS)** | Self-hosted (MIT) | $0 | ★3.0 | You want built-in guardrail plugins and accept a frozen repo (no maintainer merges since 2026-05-25) |
| **Kong AI Gateway** | Self-hosted | $0 core | ★4.0 | You already run Kong (PII sanitization + RBAC need the Enterprise tier) |
| **Envoy AI Gateway** (now Agent Router) | Self-hosted (K8s) | $0 | ★3.5 | You're Kubernetes/Istio-native and want a CNCF-aligned proxy |
| **OpenRouter** | Hosted | ~5.5% | ★3.0 | You want zero ops and <!--omc-->~480<!--/omc--> models in five minutes |
| **Cloudflare AI Gateway** | Hosted | 0% | ★4.0 | You want a free, 0-markup hosted gateway with DLP/PII scanning |
| **Vercel AI Gateway** | Hosted | 0% | ★3.5 | You're on Vercel and want true 0% markup incl. BYOK |
| **new-api / one-api** | Self-hosted | $0 | ★1.5 | You need a China-friendly relay panel — *and will patch aggressively* |

> Same task, the **model behind the gateway can cost 25× more** ($0.12 vs $3.01 for one 100K-token report — a [25× spread](../BENCHMARKS.md)). Every alternative below lets you route cheap-by-default and escalate only when needed — that, not the gateway's own fee, is where the money is.

## If you want to stay self-hosted (just better than LiteLLM)

- **[Bifrost](https://github.com/maximhq/bifrost)** — the closest drop-in *upgrade*. Go-native, **0.71 ms** measured added latency per request (last clean run, 2026-10-03) — ~15× lighter than LiteLLM's 10.78 ms (different runs: Bifrost 2026-10-03, LiteLLM v1.111.1 on 2026-11-30 with the master key it now requires; the 2026-07 run gave 0.62 vs 5.83 ms, ~10×; [independent harness](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/overhead.json); the vendor's ~11µs claim did not reproduce there) — weighted key load balancing and fallbacks (adaptive load balancing and clustering are Enterprise-only) and a thinner advisory record — three in 2026 (one critical unauthenticated MCP stdio RCE with the default no-auth management API, one high RCE on dynamically linked builds, one high SSRF), all fixed in 2.1.0 or earlier, against LiteLLM's thirty. If your reason for leaving LiteLLM is performance or security hygiene, start here, but pin ≥2.1.0 and enable management auth rather than assuming a clean slate.
- **[Portkey Gateway (OSS)](https://github.com/Portkey-AI/gateway)** — MIT, 1.74 ms measured overhead on 2026-11-30, 2.65 ms in 2026-07 (marketed "<1ms" did not reproduce independently in either), with **guardrail plugins and fallbacks free to self-hosters** (circuit breaking and the MCP gateway are hosted/Enterprise — the OSS tree ships only a circuit-breaker call site, with no implementation and no MCP code). A rich guardrail set, but the repo has been frozen since 2026-05-25 and carries an unpatched high SSRF (CVE-2026-110719), so treat it as a pinned, self-supported dependency; upgrade path to the managed cloud if you scale.
- **[Kong AI Gateway](https://github.com/Kong/kong)** — if you already run Kong or APISIX, AI Prompt Guard plus Kong's mature auth and rate-limit plugins bolt onto infrastructure you already operate (★4.0 security, the highest self-hosted score; note PII sanitization, Model Armor and RBAC sit in the Enterprise tier, not OSS).
- **[Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway)** — built on Envoy, native to Kubernetes/Istio, with multi-provider routing and an MCP gateway (OAuth + CEL authz). Token QuotaPolicy budgets have been maturing since v1.0 and became a complete token-budget system in v1.3.0 (2026-11); no semantic cache. Now branded Agent Router (an Agentic AI Foundation project, same repository), it remains the cleanest fit for an Envoy-native platform team.

## If you'd rather not run a server (hosted alternatives)

- **[OpenRouter](https://openrouter.ai)** — the fastest start: change `base_url`, get <!--omc-->~480<!--/omc--> models behind one key, auto-failover, free zero-data-retention, EU region-lock. ~5.5% credit fee; no public SLA outside enterprise.
- **[Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/)** — **0% markup**, SOC 2 II / ISO 27001 / PCI / GDPR, with free DLP + PII scanning, guardrails and fallback. 100% SLA on Business+. The strongest free hosted option on compliance.
- **[Vercel AI Gateway](https://vercel.com/docs/ai-gateway)** — **true 0% markup including BYOK**, SOC 2 II, 99.99% SLA (Enterprise), ZDR option. The obvious choice if you already deploy on Vercel.

## If you need a China-friendly relay panel

- **[new-api](https://github.com/QuantumNous/new-api)** (<!--s:QuantumNous/new-api-->⭐ 52.7k<!--/s-->) is the most active successor to **[one-api](https://github.com/songquanpeng/one-api)** (<!--s:songquanpeng/one-api-->⭐ 37.5k<!--/s-->), the MIT original. They're great for multi-key, multi-provider reselling panels — but be clear-eyed: new-api carries a **cluster of 2026 CVEs** (IDOR auth-bypass, two SSRF, a SQLi/DoS), so sandbox it, restrict egress, and patch aggressively. See the dedicated [one-api vs new-api vs LiteLLM (Chinese)](one-api-vs-new-api-vs-litellm.zh-CN.md) breakdown.

## So, should you actually leave LiteLLM?

**Often, no.** Patched to ≥1.111.0 (v1.83.7 fixed the headline pair; 30 advisories landed in 2026, five critical) and kept off the public internet, LiteLLM is a healthy project with near-daily releases and the broadest provider coverage. Leave it when you have a *specific* reason:

- **Performance, and a thinner advisory record** → Bifrost (three advisories in 2026, fixed in 2.1.0)
- **Built-in guardrails & governance** → Portkey
- **Already on Kong/APISIX/Envoy/K8s** → the matching native gateway
- **Zero ops** → OpenRouter (fastest) or Cloudflare/Vercel (0% markup)

Full scorecard (compliance / markup / security / stability for 20+ gateways) and the reproducible cost tables are in the **[evaluation set →](../BENCHMARKS.md)**. Browse all gateways by need in **[Awesome AI Gateway →](../README.md)**.

---

*Found this useful? [⭐ Star the list](https://github.com/cuihuan/awesome-ai-gateway) — it's how the next engineer choosing a gateway finds it. CC0, no signup, no tracking, no vendor money.*
