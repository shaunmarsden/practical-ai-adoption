# Harbour Fold - the second depot stops

This is a fictional [rollout plan](rollout.md) and [operational handover](plans.md). All figures, decisions and incidents are invented.

Harbour Fold lends exhibition stands. Two depots want shorter packing summaries from approved equipment lists. A missing brace can delay a collection. The signed list remains authoritative. The assistant can draft text but cannot release a stand, change stock or contact a borrower.

## Before launch

A manual summary takes six minutes including checks. A controlled rehearsal on 20 invented lists caught one omitted brace before acceptance. The team keeps a second checker on every item and tests that a revised list clears the earlier approval. A simultaneous double submission creates one register entry. A missing list ID stops drafting.

The operations director approves version 4 for North mornings from 1 May and a limited South morning trial from 8 May, subject to 40 checked North acceptances within the fee limit, no stop trigger and confirmed support. The two depots have separate release controls. Both approvals expire on 31 May. Only equipment codes and quantities may enter the tool. Evening staff, free text and later versions are outside scope. The director alone may restart after a pause. Either shift lead can stop use.

The delivery lead reserves two people per depot for a two-hour morning window. At most 20 lists arrive per depot. With one person writing and another checking, each can spend up to six minutes per list. In a timed fallback drill each spends three minutes per list, leaving an hour each for exceptions. Both depots together need 40 minutes of technician time for a simultaneous switch, within the 60 minutes reserved before collections. The sponsor moves printer maintenance to the afternoon. If no technician is available, start manually.

The quality lead checks every draft against its list. Stop at the second material omission in any 20 consecutive drafts at one depot, or immediately for an unchecked release, uncertain write or loss of permission. Record issues in the duty queue as they arise. Finance holds further commitments above GBP 1 per accepted assisted summary in a completed 40-item window. These are local choices. The supervisor compares the tool invoice with accepted register IDs, including retry charges in spend.

## Release log

| Date and decision | Evidence and action |
| --- | --- |
| 1-4 May, North | First 40 drafts, ten per morning. One omission corrected, 40 accepted and no unchecked release. GBP 24 in charges. The quality lead confirms the checks and the director releases South's limited trial. |
| 8 May, South | The register times out on a human-approved submission. The shift lead stops South after eight arrivals and opens incident S1. The technician disables South intake and freezes queued jobs pending reconciliation. |
| 9 May, South | An invented replay confirms that two requests for the same ID still create one entry. The technician corrects the register lookup setting under change C1. The systems owner confirms that no new data access is needed and records the old setting for recovery. Ordinary, interrupted and concurrent tests pass. A proposed version 5 also passes offline tests on invented lists but has no data-owner decision. The sponsor asks to resume. The director refuses. |
| 10 May, South | Version 4 remains available. Its existing permission, reviewer and deputy cover, queue isolation and manual drill are reconfirmed. The director records a version 4 restart only, briefs both leads and limits the first morning to ten. Version 5 stays blocked. |
| 10-11 May, South | Two of 20 drafts omit a brace, on items 12 and 20. Both are caught and corrected manually. The lead pauses on item 20 and opens S2. No stand left on an unchecked summary. |
| 12 May, North | Across 9-12 May the next 40 assisted summaries have no omissions. Charges rise to GBP 52 including retries. Finance freezes expansion. North finishes its last checked item and returns to manual work pending review. |

## S1 recovery and handover

Five entries have receipts, one has an unknown outcome and two are waiting. The technician freezes the worker and verifies a test item cannot enter or leave the queue. North uses a separate worker and register partition. The technician checks North's receipts and finds no missing outcomes. If separation cannot be verified, stop both.

The South lead withholds the uncertain item from manual processing. The register owner finds it already committed under the same ID. The lead attaches the receipt, cancels the two unsent jobs and completes those two manually. Eight distinct arrivals now match six confirmed writes and two manual completions. The lead checks the downstream pick list for duplicate IDs and tells dispatch it can proceed. The incident owner closes S1 after reconciliation and records the receipt defect for retest. Closure gives no restart permission.

At the 10 May shift transfer, the South supervisor accepts version 4 only. The day lead and deputy independently retrieve S1, demonstrate the stop switch and compare all eight IDs. No items remain open. The depot technician covers the morning duty queue with the central technician as deputy. If neither responds before opening, stay manual. If cover disappears during work, pause immediately. The supervisor owns the noon review and tells evening staff to retain the signed list. Temporary project access is removed and the deputy repeats the queue check successfully.

## 12 May review and withdrawal

South's two omissions in 20 would look less frequent if reported as two in 60 alongside North's latest 40. The periods differ and the local stop rule still applies. The quality lead keeps South paused and checks all 20 against the signed lists. The lists with errors used nested bundles. This is a lead for investigation, not a confirmed cause. A supplier suggestion to try version 5 cannot resolve the missing authority.

North's charge rises from GBP 0.60 to GBP 1.30 per accepted summary. The later invoice includes GBP 12 for retries. Excluding those charges would hide the breach. This comparison covers usage fees only. It cannot establish a financial return. Finance asks for a capped quote and uses the [financial model](../guides/model-ai-workflow-finances.md) before considering any new commitment.

On 15 May the supplier declines a cap. The director retires version 4 at both depots. North no longer fits the spending limit and South lacks a reliable correction. Version 5 remains unauthorised. Both teams retain the manual template and stock register.

| [Post-launch action](../worksheets/ai-post-launch-review.md) | Owner, evidence and status |
| --- | --- |
| 15 May | Shift leads reconcile open items, brief all shifts and confirm manual operation. The technician revokes both drafting roles, cancels retries and verifies blocked drafting and working manual entry. |
| 16 May | Quality lead confirms the 20 South records match the signed lists. The incident owner records the effects review and closes S2 without reopening drafting. |
| 22 May | Records owner awaits supplier deletion evidence. Escalate if missing on this date. |
| Month end | Finance checks the final invoice for further charges. The director keeps retirement open pending both confirmations. |

The failed release and stopped expansion are fictional exercises. No live software, staffing level or supplier behaviour has been tested.
