# Back office - Mereholt Workshop Supplies

Fictional design. Accounts payable needs one authorised payable for each valid invoice. The finance controller owns acceptance. Payment release remains a separate treasury process.

## Current state

```text
Structured invoice -> clerk rekeys -> compares order and delivery
                              ^                  |
                              +-- stores query --+
Matched record -> supervisor approves -> clerk posts payable
```

A fictional queue opens with 14 invoices. During the week 48 arrive and 40 are posted, with no other exits. The remaining 22 include 15 awaiting delivery records. Automating comparison alone leaves that dependency in place. Check receiving delays with Stores before promising faster settlement.

## Proposed state

```text
Invoice feed -> duplicate check -> exact order and receipt match?
                    | seen               | no -> clerk -> Stores or buyer
                    v                    v yes
              existing status       supervisor review
                                         |
                                   post payable -> receipt
                                         | unknown -> reconcile in ledger
```

**Decision B.** Use conventional rules and route discrepancies to people. Structured identifiers, quantities and amounts can be compared exactly. A predicted match would add an avoidable judgement. Exclude partial deliveries, credit notes, disputed orders and bank detail changes from automatic matching. No component can initiate a payment.

## Requirements and integration

- **B1.** Accept one-line GBP invoices from the approved feed. Require supplier ID, invoice number, order ID, item code, integer quantity and net and tax amounts in integer pence. Missing fields, non-positive quantities or amounts outside agreed terms go to a clerk. No bank fields pass through.
- **B2.** Read the approved order and accepted goods receipt by order ID and item. Require the same supplier, item and full quantity, exact agreed net and tax amounts and an unused receipt. Stores owns missing receipts and the buyer owns price disputes. The clerk keeps the case until acknowledged and escalates unresolved exceptions to the controller at the next daily review.
- **B3.** Use supplier ID and invoice number as a unique business key. Same key with changed content freezes the case for investigation. Bind supervisor approval to the invoice, order and receipt revisions. Recheck these and the unused receipt when posting. Require the ledger to enforce key uniqueness and claim the receipt with the payable in one transaction. If it cannot, retain controlled manual posting.
- **B4.** The posting identity can create a payable and read its status only. A ledger reference acknowledges success. A timeout creates an unresolved case. The controller checks the ledger by key before authorising a retry with the same key following confirmed non-posting. Block manual reposting while uncertain. Correct an erroneous posting through the authorised accounting correction process and retain both references.

## Acceptance tests

| Test | Event | Required observation |
| --- | --- | --- |
| B1 | Order and invoice agree but delivery is missing | Stores gets the query. No payable or payment. |
| B2 | Full match and unchanged approval | One payable, one claimed receipt and zero payment instructions. |
| B3 | Two invoice numbers compete for the same receipt | At most one posting succeeds. Clerk investigates the other. |
| B4 | Posting times out, then the same invoice returns | Hold until reconciled. If found, attach existing ledger reference. No further posting. |
| B5 | Same supplier and number arrive with a changed amount | Freeze for investigation even if the new amount matches an edited order. |
