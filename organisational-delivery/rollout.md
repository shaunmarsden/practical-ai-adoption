# Plan a staged rollout

Copy this page alongside the [delivery plan and shift handover](plans.md). Start with the smallest group whose work you can identify and stop separately. If you cannot isolate it, plan for the whole affected service to stop or postpone the release.

## Define each step

Write the decision and evidence needed before allocating dates. Replace the examples below. A completed [pilot](../guides/run-a-controlled-team-ai-pilot.md) can inform a release request. It grants no live permissions.

| Step and owner | Group, version and time limit | Entry evidence and work kept outside | Decision time, reviewer and result |
| --- | --- | --- | --- |
| Rehearsal | Invented inputs only | Approved test environment, expected results held by checker, manual comparison | |
| First live group | One queue and staffed shift | [Authority](../worksheets/ai-governance-decision-record.md), working controls, tested recovery and named support | |
| Next group | State the one change and maximum exposure | Recheck permissions, local exceptions, accessible instructions, shared capacity and evidence from earlier group | |
| Routine operation | Name groups accepted and exclusions | Receiving owner, funded support, deputy demonstration, review date and withdrawal route | |

Record the last safe time to defer, who tells each shift, staff hours by role, budget owner and displaced work. For simultaneous demand compare minutes needed with minutes available in that same window. Include existing groups, exceptions and manual recovery. Show which competing duties will wait and who agreed.

## Test each connection

Trace a permitted item from its source to the final record. Where no automated connection exists, include manual copying. Keep the first failed attempt alongside the retest.

| Connection and permitted action | Source ID, revision and allowed fields | Expected result and evidence | Observed result, owner and retest |
| --- | --- | --- | --- |
| Read | | Missing permission or stale revision prevents use. | |
| Draft and review | | A plausible error is rejected. An edit invalidates earlier approval. | |
| Commit or send, if allowed | | Two simultaneous requests produce one confirmed effect. A lost receipt goes to reconciliation. | |
| Stop and restore | | New and queued actions stop. The manual route works under peak demand. | |

Test the actual configuration, including who can see logs. If an effect cannot be verified, keep the item out of both queues until the authorised owner resolves it. Follow the [workflow tests](../workflow-transformation/worksheets.md) for detailed integration design.

## Set monitoring rules before release

Copy one row per group and observation period. State the data source, minimum coverage, limit, owner, check time and response **before** seeing results. Set limits from the service's tolerance for harm, workload and budget. Keep immediate stop conditions separate from trends.

| Measure | Baseline and limit | Observed numerator, denominator and missing records | Action, owner and deadline |
| --- | --- | --- | --- |
| Material errors caught at review and errors escaping review, separately | | | |
| Checked assisted, justified manual, unchecked and unresolved items | | | |
| Accepted output, reviewer time, support backlog and fallback capacity | | | |
| Spend per accepted item including failed attempts, plus total spend | | | |
| Staff concerns, user challenges, corrections and unresolved effects | | | |

Compare similar case types and shifts. Inspect each group before pooling results. For cost, keep the same period and units and use the [financial guide](../guides/model-ai-workflow-finances.md) for full costs. If records are incomplete, hold expansion. Pause live use if you cannot establish a required safeguard. Give staff a route to report an error between reviews.

## Respond to failure

1. The duty lead pauses affected work immediately. Tell operators, support and downstream teams. Open the [incident and change log](../worksheets/ai-governance-incident-and-change-log.md) and follow the organisation's escalation process. Preserve permitted evidence of the last known good state and first failure.
2. The technical owner disables intake and queued actions. Verify both with a safe probe. If shared controls cannot isolate the failure, widen the pause. Use a previous version only if still approved, compatible and tested. Otherwise use the staffed manual route.
3. The service owner checks every affected ID against the authoritative destination. Separate confirmed effects, confirmed absences and unknowns. Correct downstream harm through authorised channels. Disabling a feature cannot recall a message. Record who will update affected people and when.
4. Record the changed version, data, permissions, supplier terms or staffing. Repeat affected tests and verify ordinary work still succeeds. Apply the [restart requirements](../guides/own-and-sustain-ai-adoption.md). Record authority, time and scope separately from incident closure. Brief staff before reopening at limited volume.

## Decide what happens next

- **Extend** only to the named group with current authority, representative results and tested capacity. Start a fresh observation window. Missing evidence leaves the next group manual.
- **Hold or narrow** when cost, demand or quality no longer supports expansion. Keep unaffected groups running only where their controls and permissions remain demonstrably separate.
- **Retire** when continued use no longer earns its cost or cannot be supported. Use the [post-launch record](../worksheets/ai-post-launch-review.md) to track open items, access removal, records, supplier obligations and invoice checks to closure.

Record the decision-maker, date, evidence references, dissent, next check and trigger for an earlier review. See [Harbour Fold](harbour-fold.md) for a worked sequence.
