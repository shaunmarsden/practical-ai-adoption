# Find a work sample by business problem

Public snapshot checked 29 December 2026. Each link pins the inspected revision. Check the current branch before relying on a policy or product claim. Only the adoption repository is needed to search. Open sibling links for their original context.

Capability | Problem and original file | Evidence boundary
---|---|---
Governance | [restart drafting mistaken send](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/case-studies/fictional-ai-governance-decisions.md) | fictional authority
Financial modelling | [paid cover payback](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/case-studies/fictional-ai-workflow-finances.md) | conditional forecast
Architecture | [agent budget training record](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/architecture/assistant.md) | proposed read boundaries
Integration | [lost booking receipt](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/demonstrations/README.md) | SQLite simulation
Evaluation | [test unsupported claims refusal](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/evaluation-engineering/README.md) | synthetic replay
Procurement | [enterprise retention terms](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/enterprise-platforms/selection.md) | verify current contract
Delivery | [deputy handover](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/organisational-delivery/bracken-quay.md) | fictional support rehearsal
Strategy | [prioritise scarce investment](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/guides/plan-organisational-ai-investment.md) | decision aid
Change | [sustained use reviewer](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/examples/ternwick-adoption-ownership-example.md) | fictional intervention
Discovery | [interview process owners](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/organisational-discovery/interviews.md) | blank questions
Process design | [duplicate transaction approval](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/workflow-transformation/commercial.md) | paper design
Operations | [retire workflow](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/worksheets/ai-post-launch-review.md) | blank record
Research | [productivity studies](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/research/adoption-index.md) | see publication versions
Consulting | [challenge consulting forecasts](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/case-studies/engagements/review.md) | internal review
Pilot assessment | [pilot readiness](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/tools/pilot-readiness/README.md) | cannot verify truthful inputs
Facilitation | [local decision record](https://github.com/shaunmarsden/practical-ai-adoption/blob/d24f747518ca20379115972ef47f7aaa812e65f1/tools/workbench/README.md) | no reader evidence
Commercial discovery | [sales business case](https://github.com/shaunmarsden/practical-ai-sales-workflows/blob/c69215d66fc36ebbeccd9757e071e02ff665b615/evaluations/aldercroft-business-case-review.md) | worked review
Team adoption | [review team experiment](https://github.com/shaunmarsden/ai-for-commercial-teams/blob/76b32e380a7a9135c63ee58692cfc5b4bfc54bda/checks/team-experiment-review.md) | prompt for judgement
Comparison | [fair comparison method](https://github.com/shaunmarsden/sales-proof-bench/blob/12f5d44b51ac8ec4edb3d2a37941d563a20a0650/methods/fair-comparison.md) | protocol only
Portfolio | [human approval portfolio example](https://github.com/shaunmarsden/portfolio/blob/ee00b58edd8d65b6fb082ad69d25604ee89c32b0/human-approved-workflow.html) | presentation only
Tool selection | [choose sibling tools](https://github.com/shaunmarsden/sibling-projects/blob/086bb6ad097aa05a122b48e5e020ff35619352fc/ROUTER.md) | routing guidance
Investment economics | [demand growth reviewer constraint](https://github.com/shaunmarsden/practical-ai-adoption/blob/f49c5ac0cf95e1afbcbb4dd34186ee8e56f6d3e8/adoption-economics/README.md) | forecast only
Professional learning | [unaided interview practice tracker](https://github.com/shaunmarsden/practical-ai-adoption/blob/f49c5ac0cf95e1afbcbb4dd34186ee8e56f6d3e8/professional-learning/README.md) | no competence recorded
Technical portfolio | [technical work quoting release](https://github.com/shaunmarsden/practical-ai-adoption/blob/f49c5ac0cf95e1afbcbb4dd34186ee8e56f6d3e8/docs/portfolio/index.html) | fictional presentation
Local inference | [SmolLM2 exact lookup placeholder](https://github.com/shaunmarsden/practical-ai-adoption/blob/f49c5ac0cf95e1afbcbb4dd34186ee8e56f6d3e8/local-model-experiments/README.md) | eight tasks
Release assurance | [degraded HOLD controls](https://github.com/shaunmarsden/practical-ai-adoption/blob/f49c5ac0cf95e1afbcbb4dd34186ee8e56f6d3e8/release-assurance/check.py) | offline replay

## Verify the work behind the links

Run from the root with Python 3.10 or later. See the [research register](../research/adoption-index.md) for study dates and populations. Interpret the operational cases with the [knowledge map](../KNOWLEDGE-MAP.md). For cash claims compare [ledger assumptions](../tools/financial-measurement/README.md) with the actual evidence for cancellation. For a supplier decision verify a dated [product source](../enterprise-platforms/sources.md) and obtain the terms for the specific tenant.

| Question | Executable evidence at the pinned base | Remaining gap |
|---|---|---|
| Can an exhausted assistant continue? | python3 -m unittest discover -s architecture runs 15 [policy checks](../architecture/test_designs.py) including the zero balance regression | No provider billing control tested |
| Is a lost receipt safe to retry? | python3 -m unittest discover -s demonstrations runs 12 [workflow tests](../demonstrations/test_workflows.py) | Mock receipts cannot establish real provider semantics |
| Are supplier examples internally consistent? | python3 enterprise-platforms/check.py checks 29 IDs and arithmetic | No tenant inspection |
| Can a high average hide failure? | python3 evaluation-engineering/evaluate.py should exit 1 with [HOLD](../evaluation-engineering/sample-report.json) | Simulated observations only |
| Do the case ledgers reconcile? | python3 case-studies/engagements/check.py checks six forecasts and four arithmetic examples | No audited results |

## Integration check

The original 21 entries retain their pinned revisions. Five additional entries pin f49c5ac. Run `python3 portability/check.py` for the 12 original and [five additional questions](integration.json). The check enforces the first result or expected absence, current local file existence and pinned URL format. It does not contact GitHub. See the [integration record](../PROGRAMME.md) for remote verification and extra matches.

## Search and inspect misses

Run `python3 portability/find.py "paid cover"` or omit the argument to replay [12 frozen questions](questions.json). [Index](index.json) fields are stable ID, capability, problem, evidence limit and public URL. The script orders up to three entries by distinct matching words in problem and capability, breaking ties by ID. No file content is searched.

[First output](first.txt) records question, target ID and returned IDs. All 11 known targets ranked first and the unsupported client outcome query returned nothing. Extra matches were cases for the sales question, process for portfolio approval and commercial for deputy handover. Shared words such as case produce these distractors. No target missing in this set. No audited client outcomes were located. The labels were written with the questions visible. This is a navigation regression, with no semantic retrieval, RAG or independent relevance assessment. Inspect originals before answering. When adding an entry, verify anonymous access to the exact public commit and file and retain this first output.

## Recover locally

From the public clone, fetch main and choose a new backup filename outside the working tree. This intentionally selects one public ref. Keep copies on separate storage and record the expected SHA with each. Repeat separately for any public sibling you need offline after verifying its URL.

```sh
git fetch origin main
git rev-parse origin/main
git bundle create ../adoption.bundle origin/main
git bundle verify ../adoption.bundle
git init ../restored
git -C ../restored fetch ../adoption.bundle refs/remotes/origin/main
git -C ../restored switch --detach FETCH_HEAD
git -C ../restored rev-parse HEAD
```

Local rehearsal verified a complete bundle and fetched d24f747518ca20379115972ef47f7aaa812e65f1 into an empty Git repository. All 16 adoption paths existed and all five exact public sibling files were fetched anonymously. No sibling was modified.

Git history contains committed files and ancestry reachable from the selected ref. Other branches, uncommitted work, external assets and linked repositories need separate preservation. GitHub hosts PR discussions, reviews, issues, Actions logs and deployment records separately. Save necessary public records with URL, revision and date before expiry. A bundle cannot recover those records or ChatGPT conversations. Keep durable decisions in reviewed files. Do not import private chat transcripts.

## Fresh assistant prompt

> Read AGENTS.md, PROJECT-CONTINUITY.md, KNOWLEDGE-MAP.md, CAPABILITY-EVIDENCE.md and EVIDENCE-STATUS.md. Report the current SHA and open PRs or state that remote state is unavailable. Use portability/index.json to locate public sources for my question. Open the cited files and compare pinned with current revisions. Distinguish fictional assumptions, executed checks and missing independent evidence. Report exact paths, revisions, failed checks and what remains unknown. Use public files only. Make no changes.
