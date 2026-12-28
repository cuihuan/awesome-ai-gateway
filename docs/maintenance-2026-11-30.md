# Community maintenance — 2026-11-30

## Review contract

Same contract as the [2026-11-02 record](maintenance-2026-11-02.md): every open PR and issue was read against `CONTRIBUTING.md` and the [curation policy](curation-policy.md), the primary documentation of each entry was fetched on 2026-11-30, and operator claims stay labelled as operator claims. Each verdict came from a reviewer and was then checked by a second, independent reviewer before it was applied. The procedure is now written down in the [maintainer runbook](maintainer-runbook.md).

## Pull requests

Integrated as real merges: each PR head is a parent of its merge commit, and the cleaned bilingual entry is in the merge itself, so contributors keep merge credit while the daily-refresh conflicts are resolved against current `main`. Typical edits: superlatives, volatile catalog counts, promotional credit amounts and tracking parameters removed; hosted relays placed in the collapsed **New & unverified** block with a relay watch-list row; operator-run tests labelled as such.

| PR | Entry | Contributor |
| --- | --- | --- |
| #178 | Code By AI | @moutsea |
| #179 | TheRouter.ai | @cmzz |
| #181 | Agentik | @gaultier-1337 |
| #182 | cheapaimodel | @nicho810 |
| #183 | LocalAI | @ZYZ666-RGB |
| #184 | AnyAPI.ai | @es697 |
| #185 | MartLLM (formerly UberLLM) | @al-global-tech |
| #187 | Atlas Cloud | @binyangzhu000-sudo |
| #188 | nife-litellm | @nida |
| #189 | ByMorning | @JohnRising |
| #190 | GEN202 | @maximsoldatkin |
| #191 | Outer Labs | @farhan-thsys |
| #192 | Wiro AI | @EminBudak |
| #193 | Velobase | @Bestbbb |
| #197 | Phase Router | @evgeniy-phase-ai |
| #199 | TopxAI (domain move + route wording) | @UnbelievableT |
| #200 | Powerspring | @poolside-ventures |
| #201 | Rapid Router | @nikhilsukhramani-maker |
| #202 | HiAPI | @shubing-lab |
| #203 | Weave Router (repo move workweave/router -> weave-os/router) | @SammyTourani |
| #204 | A WAF That Reads the Prompt: OWASP CRS for LLM and MCP (Essential reading) | @themsquared |
| #205 | MAQPNA | @drvt69talati |
| #207 | SmarToken | @LiuXiyun |
| #208 | tokio-prompt-orchestrator | @Mattbusel |
| #209 | Inferbase | @visvishw |
| #210 | Yabanin Core | @ReiReiRei |
| #211 | Lazu | @molly-lazu |
| #212 | ControlClaw | @madarco |
| #213 | canary_check treats punctuation as a separator in capability_hit | @vvvvking |
| #214 | OpenProxyAI | @Rayyan-Oumlil |
| #215 | AI Code With | @DengZY123 |
| #217 | BaseLLM | @ramazanbase |
| #219 | Janus Edge | @Ryan-Torvanis |
| #221 | Enterplace | @eliransu |
| #222 | CrowLLM | @crowtf |
| #223 | Kaeso (entry refresh + identity matrix row) | @dvnold |
| #225 | llm-fallback-proxy | @zhaoxinxin463169493-sketch |
| #226 | ModelFold | @AIModelFold |
| #227 | Anyray | @0xYarden |
| #228 | LLMTR | @knowhycodata |
| #229 | Free LLM API Hub (Related lists) | @pacocartones |
| #231 | FreeAITokens | @cavewebs |
| #232 | 321AI | @321aicc |
| #233 | Latentide | @latentide |
| #235 | Bridge by Wekoya | @InnovateTechWorld |

Closed with the policy reason in the reply:

