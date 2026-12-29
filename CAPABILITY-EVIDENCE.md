# Professional capability and evidence index

Use the [18 capability rows](PROGRAMME.md) to locate a sample, its check and its evidence gap. Compare the [public presentation](docs/portfolio/index.html) with [local model results](local-model-experiments/README.md), [investment stresses](adoption-economics/README.md) and [release controls](release-assurance/README.md). The [practice tracker](professional-learning/tracker.csv) starts empty.

Inspect [technical controls and public sibling work](portability/README.md) for design, implementation, procurement and evaluation evidence. The catalogue records where a simulation ends and what needs separate verification.

Use this portfolio to inspect work products and ask how decisions were made. It documents AI-assisted work. A file cannot establish who could perform the work unaided, a client's experience, a qualification or a commercial result.

For a short review, open one work sample and its check side by side. Ask what evidence would reverse the recommendation. The final column identifies what still needs proof.

| Capability | Inspect the work | Check or challenge | Limit |
| --- | --- | --- | --- |
| Reconcile discovery evidence | [Mossbridge findings](organisational-discovery/mossbridge.md) | Compare E2 and E3 using the [assessment](organisational-discovery/assessment.md). Of 100 requests, 90 submitted on time and 18 returned leaves 72 accepted on time. | Fictional counts. No interview performance observed. |
| Prioritise investments | [Ordelwick decision](examples/ordelwick-ai-investment-example.md) | Compare the [protocol](evidence/organisational-investment-2026-12-02/protocol.md) and [walkthrough](evidence/organisational-investment-2026-12-02/README.md). Find the work displaced and next spending condition. | Author walkthrough. No capital allocation or return verified. |
| Assess a supplier | [Technology choices](examples/technology-selection.md) | Use the [supplier record](worksheets/technology-selection.md) to challenge the cheaper offer against mandatory conditions. | Proposed comparison. No supplier tested. |
| Plan workforce change | [Ternwick interventions](examples/ternwick-adoption-ownership-example.md) | Trace the loss of reviewer cover through the [case](evidence/adoption-ownership-2026-12-03/case.md) and [walkthrough](evidence/adoption-ownership-2026-12-03/README.md). | No measured learning or sustained use. |
| Assign authority and respond to incidents | [Governance decisions](case-studies/fictional-ai-governance-decisions.md) | Contrast [adverse cases](evidence/organisational-governance-2026-12-10/cases.md) with the [walkthrough](evidence/organisational-governance-2026-12-10/walkthrough.md). Locate the restart decision and evidence. | No compliance opinion or incident response in production. |
| Design integration and recovery | [Customer service workflow](workflow-transformation/service.md) | Trace concurrent sends and uncertain outcomes against the [design review](workflow-transformation/evidence.md). | Acceptance criteria on paper. No connected system tested. |
| Model an investment | [Financial model](tools/financial-measurement/model.py) and [cases](case-studies/fictional-ai-workflow-finances.md) | Compare [expectations](evidence/financial-measurement-2026-12-11/expectations.md), [first failure](evidence/financial-measurement-2026-12-11/first-test.txt) and [tests](tools/financial-measurement/test_model.py). Remove cancellable cover. | Arithmetic can be checked. Actual cash removal needs records. |
| Deliver and hand over | [Bracken Quay](organisational-delivery/bracken-quay.md) | Apply the [acceptance record](organisational-delivery/plans.md) before and after the deputy can use the support queue. | Fictional rehearsal. No service transfer observed. |
| Manage a staged rollout | [Rollout plan](organisational-delivery/rollout.md) and [Harbour Fold](organisational-delivery/harbour-fold.md) | Trace the missing receipt, version 4 restart and version 5 refusal in the [challenge record](organisational-delivery/evidence.md). | Desk review only. No real recovery or supplier controls tested. |
| Prepare executive recommendations | [Three fictional engagements](case-studies/engagements/README.md) | Compare [Kestrel](case-studies/engagements/kestrel.md) with the [adverse scenarios](case-studies/engagements/review.md). Run the [checks](case-studies/engagements/check.py) below. | Six forecasts exercise assumptions. No client outcomes or independent judgement. |
| Review continued value | [Rillford](case-studies/rillford.md) | Run the [input](case-studies/rillford.json) as below. Compare eight hours released with four usable and check the open closure actions. | Illustrative assumptions. No invoice verified. |
| Evaluate guidance | [Internal update review](evaluations/netherford-internal-update-review.md) | Compare the overlapping repeat ranges in [Evidence Status](EVIDENCE-STATUS.md) with the single-run gap. Contrast the [editing test](evaluations/edit-without-rewriting-test.md) and [scoring script](scripts/edit_drift.py). | Different rubrics and narrow tasks. No independent scores. |
| Build and challenge decision logic | [V2 model](docs/pilot-readiness/model-v2.mjs) | [Browser model tests](tools/pilot-readiness/v2/tests/model.test.mjs), [PDF checks](tools/pilot-readiness/v2/tests/check_pdfs.py) and [comparison](tools/pilot-readiness/v2/comparison.md). Inspect AD-19. | Self-report cannot authenticate evidence. |
| Test user-facing software | [Workbench draft handling](docs/workbench/draft.mjs) | [Draft tests](tools/workbench/tests/draft.test.mjs), [browser journey](tools/workbench/tests/draft-browser.mjs) and [release verifier](tools/workbench/tests/live.mjs). Compare the [owner-use record](evidence/workbench-owner-use-2026-11-08.md). | Assistant-operated checks cannot establish independent usability or accessibility. |

## Reproduce selected checks

From a clone, follow the [setup](PROJECT-CONTINUITY.md#reproducible-development). Run these from the repository root.

```sh
python3 tools/financial-measurement/model.py case-studies/rillford.json
python3 case-studies/engagements/check.py
python3 -m unittest discover -s tools/financial-measurement
(cd tools/pilot-readiness && python3 -m unittest discover -s tests)
npm test
npm run test:compare
```

For the browser and PDF environment use the [workflow](.github/workflows/checks.yml). The commands above do not run the full browser suite. See the [audit record](research/programme-audit.md) for results and the [knowledge map](KNOWLEDGE-MAP.md) for adjacent work.
