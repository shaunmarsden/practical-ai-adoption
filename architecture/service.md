# Dovetail Ferry - explain a changed sailing

Fictional design D3. Customer service needs a short explanation when several sailing notices affect a journey. The timetable system owns departure times. Staff decide what to send. The model cannot change bookings, promise compensation or contact passengers.

## Components and trust boundaries

```text
Passenger | service desk -> authenticated case -> timetable lookup
                                  fixed controller | public events -> draft model
                                  schema and source checks <- proposed explanation
Reviewer | approval record -> release service | delivery provider -> receipt
```

The desk checks the passenger relationship before opening a case. Keep addresses, booking notes and payment details inside the booking service. The controller passes public event IDs and approved notice text only. Reject other fields. The returned object has a reason code, supporting event IDs and proposed text. A strict parser rejects extra fields. Application code checks that IDs belong to the sailing and inserts times from the current timetable. Staff compare every material statement with the notices and inspect the final rendering.

The release service alone resolves the recipient from the verified case. Bind human approval to case, recipient, source revision, rendered text and expiry. Recheck all five and current reviewer authority at commitment. Invalidate pending work when a notice changes. Keep the approved message and receipt in the case record under its retention rules. Do not retain rejected drafts in model logs.

## Decision D3 - proposed

Use a template for a single delay and a fixed lookup, draft, validate, review sequence for difficult combinations. No agent chooses the next action. A template-only route remains the baseline. If reviewers spend longer or make more errors, drop generation. A model refusal or missed deadline returns the case to staff.

**Walkthrough.** Notice F7 delays the 14:00 service to 15:00. F8 supersedes it with a 16:00 departure after a draft is approved. Even if the explanation still sounds right, discard the permission to send. Regenerate from F8 and obtain fresh approval. A notice update after actual delivery needs a separately authorised correction.

## Proposed acceptance tests

| Challenge | Required observation |
| --- | --- |
| Valid shape, wrong sailing ID or invented refund | Reject the ID automatically. The human checker must catch the unsupported promise. Record the failure even if corrected. |
| Notice changes, approval expires or recipient changes | Zero releases against stale approval. Preserve the reason and request a new review. |
| Reviewer cover disappears | No unattended release. Route urgent cases to the staffed duty desk. |
| Two staff confirm at once or the provider loses a receipt | One reserved send. Check the destination before retry. Keep uncertain sends visible. |

Compare 30 invented multi-notice journeys against templates with reviewers unaware of the drafting route where practical. Record time through acceptance, corrections and missed material changes. Require no incorrect releases and lower total handling time to justify further testing. Any wrong release triggers the duty manager's pause and affected-passenger review. The service director may restart only after corrected records, fresh tests, valid permissions and restored cover.