- #180 — superseded: its `release_tracked_repos` change was already on `main`.
- #194 Qora API — margin floor: about 30% of provider list price with no stated source of capacity or named operator.
- #224 Kantro — pooled consumer-subscription capacity resold as API access (criterion 4).
- #234 Modelseed and modelseed-bench — closed by its author. The relay's catalog includes a route served from per-seat Kiro subscriptions resold as API access, the same reading as #224, so it cannot be listed while that route is offered. The author resubmitted modelseed-bench on its own as #237, which was merged the same day after a review of the v1.1.0 code (key scoping fixed, hard-coded prices removed), under Test and audit a gateway and labelled operator-built.

Held, labelled `awaiting-author`, each with the exact evidence that would change the decision:

- #155 Paidyun — the domain does not resolve from public DNS (Google and Cloudflare return NXDOMAIN; the registry shows "server hold"), so nothing can be verified.
- #186 CodeI Lab — sells credit at about 0.07 of list price at its published rates without saying where the capacity comes from; no legal entity is named.
- #196 OpenCheap — its own docs say buyer requests can run on third-party sellers' keys, including spare Z.ai GLM Coding Plan capacity.

## Issues

| Issue | Disposition |
| --- | --- |
| #195 Opper | Moved out of the relay fold to Enterprise & compliance (published fees, no token markup); ISO/IEC 27001 cited as vendor-stated; usage metadata retention corrected to five years. Resolved. |
| #216 NovAI | Entry note updated with the operator-reported defects and the third-party test it cites; stays New & unverified, because only an unaffiliated fidelity reproduction can change that. Resolved. |
| #220 AstraPro | Added as New & unverified with a watch-list row; the site's own pricing formula is recorded as checkable fact. Resolved. |
| #146 Historical evidence | All eight tracked datasets re-reviewed row by row (below); the Daily update workflow went green on run 46348826252. Closed. |
| #11 / #12 / #13 | Standing issues, kept open. #12: the NovAI operator's follow-up (reproduction cost; a refresh window for verification labels) answered; the refresh-window idea is noted for a curation-policy review. |

## Snapshot re-review

`data/models.json`, `gateways_eval.json`, `free_tiers.json`, `data_retention.json`, `identity_matrix.json`, `supply_chain.json`, `mcp_gateways.json` and `topup_terms.json` were re-reviewed against their current primary sources, with English review notes, and `as_of` set to 2026-11-30 only after that. Consequences that reach the reader:

- DeepSeek V4-Flash now uses peak pricing in the cost engine, so the 100K-token report costs **$0.12 on DeepSeek vs $3.01 on GPT-5.5 (25×)**, replacing July's $0.03 vs $3.01 (106×). The four per-task tables span **42–55×** cheapest to priciest.
- Six guide pages, the README intro and `llms.txt` still said "100×+" or "$0.03"; they now quote the dated 2026-11-30 figures, and `docs/launch-posts.md` carries a warning that its July figures are stale.
- 20 new model rows; Artificial Analysis scale v5.0.2; OpenRouter catalog count 475.
- Envoy AI Gateway now points to its new home, Agent Router (`theagentrouter/agent-router`, same repository id).

## Testing and anti-cheating tooling

