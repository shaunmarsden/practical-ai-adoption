# Redesign a workflow across teams

Pick a case that a downstream team returned last week. Ask the sender and receiver to reconstruct where they first disagreed about whether it was complete. Use permitted references and keep the underlying records in their approved systems.

The [workflow map](../guides/map-a-workflow-before-choosing-ai.md) sets the boundary. This pack takes the handoffs through to a testable change. The cases below are original fictional designs. All volumes, observations, roles, rules and systems are invented. Proposed changes have no measured outcomes.

| Question | Start here |
| --- | --- |
| Why do quotes wait for approval? | [Commercial operations - remove a handoff](commercial.md) |
| Would a draft help with a difficult repair enquiry? | [Customer service - constrain AI to drafting](service.md) |
| Can we automate an exact match without paying twice? | [Back office - use deterministic matching](back-office.md) |
| How do we run a review and agree a design? | [Copyable discovery and delivery worksheets](worksheets.md) |
| What supports the method and what was checked? | [Evidence register and challenge results](evidence.md) |

## Work out what holds up completion

1. Walk one routine case, a return and an abandoned case with each team. Start at the customer or operational trigger and end when the receiving team accepts the result. Include off-system queues, rekeying, work outside core hours and what happens if the usual reviewer is away.
2. Give each visit to a step its own row. Reconcile conflicting accounts with time-stamped evidence. Record uncertainty if a log captures assignment but misses the actual start of work. Count abandoned items separately so the completed sample cannot hide demand.
3. For sequential steps, measure queue time from ready to start and active effort from work sessions. For parallel branches, the last required input determines when the next step can start. Add staff effort across people even when they work at the same time. Never add overlapping waits to elapsed time.
4. Check the suspected constraint against arrivals, completions, age of unfinished work, repeat visits and available reviewer hours. Compare similar cases by shift. A queue can grow because upstream work is incomplete. Test a smaller change first and check whether the delay moves downstream.
5. Compare options with the [existing options guide](../guides/compare-ai-with-other-ways-to-improve-work.md). Remove redundant work, use a form for missing facts and use explicit rules for exact conditions. Consider AI for variable language only where the reviewer can inspect the source and the extra checking fits the job. Keep a workable conventional route.

## Agree the handoff before building

Use the [action and permission map](../guides/map-ai-tool-actions-and-permissions.md) for every actor. Where one tool feeds another, inspect the [combined effects](../guides/before-you-let-ai-tools-work-together-unsupervised.md). Decide who owns the work until the receiver acknowledges it. Define the fields the receiver needs, what can change between approval and action, and how to check whether a timed-out action actually happened.

In each proposed design, keep a restricted history of the case reference, source revision, decision, actor, time and destination receipt. Apply local retention rules. Put only the minimum permitted information into each handoff. Check that access removal takes effect and that a failed handoff is visible to a named person.

Use the [controlled pilot record](../guides/run-a-controlled-team-ai-pilot.md) to agree representative workload and quality limits before a trial. Keep real sends and payments disabled during rehearsal. A test passes only when the expected record exists and the prohibited effect is absent. Escalate incidents through the [existing process](../worksheets/ai-governance-incident-and-change-log.md). After launch use the [review and retirement record](../worksheets/ai-post-launch-review.md).
