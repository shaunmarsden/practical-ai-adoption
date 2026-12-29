# What a green run means

Run from a clean Git checkout. Use Python 3.12 and Node 22 as in the [workflow](../.github/workflows/checks.yml). The workflow installs Playwright browsers and Chrome and serves docs on localhost port 8765. Use the lock file with npm ci. Keep the server running through browser and PDF generation. See the [scripts](../package.json) for exact entry points.

| Command or npm run script | Input and expected evidence | Limit |
|---|---|---|
| python3 .github/scripts/repo_checks.py | Tracked Markdown, local paths, punctuation and evaluation totals agree | No external availability or judgement |
| python3 -m unittest discover -s tools/financial-measurement | Six ledger tests pass | No verified savings |
| python3 -m unittest discover -s tests inside tools/pilot-readiness | Eight checker tests pass | Structured answers only |
| python3 release-assurance/check.py | Executes the controls below and stops on unexpected exits or mismatches | Synthetic, offline |
| npm test | Node fixtures for parity, Workbench records, drafts and comparison, 74 pass at baseline | No rendered page |
| node tools/homepage.mjs and node tools/portfolio.mjs | Local journeys, layout and accessibility assertions pass | Sample viewports, no reader study |
| test:browser and test:workbench:diagnostics | V2 downloads and Workbench leave behaviour complete | Automated browser events |
| test:workbench:live | With workflow BASE_URL and EXPECTED_COMMIT, local release artefacts agree with checkout | Despite name this job cannot verify Pages |
| test:sprint and test:sprint:browser | Fixed challenge inputs and browser exports match expectations | Public regression cases |
| test:pdf and python3 tools/pilot-readiness/v2/tests/check_pdfs.py test-results/sprint-2026-11 | Generated PDFs pass text and bounds checks with pdfplumber 0.11.9 | No visual or assistive reading guarantee |
| test:compare | 30 original and 16 additional fixtures, see below | No independent validation |

Additional manual invocations available to maintainers outside this job use npm run with test:v1:browser (legacy UI), test:workbench (main journey), or test:workbench: followed by drafts, reflow, changes, compatibility or outcomes. Expect the corresponding browser assertions to pass against a local preview. A green job does not imply those separate commands ran.

## Technical controls

[check.py](check.py) runs python3 -m unittest discover -s with architecture (15 policy examples), demonstrations (12 SQLite workflow checks) and evaluation-engineering (11 replay checks). It runs case-studies/engagements/check.py for six forecasts, four arithmetic checks and 29 local links and enterprise-platforms/check.py for 29 reference IDs, links and costs. No platform tenant, live integration or commercial result is tested.

Under evaluation-engineering, evaluate.py --candidate baseline.json must return 0 and HUMAN REVIEW (12/12). The default candidate must return 1, HOLD, 5/12, latency and cost breaches and the complete stored report. An empty array must return 2 with the invalid input diagnostic. monitor.py must reproduce both stored lines. The degraded candidate stays blocked even when CI passes. All observations are simulated. The separate local model replay below uses saved outputs only.

## Reproduction and failures, 29 December 2026

Base d24f747 plus staged workflow and runner. First export with git checkout-index ran the technical controls but the repository scan exited at git ls-files (128, no Git metadata). Repeated in a fresh temporary export with git init and git add ., isolated CPython 3.12.14 and npm ci. All counts above for Python and Node unit suites matched, repository scan passed on 171 Markdown files and test:compare returned 23 observable adverse cases resolved with faithful answers, zero remaining observable, AD-19 and N16 still limited by reporting. Browser and PDF jobs require their own CI logs.

In the disposable copy replacing candidate.json with baseline.json stopped the runner at two replay unit failures before the anticipated CLI mismatch. Restoring candidate.json and replacing sample-report.json with {} stopped it at one unit failure (exit 1). Neither mutation touched tracked fixtures. To repeat use a throwaway clone and run the runner after each substitution.

## Historical disposition

Review [73](https://github.com/shaunmarsden/practical-ai-adoption/pull/73) at 8ffab54 and [74](https://github.com/shaunmarsden/practical-ai-adoption/pull/74) at b2440a8 alongside the [finding crosswalk](../evidence/organisational-governance-2026-12-10/historical-review.md). No diff in docs/pilot-readiness or tools/pilot-readiness/v2 from 498cd08 to d24f747. Preserve 73 as a critique of the earlier method. Carry forward evidence sufficiency, consequence thresholds and user comprehension. Keep 74 as the frozen reproduction record. V2 addresses observable adverse findings, migration and offline routing. False declarations and hidden evidence still require authorised inspection. Track cosmetic resource issues separately. Recommend retaining both as historical evidence without merging old results into current tests. Neither PR was changed.

## Release decision

1. Record exact head, base and workflow run. Review fixture and expected result changes separately. Require all jobs including retained browser evidence.
2. Investigate unexpected passes as well as failures. Compare the first divergent observation, expected exit and actual output. Preserve the failing revision before correcting it.
3. Confirm owners have reviewed outstanding risks, rollback route and any independent evidence required. HOLD or missing evidence blocks the affected release.
4. After an authorised merge check the merge SHA again. Verify deployment identity and public routes separately before claiming availability.


## Programme integration

The same runner now discovers two adoption-economics tests (five hand ledgers and a double allocation challenge) and two local-model-experiments tests (parser and original recording). Expect eight exact rule answers, seven wrong model values and one wrong shape. No model weights, inference runtime or credentials are needed. Re-scoring cannot demonstrate fresh inference. The [catalogue check](../portability/check.py) also verifies 17 first-result expectations and public URL structure. See the [integration record](../PROGRAMME.md) for retrieval limitations. The workflow still runs these through python3 release-assurance/check.py.