- `scripts/canary_check.py` v2: Anthropic protocol (`--protocol anthropic`), repeated trials (`--trials`), a fake-streaming probe (`--stream`), hidden-prompt and completion-padding token probes, key redaction, an INCONCLUSIVE verdict when no probe ran, and a JSON report (`--json`, hosts only). #213's separator fix is included.
- README: new section **🧪 Test and audit a gateway** (EN and zh), 38 tools and methods in five groups (39 after #237): load and overhead, availability, protocol fidelity, model and billing integrity, security and guardrail testing. Vendor-run tools are labelled.
- Handbook: new chapter 9, [Testing and auditing a gateway](gateway-testing.md), in both languages.
- Overhead figures across 12 files now use llm-gateway-bench run 46358449282 (2026-11-30), the first run with all five gateways after the Bifrost fix below: Kaeso 0.22 ms (request logging off), GoModel 0.41 ms (image digest `sha256:f5c32817927d`, the Docker Hub `0.2.7` tag), Bifrost 0.57 ms, Portkey OSS 1.27 ms, LiteLLM 6.62 ms (with the master key LiteLLM now requires). An earlier run that day (46344329612, slower runner, no Bifrost) measured 0.45 / 0.74 / 1.74 / 10.78 ms, and a third (46339571983) measured LiteLLM at 13.99 ms; the pages now say that absolute figures move by up to about 2× between runners and compare gateways within one run. "Lowest overhead" claims were withdrawn.
- llm-gateway-bench: a failed setup is no longer published as a fidelity verdict (an inconclusive result keeps the last clean row and records `last_attempt`), each gateway's steps are gated on its own start-up, LiteLLM runs with a throwaway master key, Bifrost's readiness check uses `/health`, Bifrost's default inference auth (on for new deployments since transports v2.2.6) is switched off in the harness (its 401 "virtual key is required" was reproduced locally first, then the fix was verified in CI), PRs #1 (GoModel), #4 (TheRouter) and #6 (Kaeso) were merged and #7 closed (pooled account groups). The standing disclosure first named Synthorai, which the leaderboard probed, alongside Runix, which it did not; later the same day Synthorai was taken off the leaderboard and the price matrix entirely (it is no longer probed; its earlier raw results stay in `data/results/`).

## News, evaluations and reading

- What's new: 14 new items (2026-10-14 to 2026-11-30); items before September moved into a collapsed block.
- Latest evaluations: 10 new rows, including the 2026-11-30 companion-benchmark run, the Dragos canary study, the Artificial Analysis Endpoint Accuracy Index v1.1 and RouterArena's removals.
- Essential reading: unheaded entries moved under their sub-headings; a new **Testing & evaluating a gateway** sub-heading. Sources already linked in another section are cited there in plain text, because awesome-lint allows each URL once.
- #236, a fourth post by the same Solo.io author, was merged with an affiliation and license caveat.

## Automation

A scheduled maintainer now runs the daily, weekly and monthly passes of the [runbook](maintainer-runbook.md) from the maintainer's machine (launchd, 11:17 Beijing time). Its writes are limited to the two repositories and its own state directory, a push needs a passing gate run for that exact commit, it cannot force-push, open PRs elsewhere or change repository settings, and it reports only anomalies to the maintainer.

## Outbound

Six vetted submissions, one per list, each disclosing maintainership: [tensorchord/Awesome-LLMOps #1322](https://github.com/tensorchord/Awesome-LLMOps/pull/1322), [one2nc/awesome-inference-engineering #34](https://github.com/one2nc/awesome-inference-engineering/pull/34), [taishi-i/awesome-ChatGPT-repositories #370](https://github.com/taishi-i/awesome-ChatGPT-repositories/pull/370), [talhaanwarch/awesome-llmops-platforms #29](https://github.com/talhaanwarch/awesome-llmops-platforms/pull/29), [InftyAI/Awesome-LLMOps #761](https://github.com/InftyAI/Awesome-LLMOps/issues/761) and [1c7/chinese-independent-developer #2035](https://github.com/1c7/chinese-independent-developer/pull/2035). Details and the lists that were vetted and skipped were logged in internal maintainer notes (`OPERATIONS.md` §4, archived outside this public repository).

## Publication checks

`scripts/count_entries.py` counts 288 distinct entries; the advertised figure stays 280+. `bash scripts/regen.sh` (365 tests), `npx --yes awesome-lint` (0 errors), `git diff --check` and `python3 scripts/check_freshness.py` (all eight datasets fresh) pass.

## Known gaps

- Absolute overhead figures differ by up to about 2× between GitHub-hosted runners (two runs on 2026-11-30), so the monthly figure is one sample; only same-run comparisons are meaningful.
- Portkey OSS's streaming fidelity request errored in this run and is recorded as inconclusive; its published 1/3 is from an earlier measurement.
- Three papers were read as abstracts only (arXiv 2611.07650, 2610.36801, 2610.37086) and are labelled so.
- The Anthropic September 2026 threat report is left out, because two reviewers disagreed about its model-swap wording.
- sindresorhus/awesome now requires a human-written PR and four genuine reviews, so that submission stays with the maintainer.
