# Community maintenance — 2026-12-01

Monthly pass of the [maintainer runbook](maintainer-runbook.md), run by the scheduled maintainer on 2026-12-01 (UTC). Same contract as the [2026-11-30 record](maintenance-2026-11-30.md): every claim below was checked on 2026-12-01 against the GitHub API or the live page, and a failed fetch is reported as "could not be fetched from this environment", never as proof of downtime.

## Daily checks

- CI on `awesome-ai-gateway` and `llm-gateway-bench`: every run since 2026-11-30 is green.
- Inbound: no open pull request or issue changed since the previous pass. #155, #186 and #196 stay held (`awaiting-author`); #11, #12 and #13 are standing issues with no new comments. `llm-gateway-bench` has no open pull requests or issues.
- Snapshot review: all eight tracked datasets carry `as_of` 2026-11-30 (0 days old, limit 21), so no dataset was re-reviewed and no date was moved.

## Link health

The Link check run of 2026-11-30 (19:00 UTC) reported 49 errors, 45 of them repeats across the two languages. Triage:

| Link | Finding on 2026-12-01 | Action |
| --- | --- | --- |
| `github.com/romgX/openrelay` | GitHub API `users/romgX` and `repos/romgX/openrelay` return 404; github.com returns 404. A repository search finds no renamed copy. | OpenRelay removed (EN + zh). Criterion 2, publicly available, no longer holds. |
| `github.com/Veloera/Veloera` | The `Veloera` organisation exists with 0 public repositories; github.com returns 404. | Veloera removed. |
| `github.com/caelum0x/railyard` (Relay, Switchyard) | `users/caelum0x` returns 404 (account deleted, renamed or suspended; which one was not established); the repository returns 404. | Relay and Switchyard removed. Both entered on 2026-10-28 (PRs #151, #152). |
| `github.com/ArmorerLabs/Armorer-Guard` | Organisation exists with four public repositories, none of them Armorer-Guard; repository returns 404. The reason (deleted, private, renamed) was not established. | Armorer Guard removed from the list. Its row in `data/mcp_gateways.json` keeps the 2026-11-30 `repo_status` note, so the evidence is preserved. |
| `github.com/diegosouzapw/OmniRoute/issues/4118`, `/5600` | The repository moved to `cheaper-inference/OmniRoute` (API `full_name`); both issues exist there and are closed, with the titles the comparison page quotes. | The two issue links in `compare/coding-agent-routers-2026` (EN + zh) now use the new owner. Repository links redirect and were left alone. |
| `github.com/QuantumNous/new-api/blob/main/service/token_estimator.go` | The file was removed from `main` on 2026-10-07 (commit `bb28f2c`, token counting moved into a module). It still exists at the commit the chapter already cites for that row. | Link pinned to `c27d1ef` (2026-07-29) in `docs/gateway-anatomy` (EN + zh), which is also what the curation policy prefers over a branch head. |
| `cuihuan.github.io/.../cost-calculator.zh-CN.html` | No such page exists in the repository; the English calculator is the only one. | Two links in `README.zh-CN.md` now point to `cost-calculator.html`. |
| `github.com/cuihuan/llm-gateway-bench/blob/main/data/overhead.json` | HTTP 503 from github.com during the run (transient). The file exists on `main`. | None. |

Entries removed: 5 (OpenRelay, Veloera, Relay, Switchyard, Armorer Guard); their release-tracking rows (`Veloera/Veloera`, `romgX/openrelay`, `caelum0x/railyard`) were removed from `data/projects.json`. If any of these projects returns at a public URL it can be re-added through the normal submission path.

Follow-ups finished by hand on 2026-12-01 after the agent's run (page fetching had failed with a model error, so the agent left them open):

- `helicone.ai/blog/joining-mintlify` (BENCHMARKS, EN + zh): confirmed 404 and **removed**; the Mintlify announcement beside it (HTTP 200) carries the acquisition fact.
- `support.claude.com/en/articles/8114526-how-will-i-be-billed` (failover-reliability, EN + zh): confirmed 404; replaced with the support centre's current **Paid plan billing FAQs** (`articles/8325618-paid-plan-billing-faqs`, HTTP 200).
- `apiflux.ai`: **522 from two independent checks** (the CI link checker and a direct fetch), so the entry is kept but now says the hosted site could not be reached on 2026-12-01 — flag, not removal; re-check at the next link pass.
- `apipark.com` answered **200** (the 525 was transient) — unchanged. `aigatewayhq.com/platform/`, `china-aiapi.com` and the `alibabacloud.com/help/...` pages could not be fetched from this environment (TLS/timeouts, possibly the local egress path); that is not evidence of downtime, so those entries were left unchanged.

## Stale gateways

`scripts/check_stale_gateways.py` **ran later on 2026-12-01** (138 release-tracked repos, full coverage, 0 fetch errors): two stale-but-unlabelled entries were found — `Helicone/ai-gateway` (no push in 375 days) and `metatool-ai/metamcp` (archived) — and both entries now carry the ⚠️ marker. The release-tracking scan below did read the archived flag and last push of the 61 listed repositories that were not yet tracked, so that subset was covered too.

- `nullsink/nullsink` is archived (read-only, last push 2026-08-20) but its entry carried no ⚠️ marker. The entry now says the source repository is archived and the hosted service was not re-checked (EN + zh).

## Release tracking

Twenty listed gateways and proxies that publish releases were missing from `release_tracked_repos` and were added: `GetSHIM/shim`, `HotRiceNoodles/CrossLink`, `Mattbusel/tokio-prompt-orchestrator`, `NeuralTrust/TrustGate`, `Omega-JS-Stack/omega`, `Rayyan-Oumlil/OpenProxyAI`, `anthony-chaudhary/fak`, `astaxie/TokenHub`, `eliransu/enterplace`, `geeks-accelerator/ollama-herd`, `inference-gateway/inference-gateway`, `madarco/controlclaw`, `bladedevoff/stuntd`, `crp4222/PrivAiTe`, `nehadangwal/sentrynode-gateway`, `siva010928/agnos-proxy-oss`, `shihabshahrier/freelm`, `spenceclark/Vessel`, `timchosen/freeaitokens` and `zangxin75/token-efficiency`. Each has a release published within the past 12 months (latest release read from the API on 2026-12-01). Testing and audit tools with releases (for example garak, PyRIT, promptfoo, uptime-kuma) were not added: they are not gateways. `EinStack/glide` and `bricks-cloud/BricksLLM` last released in 2024 and 2025 and stay untracked.

## Published count

`scripts/count_entries.py` counts 283 distinct entries (288 before the five removals). The advertised figure stays 280+ in `README.md`, `README.zh-CN.md`, `llms.txt`, `CITATION.cff` and `index.html`. The GitHub repository description is human-only; its current figure was not checked.

## Publication checks

`bash scripts/regen.sh` (365 tests), `npx --yes awesome-lint`, `git diff --check` and `python3 scripts/check_freshness.py` pass before the push.
