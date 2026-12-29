# Is the next unit of capacity worth buying?

Start with the [research comparisons](research.md). Then use the [existing finance guide](../guides/model-ai-workflow-finances.md) for the ledger. This exercise tests the assumptions between a faster task and an additional sale. All names, schedules, prices and demand are fictional.

## North Wick instrument hire

A desk handles 600 accepted routine renewals each month. A proposal would move trained coordinators into paid specialist fitting appointments as drafting time falls. They remain employed on fixed hours. The alternative is to continue manual renewals and decline overflow appointments. Check whether simpler form validation could release the same slots before funding drafting.

Manual production, review and correction take 11, 3 and 2 minutes. Assisted work takes 4, 4 and 2. Both routes assume all attempts are accepted after included corrections. Unresolved errors invalidate the comparison. The desk spends six additional hours each month maintaining records and helping staff. Only half of the remaining release falls into staffed one-hour slots. With 30%, 60% and 80% of accepted work assisted, gross hours released are 18, 36 and 48. Subtract six and halve to get 6, 15 and 21 usable hours. Validate both the shift match and the coordinator's fitting qualification.

Each extra completed appointment needs one slot and separate specialist sign-off. Take the least of staffed slots, additional demand and sign-off capacity. Allow GBP 30 contribution after variable costs per appointment. Assume same-month collection, no displaced existing orders and no extra paid hours. Count neither a salary saving nor a second backlog benefit for a sold hour. Standard sign-off capacity is 20 per month. Setup cash is GBP 300 for integration and monthly charges are GBP 100. Training and process redesign consume GBP 240 internal resource at setup. A separate assurance lead costs GBP 60 internally each month, distinct from the desk hours.

| Case | Changed assumption | Extra completed orders by month | Three-month net cash GBP | After internal costs GBP |
|---|---|---|---:|---:|
| Growth | New orders 4, 12, 20 | 4, 12, 20 | 480 | 60 |
| Slow take-up | Assisted shares 20%, 20%, 30% | 3, 3, 6 | -240 | -660 |
| Review constraint | Only six sign-offs each month | 4, 6, 6 | -120 | -540 |
| Price change | Monthly charges 100, 400, 400 | 4, 12, 20 | -120 | -540 |
| Service only | No incremental orders, all 42 hours assigned to overdue cases | 0, 0, 0 | -600 | -1020 |

Only growth reaches forecast cash break-even, in month three, conditional on incremental paid demand, available sign-off and the stated rates. Without sales or cancelled spend there is no payback. Verified benefits are zero throughout. The final column includes internal resource costs and excludes any unpriced service benefit.

## Reproduce and challenge

From the root with Python 3.10 or later run each command.

```sh
python3 adoption-economics/scenarios.py
python3 -m unittest discover -s adoption-economics
python3 -m unittest discover -s tools/financial-measurement
```

[Inputs](scenarios.py) call the [existing model](../tools/financial-measurement/model.py). Output gives cumulative cash by month, result after internal costs and first break-even month. [Hand ledger tests](test_scenarios.py) compare each month and challenge double allocation. To check growth by hand, 36 sales yield 1,080 less 600 cash and 420 internal. Twenty orders cover cash and 34 cover both costs. A fall of three orders from plan wipes out the resource surplus. The cases are conditional stresses without probabilities. Slow adoption and repricing can coincide.

## Executive discussion and decision exercises

Ask Operations to show the rota, Sales to produce declined orders, Finance to reconcile invoices and the service owner to define a quality floor. Record who bears extra checks and which task is displaced. Compare the answers below only after making a decision.

1. **Demand doubles.** With available orders of 8, 24 and 40, how much work can the desk accept? What would another reviewer buy?
2. **The supplier reprices.** What is the largest equal monthly charge in months two and three consistent with covering all resource costs under growth? Would a longer contract solve the problem?
3. **No extra sales.** Complaints suggest delays harm customers. Should the desk stop? What evidence could justify keeping the service without a cash claim?
4. **The sponsor proposes removing a role.** What changes if the coordinators are also the only trained reviewers?

### Decision notes

1. Capacity caps orders at 6, 15 and 20. Another reviewer unlocks at most one appointment worth GBP 30 in month three. Check whether rescheduling costs less.
2. From 1,080 subtract 420 internal, 300 setup and 100 first month. The remaining 260 allows GBP 130 per month. A longer commitment can increase downside if use stalls. Seek a reversible cap and test actual metering.
3. Treat service as a separate spending decision. Compare waiting time, repeat contacts and consequential errors by severity against a similar manual queue. Agree a service threshold and budget in advance. For example, 30 additional on-time completions at GBP 1,020 total resource cost imply GBP 34 per additional completion. Compare with temporary cover. Do not price avoided complaints without evidence of incidence, causation and avoidable costs.
4. Withdraw the simultaneous staffing and growth proposals. Rebuild the rota with protected review time, absence cover and supervised learning. Count only cancellable payments after displacement and transition costs. Use the [ownership worksheet](../worksheets/ai-adoption-ownership.md) to agree fallback and stop authority.

**Record the decision.** Option and displaced work ___ / minimum safe quality ___ / demand proof ___ / binding constraint ___ / maximum loss ___ / named owner and review date ___ / actual cash evidence ___ / stop or expand condition ___.

**Execution record, 29 December 2026.** On base d24f747 the first run matched all five ledgers. Two scenario tests and six existing finance tests passed. No observed calculation failures. This checks arithmetic with assumed inputs. No measured adoption, causal benefit, external audit or actual trading result is available.
