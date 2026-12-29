# Three fictional AI consulting engagements

Choose a decision below. Read the evidence first, then compare your recommendation with the executive brief at the end of the pack. Each brief can be copied into a decision meeting. The signature lines are deliberately blank.

Every organisation, account, document extract, cost and result in these packs was invented for this exercise. No client work, interviews or field trials took place.

| Engagement | Decision under pressure | Financial input IDs |
| --- | --- | --- |
| [Bramble Ledger, 18-person surveying practice](bramble.md) | Buy writing assistance or change how jobs reach a signatory? | B1, B2 |
| [Kestrel Yard, four-depot equipment hire business](kestrel.md) | Test parts extraction when workshop, stores and finance disagree about capacity? | K1, K2 |
| [Mere Lantern, national regulated insurer](mere.md) | Launch claim letters when the dashboard misses people who need another format? | M1, M2 |

## How to reuse the work

1. Replace the invented records using the [interview](../../organisational-discovery/interviews.md) and [assessment](../../organisational-discovery/assessment.md) worksheets. Keep a source ID, period, denominator and missing perspective for each claim.
2. Use the [investment guide](../../guides/plan-organisational-ai-investment.md) and [opportunity portfolio](../../worksheets/ai-opportunity-portfolio.md) to compare each action with the best available conventional option. Take only the next commitment to the [executive brief](../../worksheets/ai-executive-decision-brief.md).
3. Transfer responsibilities to the [ownership record](../../worksheets/ai-adoption-ownership.md) and [governance decision](../../worksheets/ai-governance-decision-record.md). Use the [delivery plan](../../organisational-delivery/plans.md) for the receiving team's acceptance. Record any incident or change in the [existing log](../../worksheets/ai-governance-incident-and-change-log.md).
4. Recalculate the [model inputs](scenarios.json) using the [financial guide](../../guides/model-ai-workflow-finances.md). Review the [evidence register and challenges](review.md) before interpreting the figures.

From the repository root:

```sh
python3 tools/financial-measurement/model.py case-studies/engagements/scenarios.json
python3 case-studies/engagements/check.py
```

Each scenario covers one operating month after setup. All amounts are GBP. Minutes per item include corrections through acceptance in a single attempt. All cases assume eventual acceptance, which can understate costs if work is abandoned. Case mixes, wages and prices are assumptions. Extra support time reduces released capacity and is valued once in internal costs. Retained pay is never booked as a saving. Alternatives are mutually exclusive. No verified benefit is entered.
