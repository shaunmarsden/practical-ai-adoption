# Workflow transformation evidence register

This package was prepared against main at `680eb65`. The [index](README.md) links all designs and worksheets. The guidance extends existing workflow discovery, action mapping and pilot materials. It adds dependency analysis, integration decisions and acceptance criteria at team boundaries.

## Public sources and interpretation

| Source | What it supports | Local design choice and limit |
| --- | --- | --- |
| [Government Digital Service, Map and understand a user's whole problem](https://www.gov.uk/service-manual/design/map-a-users-whole-problem) | Mapping the wider journey across organisational boundaries helps identify where services need to work together. | Trace rejected and abandoned work with the receiving team. The worksheets are an adaptation for operational discovery. |
| [IETF RFC 9110, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) | HTTP retry safety depends on whether repeating the request has the same intended effect. | The ledger design requires a business key and status lookup. HTTP semantics alone cannot prove that a supplier will post once. |
| [Microsoft Azure Architecture Center, Compensating Transaction](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction) | Recovery across services can require application-specific corrective actions and human intervention. | Vendor design guidance. Restore a receipt or make an authorised correction according to the observed effect. No vendor implementation is assumed. |
| [NIST AI RMF Playbook](https://www.nist.gov/itl/ai-risk-management-framework/nist-ai-rmf-playbook) | Suggested actions for governing, mapping, measuring and managing AI risk. | Assign human responsibility and challenge unsupported claims. The playbook provides no performance estimate for the fictional drafting route. |

## Design challenges

Author-operated desk review. Follow each event through the proposed diagram and requirements before comparing with the acceptance table. These are inspections of proposed controls. The systems, data and timings are fictional. No integration, AI output quality or human performance has been validated.

| Challenge | Finding from tracing the design | Evidence still needed before use |
| --- | --- | --- |
| C2 and C3, stale approval or expired stock | A positive answer from an earlier revision cannot complete the join. Even a matching pair can expire before release. C3 requires a fresh check. | Observe a blocked issue and a successful refresh in a test tenant. |
| S2 and S3, late text or changed recipient | Manual writing takes precedence over a late draft. A recipient change cancels approval even when the wording stays the same. | Verify the old approval cannot send and the deputy can see the current source. |
| B3 and B4, competing invoices or lost receipt | Checking invoice numbers alone misses two invoices claiming the same delivery. B3 requires the ledger to claim the receipt as part of posting. An uncertain result stays on hold. | Demonstrate simultaneous submissions and lost acknowledgements against the intended ledger. Keep manual controls if the transaction guarantee is unavailable. |

The remaining acceptance rows are specifications for a future trial. The assumed response times, sample sizes, roles and operational rules are local illustrations. No external review or observed benefit is claimed.

## First findings and repeat checks

- The first commercial draft described duplicate tasks but left the issue transition implicit. Following C4 exposed the gap between one task receipt and one customer message. C3 now locks a pending revision and returns the existing receipt after success. On repeat inspection a duplicate cannot release another message under the stated rules. Actual locking remains untested.
- Recalculated the examples separately. Sequential finance and stock checks take 120 + 90 = 210 elapsed minutes. Running both together takes the longer 120 minutes, a conditional difference of 90. Even eliminating all nine minutes of writing and checking in the repair case would leave 240 minutes waiting. The invoice queue closes at 14 + 48 - 40 = 22, including seven outside the missing-receipt group.
- The first service design recorded a receipt after sending. Two authorised advisers could both send before either receipt arrived. In the revised S6 walkthrough, either adviser can win the shared claim, but the other sees a pending update and cannot submit. A repeat after success gets the original receipt. S7 keeps manual retries blocked on an unknown outcome. S3 still invalidates stale approval. These are design checks. A trial must demonstrate one submission in the mailbox journal and confirm that manual and deputy routes cannot bypass the claim.
