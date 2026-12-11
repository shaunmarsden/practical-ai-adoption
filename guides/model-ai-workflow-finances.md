# Model the financial effect of an AI workflow

Start with one workflow, one comparable unit of accepted work and one budget owner. Use the [capacity and realised value guide](measure-ai-capacity-and-realised-value.md) to decide which evidence you have. Use the [investment guide](plan-organisational-ai-investment.md) if you are still deciding which option to pursue. This model answers a narrower question: what changes financially if the chosen workflow operates within a stated boundary?

## Build the comparison

1. **Agree what counts as accepted.** Define a completed unit, quality conditions, exclusions and comparable case types. Record the volume, date range, sample size and any changes in staffing or demand. Count all work on failed attempts, including manual fallback where needed. Compare with the credible alternative over the same months. The supplied model assumes the alternative is manual delivery of the same accepted volume.
2. **Measure full effort on both routes.** Divide total handling, review and rework minutes by attempts to get a mean per attempt. Divide that mean by accepted items per attempt to get minutes per accepted item. Include checking and retries once. If you assign a fallback attempt to the assisted route, leave it out of the manual route count. Track quality failures, waiting and missed demand separately. Do not monetise a difference in speed when the accepted work is materially different.
3. **Model actual adoption.** For each month, estimate the share of accepted work completed on the assisted route, after eligibility and actual take-up. For example, if half the workload is eligible and 60% of those accepted cases use the assisted route, enter 0.30. Licence allocations and user logins do not provide that denominator. Allow for ramp-up and changing volume.
4. **Identify hours that can be used.** Compare all-manual effort with mixed delivery and deduct ongoing work outside the sampled attempts, such as support or monitoring. Report any workload increase. From positive hours, keep only the share you can schedule in the right role, place and time. Keep separate cohorts where reviewer and producer time are not interchangeable.
5. **Allocate those hours once.** Give redeployed hours a destination, demand and accountable owner. Allocate other hours to a specific removable cost, such as contracted cover that can actually be reduced. Check cancellation terms, minimum blocks and whether sufficient hours occur in the right periods. Hours assigned to one use cannot support another.
6. **Check the financial mechanism.** Use the avoidable hourly amount for removable cover, or incremental contribution after variable costs for evidenced additional sales. Exclude retained salary and full sales revenue. Reconcile recurring costs and any claimed benefit to source records with the budget owner. Document why the change is attributable to the workflow and what would have happened anyway.

## Copy, enter and check

Copy the [blank input](../tools/financial-measurement/template.json), complete it with locally permitted figures and read the [model instructions](../tools/financial-measurement/README.md). The model runs locally using Python. You can also reproduce it by hand with the [Alderfen worked example and other ledgers](../case-studies/fictional-ai-workflow-finances.md). Keep one currency and price basis throughout.

Keep this evidence log beside each scenario. Use references to controlled records and keep sensitive material outside the model.

| Input or claim | Period, scope and unit | Value and status | Source and limitation | Owner and next check |
| --- | --- | --- | --- | --- |
| Baseline and assisted effort, acceptance and adoption | | | | |
| Usable blocks and destination of redeployed hours | | | | |
| Spend removed or avoided, or additional contribution | | | | |
| Setup and recurring cash and internal costs | | | | |
| Other changes and comparison without AI | | | | |

Use forecast, observed or finance-verified status. A forecast stays a forecast even if the model balances. For realised benefit, retain the dated ledger or authorised budget reference, comparable output and the finance owner's attribution check. Record actual expenditure as well if reporting realised net change. The model displays verified benefit less the cash cost entered. That is a realised net figure only when those costs are actual too.

## Read the outputs and stress-test them

- **Cash view.** Compare forecast benefits with incremental cash costs. Payback is the first month-end when cumulative forecast cash reaches zero or rises above it. Read the remaining months as well, since later costs can reverse it.
- **Resource view.** Record material incremental internal costs such as implementation staff diverted from other work. Keep the resource view separate and explain its valuation. Do not price the same activity twice or subtract retained salaries as if they were new cash outflows.
- **Switching value.** The benefit multiplier shows the fraction of forecast benefits required to cover total cash costs over the horizon, with costs fixed. In the Alderfen case the threshold is five-sixths, or about 83%. This is a benefit threshold, not an adoption threshold. Vary adoption, acceptance, rework, usable blocks, cost and the cash mechanism separately and together. Re-enter the allocations when capacity changes. If hours cannot be allocated, model the actual limit or no financial benefit.
- **Scope.** Use a short horizon and show any cost outside it. For longer or material investment decisions, obtain an appraisal that handles timing, discounting, tax and uncertainty consistently. This model does not assign a probability, infer causality or treat month-end payback as an investment recommendation.

The [evidence register](../evidence/financial-measurement-2026-12-11/README.md) explains the source basis and links the calculation checks. Every worked case is fictional.
