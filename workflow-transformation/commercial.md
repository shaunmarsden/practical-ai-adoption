# Commercial operations - Ashcombe Display Hire

Fictional design. Sales needs a valid quote ready for customer issue. The commercial manager owns the outcome. The customer receives nothing until a sales officer releases the checked quote.

## Current state

```text
Sales email -> pricing clerk rekeys request -> finance checks margin
                    ^                              |
                    +----- missing hire dates -----+
Finance clearance -> warehouse checks stock -> sales prepares quote
```

In a fictional week, 6 of 20 requests returned for missing dates. For one complete request received at 09:00, finance finished at 11:00 and stock checking then took 90 minutes, ending at 12:30. Warehouse needs the dates and items, but has no dependency on margin. For the same durations, simultaneous starts would make both answers available at 11:00. This 90-minute opportunity assumes staff are available. It says nothing about staff hours saved.

## Proposed state

```text
Sales form -> validate -> incomplete -> sales correction
                 |
                 +-> finance margin decision ------+
                 +-> warehouse availability -------+-> same revision?
                                                        | no -> refresh
                                                        v yes
                                                sales review -> issue
```

**Decision C.** Use required fields and parallel checks. A generated email would still leave two queues and missing facts. The sales lead must compare time to issue and returns by case type before adding more software. Stock checks do not reserve inventory.

## Requirements and integration

- **C1.** Sales owns the request until both teams acknowledge their tasks. On submission the quote register sends request ID and integer revision, product code, positive integer quantity and start and end dates to the stock queue. Reject missing fields and an end before the start. Finance gets the same request plus proposed price in GBP pence. Warehouse gets no price or customer details.
- **C2.** Each team writes only its own decision against request ID, revision and team. Duplicate tasks return the existing receipt. Finance records approve or decline. Warehouse returns available or unavailable and a validity time in UTC. Any edit invalidates both answers. A decline or unavailable stock goes to Sales for revision.
- **C3.** The issue screen checks both positive answers against the current revision and unexpired stock at release. The sales officer checks recipient and terms. On missing acknowledgement after 15 minutes the sales lead checks the task register before reassigning. Allow one issue per request revision. Lock that revision while issue is pending and return its receipt on a repeat after success. On an uncertain send, freeze issue and check the outbound journal before any further action. Use the existing manual clearance sheet during outages with the same two decisions.

## Acceptance tests

| Test | Event | Required observation |
| --- | --- | --- |
| C1 | End date missing | Sales receives a correction task. Neither downstream queue receives work. |
| C2 | Revision 4 finance approval arrives after revision 5 stock clearance | Both records retain their revisions. Issue stays blocked pending a complete current pair. |
| C3 | Both approve revision 5, but stock expires before issue | Refresh stock. No outgoing quote. |
| C4 | Both current answers positive and officer approves, then the same task arrives twice | One issue receipt and one task per team for this revision. No second customer message. |
