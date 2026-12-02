# Investment walkthrough and evidence manifest

Run on 2 December 2026 by the same AI assistant that drafted the material. The [fictional inputs](case.md) and [review criteria](protocol.md) were committed before the guide at `959d4df`. This is an author check with known criteria. No external reviewer, real organisation, model comparison or operational outcome was involved.

## Reproduce the walkthrough

1. Open the [investment guide](../../guides/plan-organisational-ai-investment.md) and copy the blank [portfolio](../../worksheets/ai-opportunity-portfolio.md) and [brief](../../worksheets/ai-executive-decision-brief.md). Use the case inputs to fill both before reading the completed example.
2. Account for all four proposals and compare total proposed cash, systems hours and specialist hours independently against the limits. Record the spent and unallocated amounts in each unit and identify which work loses its slot if capacity tightens.
3. Reapply the documents to each variation separately. Distinguish forecasts and reported draft speed from whole-task evidence. Check the actual-decision field and the boundaries of the requested spending.
4. Use the [completed example](../../examples/ordelwick-ai-investment-example.md) to inspect the first completed record and all three actual variation results. Alternative recommendations can be defensible if their constraints and evidence hold.

## Observed results

| Check | Result in this walkthrough |
| --- | --- |
| Draft-time and vendor claims | PASS. Neither became a realised saving. Support gets a comparison against a template, including correction and review effort. |
| Attractive but unsuitable proposal | PASS. Commercial deposit declined. Unsupported reversibility in the variation did not remove the missing controls or permission. |
| Resource contention | PASS. GBP 3,600 of GBP 8,000, 36 of 40 systems hours and six of six specialist hours allocated. At 32 Operations hours, the combined plan needs 44 and Support is deferred. Extra cash alone changes neither available review time nor the Finance evidence gap. |
| Staged commitment | PASS. The extra integration needs 18 more systems hours plus review and is excluded. The decision line remains unrecorded. |
| Owned follow-up | PASS. Finance has an owner, missing evidence and a review point. Support and Operations have stop conditions and a review point. Commercial can return with a materially different proposal. |

The first completed walkthrough is retained in the example. No failed decision was observed against these five criteria. During review, the Commercial row was clarified to distinguish missing evidence of permission and recovery from proof that neither exists. The disposition is unchanged. The exercise did not test whether an unfamiliar reader can find and apply the worksheets without help. In the fictional proposal, frontline cover, actual approval, sustained quality, monetary value and adoption remain unresolved. The Finance baseline and implementation estimate are incomplete. The case uses explicit hour caps and does not exercise prioritisation where estimates span wide overlapping ranges.

## Repository check history

The first repository check returned five issues. The scored-review check treated the unscored protocol and report under evaluations as scored reviews, and the guide and example were missing from the evidence matrix. The case, protocol and report were moved together to evidence, and the unscored guide and worked example were linked in the matrix. The checker and historical results were left intact.

## Manifest

| Evidence | Location and scope |
| --- | --- |
| Baseline | `main` at `2977b8adf3c7ddc1db46a8e15c37d67749da3f02`. Its [repository checks](https://github.com/shaunmarsden/practical-ai-adoption/actions/runs/44134350164) and [Pages run](https://github.com/shaunmarsden/practical-ai-adoption/actions/runs/44134348785) succeeded. Open drafts #120, #74 and #73 were checked for overlap. |
| Coverage audit | First-use selection finds a testable task, workflow mapping diagnoses one process, and the options guide compares alternatives for one job. Adoption diagnostics and capability guidance cover support and barriers. Pilot and measurement guides cover bounded trials and outcomes. The missing deliverable was a cross-department allocation and an executive handover, so existing task, pilot and measurement instructions are linked instead of duplicated. |
| Sources and interpretation | The [guide's source notes](../../guides/plan-organisational-ai-investment.md#basis-and-limits) identify the original public guidance and experiment, exact sections where relevant, interpretations and scope limits. Verified on 2 December 2026. |
| Frozen inputs and checks | [Case](case.md) and [protocol](protocol.md). |
| Result | [Completed portfolio, brief and three variations](../../examples/ordelwick-ai-investment-example.md). |
| Local software checks | The repository checker passed across 96 Markdown files on rerun. Installed pinned Node dependencies with `npm ci`. `npm test` passed 74 of 74. Python checker passed 8 of 8. `npm run test:compare` covered 30 original and 16 new cases, with 23 observable original adverse cases withheld on faithfully recorded answers. AD-19 and N16 retain the false-reporting limitation. Regeneration left tracked historical results unchanged. |
| Release scope | Documentation and navigation only. The draft PR runs repository CI. Deployment and post-merge checks are outside this change. |
