# Local financial model

Requires Python 3 and uses the standard library. From the repository root:

```sh
python3 tools/financial-measurement/model.py tools/financial-measurement/worked-cases.json
python3 -m unittest discover -s tools/financial-measurement -v
```

Copy `template.json` to your own location and replace the placeholder values. Run the first command with your input path. Use one object per scenario. Month entries are ordered, one per calendar month, beginning with the first operating month. Include months with no adoption if costs occur. Upfront entries occur before month one. Rates are decimals from zero to one. Money is entered in a single currency without symbols. Displayed JSON decimals can round, while internal arithmetic uses fractions.

| Input | Definition |
| --- | --- |
| `manual`, `assisted` | Average production, review and rework minutes per attempt, including failed work. Positive `acceptance` is accepted output divided by attempts. One comparable accepted unit per successful attempt. |
| `accepted_output`, `assisted_share` | Total accepted units for the month and fraction produced by the assisted route. Fractional forecast volumes are allowed as averages. |
| `extra_operating_hours`, `usable_share` | Additional monthly labour hours outside per-attempt effort, and proportion of positive released time that can genuinely be scheduled. |
| `redeployed_hours`, `avoidable_spend_hours` | Separate allocations of usable time. The latter represents time tied to documented removable spend. |
| `avoidable_cost_per_hour`, `incremental_contribution` | Cost per removable hour and total incremental monthly contribution from redeployment after its variable costs. Choose non-overlapping sources. Unpaid service improvements may have zero contribution. |
| `verified_benefit`, `verification_reference` | Enter finance-checked benefit for that month and its record reference. Zero indicates no verified amount entered. The model checks reference presence and cannot verify it or establish attribution. |
| `setup_cash`, `recurring_cash` | Incremental cash expenditure before launch and by month. Include tool, integration, training, support and exit costs where applicable. |
| `setup_internal_cost`, `recurring_internal_cost` | Valued additional internal resources outside the cash entries. Include material displaced work at an agreed basis and avoid duplicate valuation. |

Output separates signed workload change, usable and allocated hours, forecast cash and verified benefit. The workflow comparison holds accepted output constant, using each route's observed or assumed mean per accepted item. It assumes one scheduleable pool per case and fixed per-attempt performance over the scenario. Split materially different cohorts before estimating capacity. Shared costs, dependent workloads and transfers between roles need reconciliation before any figures are combined. No discounting or cash timing within months is modelled.

To test sensitivity, copy a case and change its assumptions. For example, lower adoption or acceptance, increase checking or costs, and recheck whether the redeployment or spend assumptions still fit. Zero out any unearned benefit. The [guide](../../guides/model-ai-workflow-finances.md) gives the measurement and evidence workflow.
