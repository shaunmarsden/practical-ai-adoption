# Rollout evidence and review record

## Acceptance criteria agreed before drafting

A shift lead should be able to find what may run, stop a failing release, account for every item without repeating an uncertain action and identify who can restart it. A receiving manager should be able to refuse unsupported work. A sponsor should be able to distinguish a blocked expansion, a cost problem and a decision to retire. Require evidence before closing each action.

## Evidence register

| Reference and status | What it supports | How it is used and where it stops |
| --- | --- | --- |
| [Google, Canarying Releases](https://sre.google/workbook/canarying-releases/), definition and comparison of versions | Practitioner guidance on trying a change on a limited population for a limited time and comparing results before expanding. | Adapted to shifts and queues. Different teams may see different work. Their results cannot by themselves establish cause. |
| [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/), Govern 1.7 and Manage 4.1 | Voluntary guidance covers safe withdrawal, monitoring, feedback, incident response, recovery and change management. | Informs the handover and withdrawal questions. It supplies no local approval or numerical thresholds. |
| [Government Digital Service, How the live phase works](https://www.gov.uk/service-manual/agile-delivery/how-the-live-phase-works), running a live service | Plan ongoing staffing, metrics and effects on offline services. | Applied to a staffed fallback. This does not establish that a particular rota is adequate. |
| [Existing handover](plans.md), [team ownership](../guides/own-and-sustain-ai-adoption.md) and [post-launch review](../worksheets/ai-post-launch-review.md) from the repository | The last two include the work in [PR 135](https://github.com/shaunmarsden/practical-ai-adoption/pull/135). | Reuse their authority and closure records. The new plan connects separate release decisions when several groups share support. |

The sequence, questions and example limits are design choices. All Harbour Fold events and figures are invented. No supplier, operational staff or external assessor took part.

## Rehearsal log

Assistant-operated document review. Follow [Harbour Fold](harbour-fold.md) in date order. At each row stop before the next decision and apply the [rollout plan](rollout.md). The reviewer also wrote the case. These are reasoning checks, not blind trials or software integration tests.

| Challenge to repeat | Result and limitation |
| --- | --- |
| At the first register timeout, assume the write failed and replay it. | Rejected. Five confirmed plus two waiting leaves one uncertain. The destination supplies the sixth receipt. Only two go manual. Without that receipt keep the item isolated. |
| Remove evidence that North uses a separate worker. | Pause both until isolation is demonstrated. The case supplies fictional evidence only. |
| Treat S1 closure and a successful version 5 retest as approval. | Refused. The changed version lacks permission. The director's dated restart applies only to version 4. |
| Combine North's later 40 with South's 20. | Two in 60 obscures two in 20 at South. Its shift lead stops use even though human checking caught both errors. |
| Ignore retries in the second North bill. | GBP 40 / 40 would meet the limit. GBP 52 / 40 exceeds it. Freeze expansion. |
| Cut shared technician cover to 30 minutes. | Forty minutes of simultaneous recovery exceeds cover by ten. Defer the second group or restore capacity. |
| Close retirement as soon as the drafting roles disappear. | Refused. Deletion evidence and final charges remain outstanding. |

First review found that the initial example referred to a first review without stating the conditions for South to join. It also left the change to receipt lookup without a change reference. The revised example specifies the 40-item decision and records C1. The first fictional timeout remains visible. No actual access controls, supplier terms, recovery times or quality improvements were verified.

## Local checks

- From the repository root, run `python3 .github/scripts/repo_checks.py` and `python3 -m unittest discover -s tools/financial-measurement`. Repository checks passed across 137 Markdown files and all six finance tests passed.
- The first pilot test command from the root failed before discovery because there was no root tests directory. Following the workflow, run `python3 -m unittest discover -s tests` from `tools/pilot-readiness`. All eight passed.
- An ad hoc check resolved 36 local Markdown link occurrences across the delivery folder, including heading fragments, and checked ASCII text. Arithmetic checks covered the eight IDs, both fee rates, the retry exclusion, pooled rates and capacity. These checks cannot verify the fictional events.
