# Evaluation evidence register

## Provenance and overlap

The dataset, key and [acceptance criteria](acceptance.md) were frozen at a251c67. Synthetic outputs were committed separately at eb4e11e before the scorer. The same assistant constructed the examples and tests. Results cannot establish generalisation or independent judgement.

- The [internal update review](../evaluations/netherford-internal-update-review.md) illustrates why repeated attempts matter. The [evidence matrix](../EVIDENCE-STATUS.md) retains the observed overlap. The new harness does not rescore that material.
- The [Pilot Readiness comparison](../tools/pilot-readiness/v2/comparison.md) preserves frozen cases and limits such as false self-report. The new task instead scores retrieval, exact support, refusal and operating limits.
- [Sales Proof Bench](https://github.com/shaunmarsden/sales-proof-bench/blob/main/methods/fair-comparison.md) recommends comparable inputs and scoring. The [public portfolio](https://github.com/shaunmarsden/portfolio) includes historical model evaluation. These fixtures contain no historical model runs or copied sales tasks.

## Public primary material

| Source and publication | Evidence and application |
| --- | --- |
| [Liang and colleagues, Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110), first submitted 16 November 2022 | Research on standardised scenarios and multiple metrics. The local checks keep cost and reliability visible separately. No benchmark score is transferred. |
| [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence), published 26 July 2024 | Voluntary risk guidance. The local evidence, misuse and review challenges are author choices, not NIST certification. |
| [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10), 26 January 2023, [Manage 4.1](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) | Operational monitoring includes feedback, incident response and recovery. The local limits apply only to the fictional service. |

## Test record

The first candidate replay returned exit 1 as designed. Its seven failed observations and cost and latency breaches remain in the [release record](release.md). The baseline replay returned exit 0 with human review required. The first ten software tests passed. Adding the monitoring check brought the suite to eleven passing tests. No live model, browser, supplier service, customer record or human assessment was used.

To reproduce, run the [four commands](README.md#reproduce-the-two-decisions). Compare the two generated reports with the committed candidate JSON and monitoring lines. The simulated output records provide no evidence that a particular model resisted an injected instruction. A blocked proposal and an actual tool effect require different evidence.
