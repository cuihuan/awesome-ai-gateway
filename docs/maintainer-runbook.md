# Maintainer runbook

How this list is kept current, written down so that any maintainer — a person, or the
scheduled agent that does the routine passes — follows the same contract. The rules
themselves live in [`CLAUDE.md`](../CLAUDE.md), [`CONTRIBUTING.md`](../CONTRIBUTING.md) and the
[curation policy](curation-policy.md); this file is the procedure that applies them.

Since 2026-11-30 the daily, weekly and monthly passes below run on a schedule from the
maintainer's own machine, under the maintainer's GitHub account, with the gates in the last
section enforced before anything is pushed. Every change it makes is an ordinary commit or
comment that can be reviewed and reverted like any other.

## Cadence

| When | Pass | Output |
| --- | --- | --- |
| Daily | Inbound triage, CI health, rolling snapshot review | merges with edits, replies, at most one dataset re-reviewed |
| Weekly (Monday, UTC) | What's new and Latest evaluations digest | dated, sourced items; pruning past the three-month window |
| Monthly (1st, UTC) | Link health, stale gateways, release tracking, published-count reconciliation | fixes, labels, a short maintenance record |
| On event | Security report, takedown request, contributor dispute | left for the human maintainer; never handled automatically |

## Daily pass

1. **Sync and look before acting.** Pull `main`. Read the last Daily update, CI and Link
   check runs. A mechanical failure (table alignment, a stale generated artifact) is fixed
   with `bash scripts/regen.sh`; anything else is reported, not patched around.
2. **Inbound triage.** For every open pull request and issue that is new or changed since the
   last pass:
   - Read the linked primary documentation and, for public repositories, the repository
     itself (licence, last push, archived flag, README). An HTTP 200 is not a capability
     test, and a failed fetch from one environment is not proof of downtime.
   - Apply the inclusion rules: on the request path, publicly available, active within 12
     months, no stolen or pooled-subscription quota, no reverse-engineered private APIs.
     Own-subscription routing keeps the provider-ToS / account-ban caveat.
   - Clean the entry: one factual sentence, licence if notable, one differentiator. Remove
     superlatives, volatile catalog counts, promotional credit amounts, untested latency or
     savings claims, and tracking parameters. Operator claims stay labelled as operator
     claims.
   - Place it low in the right section. Hosted relays go to the collapsed **New & unverified**
     block of Cost-first and get a row in the relay watch-list; nothing new enters the Quick
     comparison table or the scorecard.
   - Mirror the entry in `README.md` and `README.zh-CN.md`, keep the `<!--s:owner/repo-->`
     marker for public GitHub projects, and add release-worthy repositories to
     `data/projects.json`.
   - Integrate an accepted pull request as a merge commit that keeps the contributor's head
     as a parent, with the cleaned content in the merge itself, so the contributor gets merge
     credit while the daily refresh conflict is resolved against current `main`.
   - Always reply — on merge, on hold and on close. Thank the contributor, say what changed
     and why (cite the policy), say where it landed and what would change its status (for a
     relay: an unaffiliated `scripts/canary_check.py` run). Hold, rather than reject, when
     the only problem is evidence that could not be reached.
   - At most six integrations per pass; the rest wait for the next pass with a short
     acknowledgement if they have waited more than seven days.
3. **Rolling snapshot review.** The eight datasets tracked by `scripts/check_freshness.py`
   must never pass 30 days. When the oldest one is 21 days old or more, re-review it in full:
   every row against its current primary source, with the URL and review date recorded in
   the row, unverifiable rows marked as such, and generated tables and quoted figures updated
   in both languages, including hand-written claims such as "up to ~55×" on the guide pages and
   in `scripts/build_llms_txt.py`. Advance `as_of` only after that review. One dataset per pass.
4. **Gates, then push** (see below). If a gate fails and the cause is not mechanical, stop
   without pushing and leave a note for the maintainer.

## Weekly digest

- Sweep the past week of gateway news: releases with user-visible changes, acquisitions and
  shutdowns, security advisories that affect listed projects, protocol and pricing changes,
  and new independent measurements of gateways or model APIs.
- Each item is dated, carries a primary source (vendor announcement, advisory, release,
  paper), states the consequence for a gateway user in one sentence, and labels vendor-run
  numbers as vendor-run. Every URL is fetched before it is published.
- awesome-lint allows each URL once in `README.md` outside `<details>` blocks. When a source is
  already linked in another section, cite it in plain text ("arXiv 2611.07650, linked under
  Latest evaluations") instead of linking it again.
- `## 📰 What's new` keeps roughly three months. Older items move into the chapter or data
  file that carries their evidence, or are deleted when superseded.
- `## 📊 Latest evaluations` takes only measurements and audits, newest first.

## Monthly pass

- Link health (the Link check workflow), stale or archived gateways
  (`scripts/check_stale_gateways.py`), and release-tracking coverage for listed repositories.
- Reconcile every published size claim (README, `llms.txt`, `CITATION.cff`, repository
  description) with `scripts/count_entries.py`.
- Write a dated maintenance record in `docs/` when the pass changed anything substantive.

## Gates before every push

```bash
bash scripts/regen.sh          # regenerates derived artifacts and runs the unit suite
npx --yes awesome-lint         # blocking CI gate
git diff --check
```

Plus: no CJK characters outside the `*.zh-CN.*` files and the zh-CN data twins; no secrets
in the diff; English commit messages; no force-push; no hand-typed star counts.

## What is never automated

- Pull requests, issues or comments on other repositories, and any forum or social posting.
- Adding, probing, scoring or promoting the maintainer's own commercial gateways, Runix and
  Synthorai, in this list or in llm-gateway-bench (see the conflict of interest section of the
  README).
- Changing a scorecard value without rubric evidence, deleting an entry without a recorded
  reason, or changing repository settings, secrets or releases.
- Security reports, takedown or legal requests, and disputes between contributors.
