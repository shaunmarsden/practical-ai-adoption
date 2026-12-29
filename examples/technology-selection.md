# Four fictional technology decisions

All names, offers, tests and figures are invented. These examples illustrate the [comparison record](../worksheets/technology-selection.md). They describe proposed decisions and provide no evidence about a real supplier.

## Keep - Eastmere Costume Library

A booking desk wants AI to flag overdue costumes. The hire register already holds due dates, extensions and returns. A missing extension has caused a disputed reminder. The desk needs a reliable list for staff to check before contacting anyone.

Configure a daily view using the latest authorised due date. A return removes the item, an extension moves the deadline and an incomplete record goes to a clerk. Test a return entered just before the list runs and a disputed extension. Keep manual checking if either appears as an undisputed debt. The desk lead will reconsider buying a separate service only if the register cannot reflect updates in time. A drafting assistant would still depend on those same dates.

## Buy - Brindle Quay Oral History Centre

The archive needs searchable draft transcripts for 40 hours of permitted recordings per month. Its existing editor cannot retain speaker labels on export. A curator must be able to reconstruct who said what and when outside the service. Both offers allow human correction. The curator checks names and redacts restricted passages before release.

| Comparison over 12 months | Offer A | Offer B |
| --- | --- | --- |
| Quoted cash cost for 480 hours | GBP 60 a month including 40 hours, no setup fee. GBP 720 total. | GBP 120 setup plus GBP 1.50 per hour. GBP 840 total. |
| Same invented two-speaker recording | Demonstrator exports time codes and speaker labels on a premium plan. The quoted plan exports plain text only. | The quoted plan exports both fields. A curator can reopen the file and locate a disputed phrase. |
| Difficult passage with overlapping speech | A wrong name needs manual correction. | A wrong name also needs manual correction. |
| Decision | Exclude at this tier. Request a revised offer if the supplier can include the required export. | Prefer a bounded trial subject to approval of storage, reuse and deletion terms. |

At 60 hours a month, B would cost GBP 1,200 for the year including setup. A's excess rate is missing, so its peak cost is unknown. Neither figure includes curator time. A lower subscription alone cannot justify losing the attribution record.

The archive manager proposes a one-month trial of B capped at GBP 180 including setup and 40 hours. Start with invented recordings. Stop if a required export field disappears or the curator cannot check disputed passages. Before renewal, compare total correction effort with manual transcription and check the exit terms. Keep manual transcription until permission and spending authority are recorded.

## Integrate - Dewbrook Tool Exchange

The returns desk records inspected tools in a stock system. A separate reservations system still shows some inspected tools as unavailable. Both systems handle their own records correctly. Replacing either would involve migrating years of hire history.

Test a one-way connection carrying tool ID, inspection revision and availability only. The stock system owns inspection status. The reservations team owns the exception queue. Send the same revision twice, then send an older revision after a newer safety hold. Expect a single update and the hold to remain in force. If the acknowledgement is lost, read the destination before retrying. If status is uncertain, keep the tool unavailable and ask the desk to reconcile it. Retain manual transfer if the supplier cannot limit write access or reject older revisions.

## Build - High Fell Exhibition Workshop

A workshop packs reusable display panels into numbered transport racks. Two existing products organise by size but cannot represent the workshop's rule that paired panels travel together while fragile finishes occupy separate padded slots. The current spreadsheet depends on someone spotting conflicts by eye.

Build a small rules checker around the existing inventory export. Keep the inventory system and the dispatcher's release decision. A generated packing suggestion cannot establish whether every hard constraint holds. Test a missing partner, a full rack and two panels competing for one padded slot. Each must produce a visible exception with no release. A valid plan must account for every panel once.

The operations engineer owns the rules and a deputy must be able to update and rerun the tests. Limit the first prototype to two staff days using fictional lists. Keep the manual check if support cover is missing. Reconsider buying if an existing supplier can demonstrate the same cases and maintain the rules at a lower whole-life cost.
