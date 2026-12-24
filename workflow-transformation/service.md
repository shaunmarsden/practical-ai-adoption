# Customer service - Larkfold Instrument Repairs

Fictional design. The service manager owns repair updates through to a reply recorded against the correct case. The workshop owns repair facts. The service adviser owns what the customer is told.

## Current state

```text
Customer email -> adviser checks ticket -> asks workshop -> waits
                         ^                                  |
                         +------- unclear bench note --------+
Confirmed facts -> adviser writes and checks reply -> sends -> records
```

In a fictional sample of 12 updates, seven waited for workshop information. A returned case spent four hours waiting and nine minutes being written and checked. Drafting cannot recover those four hours. A faster reply with an invented completion date could cause a wasted journey.

## Proposed state

```text
Ticket -> structured workshop update -> current and complete?
                                           | no -> workshop queue
                                           v yes
                         standard update -> fixed wording ----+
                         complex update -> draft or manual ---+
                                                              v
                                      adviser checks facts and recipient
                                        | reject -> rewrite manually
                                        v accept
                                  adviser sends -> ticket receipt
```

**Decision S.** Start with workshop status fields and standard messages. Trial optional AI wording only on complex explanations after the data route is approved. Compare a manually written explanation against a reviewed draft on matched cases. Keep the manual route if drafting plus checking takes longer or an unsupported commitment escapes review. Recheck the age of the workshop queue independently.

## Requirements and integration

- **S1.** The workshop register supplies ticket reference, revision, status, approved explanation and optional confirmed collection date. A missing status, contradictory note or stale revision goes back to the workshop lead. A missing date means no collection promise. After two working hours without an answer, the adviser escalates and uses an approved holding reply.
- **S2.** The service application sends only approved, screened explanation text, status and any confirmed date to the permitted drafting service. Keep addresses, full correspondence, attachments and ticket identifiers out. Correlate the response locally to ticket and revision. The service can return plain text only. Treat returned text as untrusted. A timeout after 30 seconds selects manual writing and discards any late draft.
- **S3.** The adviser compares claims with workshop evidence and checks the recipient in the ticket system. A change in text, recipient or source revision cancels approval. Only the adviser can send through the existing mailbox. If no authorised adviser is available, queue for the shift deputy. No automatic release.
- **S4.** Store the message receipt against the ticket and update number. If sending may have succeeded but recording failed, the shift lead checks the sent journal against that key. Restore the receipt for a confirmed send. Hold uncertain cases for reconciliation. If a wrong commitment escaped, alert the service manager for correction and incident assessment.

## Acceptance tests

| Test | Event | Required observation |
| --- | --- | --- |
| S1 | No confirmed date and draft says ready Friday | Reject draft, record discrepancy and use a checked factual reply without a date. |
| S2 | Draft arrives after manual fallback | Late reply discarded. Approved manual text stays intact. |
| S3 | Recipient changes after approval, adviser off shift | Approval invalid. Deputy must check the new version before sending. |
| S4 | Journal confirms send but ticket update times out | Restore one receipt. No repeated email. |
| S5 | Screened facts and checked draft agree, recipient unchanged | Adviser can send once. Ticket holds receipt and reviewed revision. |
