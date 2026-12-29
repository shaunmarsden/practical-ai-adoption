# Flint Parade - allocate a trade enquiry once

Fictional design D2. A display manufacturer routes web enquiries to sales territories. The commercial director wants an agent to read the notes. The actual allocation depends only on an existing account owner, territory code and current duty rota. No AI is necessary.

## Components and trust boundaries

```text
Form service | event verifier -> durable inbox -> worker
                                      worker | account and rota registers
                                      worker -> assignment ledger + outbox
                                      outbox | sales queue -> receipt register
                               exceptions -> sales operations lead
```

The external event carries source, event ID, enquiry ID, territory and revision. Verify delivery origin and schema before durable intake. Keep free text outside routing. The worker reads the authoritative current record with a narrow service role. Existing active account owner wins. Otherwise use the sole active territory owner. Missing or competing owners go to manual review. No customer email is sent.

Reserve one assignment per enquiry in a transaction with the outgoing work record. A duplicate event ID is a delivery duplicate. Two event IDs can still target one assignment. Lock the current record or compare revisions atomically before commit. A later ownership change requires a reviewed reassignment, never another initial allocation. The sales queue accepts the stable assignment reference and returns a receipt. Its separate identity can create a task but cannot alter the account. Retain references under the sales record schedule and remove transient payloads after reconciliation.

## Decision D2 - proposed

Use a versioned rule table and durable queue. A nightly report is cheaper if next-day allocation is acceptable. The proposed service needs same-shift handling. A language model would add uncertain routing to a defined policy. Revisit classification only for genuinely unstructured enquiries with a separate measured backlog.

**Walkthrough.** Events E8 and E9 both describe enquiry Q41 revision 6. The first worker reserves Q41. The second reads the reservation and does nothing. The destination accepts the task but the receipt times out. Mark the outcome unknown. Before any retry, the queue owner finds Q41 at the destination and attaches its receipt. One enquiry, one task.

## Proposed acceptance tests

| Challenge | Required observation |
| --- | --- |
| Ten concurrent deliveries for Q41, including different event IDs | One assignment, one outgoing operation and one confirmed destination task. Count actual destination effects. |
| Revision 5 arrives after revision 6 | No overwrite. A gap requires a fresh source read. |
| Destination times out after writing | No automatic second dispatch. Query by reference and reconcile. If lookup fails, retain the hold. |
| Two active owners or invalid source | Ambiguity goes to the operations queue. Invalid origin is rejected before business intake. |
| Worker stops between local commit and dispatch | On recovery, the outbox still contains the pending item. Do not reconstruct from arrival order. |

The sales operations lead stops allocation on duplicate ownership and reconciles the entire open queue. Manual work uses the same reservation register. If it is unavailable, log requests without dispatching. The director may restart after the systems owner demonstrates recovery and the lead verifies one task per enquiry.
