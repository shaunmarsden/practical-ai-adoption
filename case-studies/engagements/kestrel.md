# Kestrel Yard - can stores give up a shift?

Fictional engagement for a four-depot equipment hire business with 310 staff. All records, contracts and exercises are invented.

## Discovery file

Sales promises same-day repairs. Workshop supervisors want automatic parts orders. Stores wants fewer rejected requests. Finance will fund a trial if it can test whether agency cover is removable.

| ID | September evidence at East depot | Limits |
| --- | --- | --- |
| K-A | 600 completed parts requests. Stores accepted 480 first time. All 120 returns were corrected. | The register excludes unfinished repairs. It cannot substantiate the sales promise. |
| K-B | First reason on each return: 70 missing machine codes, 30 conflicting part descriptions and 20 stock exceptions. | A correct request can still face a stock shortage. |
| K-C | Workshop notes use several terms for the same part. Stores staff report that night crews sometimes use an old catalogue. | Night staff were absent. No other depot supplied a register. |
| K-D | Agency rota and quotation: one trained clerk, four Tuesday blocks from 08:00 to 12:00 at GBP 25 per hour. Cancel a whole block five working days ahead. | Spare minutes elsewhere cannot cancel a block. The following month's rota is unknown. |

Today a fitter writes a note, a clerk searches the catalogue and stores returns mismatches to the fitter. A buyer orders separately. A sample note says "short arm, old chassis". Two catalogue rows fit. Selecting the most frequent one could order the wrong part.

## Choices and operating design

First require a valid machine code or an explicit exception in the existing form. The depot manager assigns four hours at GBP 25 from routine improvement time, deferring shelf labels. Measure a fresh 600 completed requests and list unfinished requests separately. This rule could address the largest return category without language processing.

Use a catalogue lookup for exact codes. Compare it with AI extracting candidate descriptions from free text only where wording varies. Reject direct ordering and a four-depot licence. The stock team keeps the authoritative catalogue. Procurement retains the order system. No model credentials can write either system.

**Proposed test.** In week one the systems lead prepares 40 invented notes, including ten obsolete revisions and ten ambiguous pairs, with expected matches held by stores. In week two two clerks swap manual and assisted batches and record time through correction. On the first fictional attempt the assistant suggests a current arm for the old chassis. The checker refuses it. Require the machine revision and send multiple matches to a human. Retest unseen pairs and changed revisions. Retain the original error in the comparison.

The stores lead and deputy must demonstrate rejection, manual lookup and recovery after a lost receipt. One request ID must produce at most one reservation. If the outcome is unknown, check the stock register before retrying. Any unexpected write, unsupported part reaching reservation or loss of cover stops the exercise. The depot lead restores manual lookup. An inventory manager must verify there is no live connection during the exercise. Only the operations director may restart after technical findings, updated permissions, repeat tests and cover are recorded.

No operational data or purchasing access is requested. Any later live comparison needs data-owner clearance, review of supplier retention, a staffed fallback and separate director approval. Aim for at least 540 first-time acceptances per 600 with no incorrect reservations. Compare against the corrected form alone before attributing a gain to AI.

## Financial appendix

[Inputs K1 and K2](scenarios.json) are a future month after the form change. Assume manual demand stays at 600 accepted requests. The assumed 12 minutes per request include eight for lookup, three for review and one for correction. Assisted equivalents are three, two and one. These estimates must be replaced by the new comparison.

For the financial scenario only, assume the form leaves 300 requests suitable for assisted lookup. Count confirmed manual exceptions separately from unchecked suggestions. At 300 assisted requests, 120 baseline hours fall to 90. Six hours of support leave 24 hours across interchangeable trained clerks. K1 assumes the rota can concentrate 16 of these into the four Tuesday blocks. The remaining eight are fragmented. No time is also allocated to other work.

- K1 requires named replacement clerks available for every full block, confirmed by the rota owner before each notice deadline, and written cancellation. GBP 400 forecast reduction less GBP 100 setup cash and GBP 180 monthly fees gives GBP 120 first-month net cash. No cancellations are evidenced today.
- K2 assumes the same time reduction falls outside the blocks. With zero cancellations, cash falls by GBP 280. Three cancelled blocks would cover cash costs by GBP 20. Two would leave a deficit of GBP 80. K2 leaves a GBP 730 deficit including internal costs.

Both include 12 setup hours at GBP 25 and six monthly support hours at GBP 25. Even K1 is GBP 330 short after internal costs. Setup includes the sandbox work below. The common GBP 100 internal form change sits outside both comparisons. Neither case proves a saving.

## Executive decision brief - fictional

**By 4 October, operations director:** release only the form change and 12 hours of sandbox work, GBP 400 internal time in total. No new cash, order access or agency cancellations. Use the existing test environment. Defer shelf labels and 12 hours of catalogue photography. Finance objects that K-D cannot yet support any cash claim.

On 18 October the stores lead reports the first errors, retest, effort and reviewer cover. The director must see the corrected-form baseline, safe ambiguous handling and evidenced block availability before considering a paid trial. If the form alone reaches the objective, stop there. If evidence is incomplete, retain cover and defer. The other depots and night shift stay outside scope.

Decision, conditions, signature and date: ____________________

[Compare the financial scenarios and challenges](review.md) or [return to the fictional engagements](README.md).
