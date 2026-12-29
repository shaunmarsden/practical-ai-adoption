# Programme evidence audit

Baseline [e0ae0f0](https://github.com/shaunmarsden/practical-ai-adoption/commit/e0ae0f0cd5f058471edce1933167cbeb5ed98767), after Rillford. This is an assistant-operated inventory, reference check and targeted review. It is neither independent assessment nor a claim-by-claim replication. The [research index](adoption-index.md) separates published evidence from local choices. The [capability index](../CAPABILITY-EVIDENCE.md) links each sample to a check and limitation.

## Scope and status

The baseline has 134 tracked Markdown files. These include 23 guides, 16 evaluation documents, 16 example files, four case studies, 14 evidence files, nine worksheets and seven research documents. Counts describe files, not studies. The programme also has discovery, delivery and workflow packages, a financial calculator and two browser applications. Reproduce the inventory with `git ls-tree -r --name-only e0ae0f0` and group Markdown paths by first directory.

| Area | Finding | Consequence |
| --- | --- | --- |
| Research and references | The [decision synthesis](organisational-ai-decision-evidence.md) describes private reviews. The public links alone cannot reconstruct their selection or methods. The [publisher list](official-ai-adoption-resources.md) mixes advice and company illustrations. | Quote specific primary evidence. Do not represent this collection as a systematic review. |
| Guides and evaluations | The introduction and gap summary in [Evidence Status](../EVIDENCE-STATUS.md) and the README said seven newer guides. The unscored table has twelve rows. This audit removes the stale count. | Preserve dated scores. The seven scenario-specific rubrics are a different count. The original comparison matrix does not cover every later example. |
| Claims needing support | The README comparison with four other projects records a personal search. No pinned comparison versions or reproducible search protocol accompany it. | Treat the absence of a result as an observation. Avoid claims of uniqueness or superiority. |
| Practice and impact | The [fact-check failure](../evidence/real-use-ai-assisted-fact-check-failure.md) and [handover account](../evidence/real-use-reusable-handover-workflow.md) are reported experiences. [Workbench use](../evidence/workbench-owner-use-2026-11-08.md) was assistant-operated. | No basis here for inferring guide effectiveness, observed first-time reader behaviour, independent scoring or client impact. |
| Implementation and cases | [Workflow evidence](../workflow-transformation/evidence.md) records design challenges. [Financial evidence](../evidence/financial-measurement-2026-12-11/README.md) retains a failed calculation test. [Rillford](../case-studies/rillford.md) connects previously separate decisions. | Separate fictional events, desk checks and executable tests. Maintain this distinction when adding later work. |
| Work in progress | [A06 rollout](https://github.com/shaunmarsden/practical-ai-adoption/pull/142) and [A07 engagements](https://github.com/shaunmarsden/practical-ai-adoption/pull/143) were draft at the baseline. | Both subsequently merged, at 3f637f9 and 9079962 respectively. See the [rollout review](../organisational-delivery/evidence.md) and [engagement review](../case-studies/engagements/review.md). |

## Historical methodology findings

Drafts [73](https://github.com/shaunmarsden/practical-ai-adoption/pull/73) and [74](https://github.com/shaunmarsden/practical-ai-adoption/pull/74) still matched the heads recorded in the [historical review](../evidence/organisational-governance-2026-12-10/historical-review.md). Comparing its base 498cd08 with this baseline showed no changes under tools/pilot-readiness/v2 or docs/pilot-readiness.

- The [adversarial archive](../tools/pilot-readiness/adversarial/README.md) calls V1 current. Read that wording historically. The [V2 comparison](../tools/pilot-readiness/v2/comparison.md) withholds all 23 observable adverse cases when faithfully entered. This does not mean all 30 cases were adverse or that V2 reads contradictory notes. Migration and the offline route have separate V2 checks.
- AD-19 and N16 remain counterexamples to any claim of reliable evidence detection. A person must inspect the actual records, authority and appropriate thresholds for scope and impact. Inspect [V2 methodology](../tools/pilot-readiness/v2/METHODOLOGY.md) before interpreting a complete record.
- The [external review pack](../evaluations/pilot-readiness-independent-review/README.md) is prepared and unrun. Independent judgement, comprehension of non-approval wording and selection of the correct route remain open. The frozen recommendations predate the comparison but were produced within the same development process.
- Historical AR-08 concerns icons. GET requests to the Pages host at /favicon.ico and /practical-ai-adoption/favicon.ico both returned 404 again. This confirms missing resources at those paths only. It does not establish an application error.

## Reference check and first failures

For the baseline, extract distinct inline HTTP(S) destinations from tracked Markdown with the expression below. Fetch public URLs with redirects enabled, a 20-second limit, HTTPS only and normal certificate checks. Count the final HTTP status. This excludes bare text URLs, reference-style links, embedded app routes and links generated at runtime. Availability can change. A 200 response says nothing about the claim or page contents.

```text
\]\((https?://[^)\s]+)\)
```

Of 114 distinct URLs, 104 returned 200. No inline URL returned 404. The following ten need separate handling.

| Observation | Affected references | Action |
| --- | --- | --- |
| Eight 403 responses | NBER landing pages w31161, w33777, w33795 and w34836, PDFs w31161 and w33795, DOI 10.1093/qje/qjae044 and the Medium link in the [Ng notes](andrew-ng-ai-adoption-resources.md) | Restricted access in this check. Used the journal page for the support study and the publisher's indexed abstract for w33795. Do not silently transfer the journal estimate to an earlier working paper. |
| One 503 response | Springer article 10.1007/s10664-026-10889-1 in the decision synthesis | Unverified here. Recheck before relying on its maintenance result. |
| One 301 followed by certificate failure | Anthropic enterprise PDF in the publisher list | Redirect target on www-cdn.anthropic.com failed local certificate verification. No bypass. Its current accessibility is unknown. |

Baseline local Markdown checks found no missing relative files. A separate heading check matched all 16 relative Markdown fragment occurrences against lower-case headings with punctuation removed and spaces replaced by hyphens. This simple check does not simulate every GitHub heading rule.

## Reproduction and limits

Run the [selected checks](../CAPABILITY-EVIDENCE.md#reproduce-selected-checks) and `python3 .github/scripts/repo_checks.py`. Local results were 74 JavaScript tests, eight Python pilot tests and six financial tests passed. The V2 comparison retained AD-19 and N16. These checks do not retest publication, workplace outcomes or reader comprehension. For this baseline the [repository checks](https://github.com/shaunmarsden/practical-ai-adoption/actions/runs/52517638899) and [Pages run](https://github.com/shaunmarsden/practical-ai-adoption/actions/runs/52517636508) succeeded. These runs belong to the baseline, not a later branch.

Before integrating the two later packages, after adding the indexes, the same scan covered 125 distinct destinations. Of these, 114 returned 200. The ten earlier exceptions persisted. The additional 403 was the Oxford journal article linked in the research index. The publisher page was readable through web retrieval, including its publication date, study population and abstract, despite the command-line refusal. Local checks passed on 138 tracked Markdown files and all 19 relative Markdown heading references matched.
