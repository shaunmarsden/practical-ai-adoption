# Practise a consulting decision

Choose a role and a fictional problem. Produce an artefact before opening the [answer notes](answers.md). Each round should end with a decision, a credible alternative, the most important missing fact and a condition that would change the recommendation. Use synthetic information only.

| Role | First pass | Final defence |
|---|---|---|
| AI Solutions Consultant | 1, 4, 5, 6 | Give a three-minute demonstration to a buyer. Show a refused action and explain what a production connector would have to guarantee. |
| AI Consultant | 1, 2, 3, 6 | Present the funding decision to Finance. Reconcile the counterfactual with the workforce impact. |
| AI Transformation Consultant | 1, 3, 2, 6 | Hand the workflow to a deputy. Demonstrate how loss of cover changes the rollout decision. |
| Solutions Architect | 1, 4, 5, 6 | Defend trust boundaries and recovery on a blank board. Explain how to disprove one integration assumption. |

Then complete any skipped modules. On the first pass read the linked material, close it and answer aloud. On a later day start with the question alone. Compare your reasoning with the evidence after each attempt. Record omissions and repeat with one changed constraint. The numbered exercises build towards an unscripted defence.

## 1. Establish the commercial problem

A baseline describes what happens today, including exceptions. A counterfactual describes what would happen without your proposal. Read the [discovery prompts](../organisational-discovery/interviews.md) and [investment guide](../guides/plan-organisational-ai-investment.md).

**Interview.** A fictional instrument hire firm wants a quoting assistant. Sales says replies are slow. Operations says quotes wait for a stock check. Finance will fund one change. Ask five questions that could disprove the need for AI. Sketch the current process and write a one-paragraph decision comparing a form change with drafting assistance. What would you stop funding?

## 2. Translate time into money

Usable time is time someone can actually schedule. A reduction in payments requires an identifiable charge to disappear. Study the [model](../tools/financial-measurement/README.md).

**Interview.** Setup costs GBP 300 and operation costs GBP 150 per month. Three whole four-hour shifts a month cost GBP 100 each. The team saves 20 usable hours. Calculate three-month net cash if all, two or no shifts disappear. Give a reason why the most attractive case could fail. Deliver a two-line board recommendation and a separate service measure.

## 3. Govern a change

Accountability means someone can decide and explain what evidence they relied on. Read the [governance record](../worksheets/ai-governance-decision-record.md) and [ownership sheet](../worksheets/ai-adoption-ownership.md).

**Interview.** A drafting tool sent a message. The sponsor wants it back before the evening peak. Staff have logins but the only reviewer is away. Write a stop notice and a restart checklist. Explain why a lower usage rate may be healthy. Name the denominator you would use to detect unchecked work.

## 4. Draw two architectures

A trust boundary is a point where the receiving component must check what the caller may do. Read [components](../architecture/components.md) and the [platform worksheet](../enterprise-platforms/selection.md).

**Board A.** Draw staff policy search from sign-in to citation. Mark identity, index, cache and source. Show what changes when group membership is revoked. Defend buying an assistant against fixing search first.

**Board B.** Draw a room and shuttle reservation with two separate suppliers. Mark durable state before each call, lost replies, reconciliation and cancellation. Why would you exclude an agent? Redraw with a supplier whose search lags behind writes.

## 5. Demonstrate and troubleshoot

A receipt is evidence of what a service recorded. A timeout says only that a reply was missing. From the root use Python 3.10 or later with SQLite. Follow the [local script](../demonstrations/README.md).

```sh
python3 demonstrations/run.py --review
python3 -m unittest discover -s demonstrations
```

Choose reject. Repeat the first command with approve in a new run. Save the two audit excerpts separately. Identify the first divergent event and check whether the rejected run created a stock adjustment. Explain what prevents a second booking. If an operator sees a receipt with the wrong room, which next call must be blocked? Distinguish an operator choice in a simulation from live authorisation.

## 6. Defend a release

A regression is a previously satisfactory behaviour that now fails. Read the [evaluation design](../evaluation-engineering/README.md). Predict each exit before running separately.

```sh
python3 evaluation-engineering/evaluate.py --candidate baseline.json
python3 evaluation-engineering/evaluate.py
python3 evaluation-engineering/monitor.py
```

**Incident.** The sponsor offers a higher cost ceiling. Diagnose the remaining problems from the report. Distinguish unreliable evidence from a measured regression. Write the release decision and a rollback trigger. What would you need from a human reviewer?

## Closed-book defence

Put the notes away. Use the last digit of the current minute to change your completed design. For 0-3 remove the approver, for 4-6 halve the available operating budget, for 7-9 make the main data source a day stale. In five minutes redraw the affected path, identify a previously safe assumption that now fails, state the minimum safe service and specify a test that could overturn your decision. Then argue for the strongest rejected alternative. There is no prepared solution to this combination.

Review against four questions. Can another person trace each factual claim to an artefact? Does the decision specify who can stop it? Is there an observable failure condition? Could the alternative win under stated evidence? Keep unresolved objections with the attempt.

## Keep a portable record

Copy [tracker.csv](tracker.csv) outside the public repository. Use one row per attempt. Record dates separately for reading, unaided explanation, exercise and demonstration only when each occurs. Attach the exact task, version, evidence path and any help used. Leave missing stages blank. Reserve independent verification for a separate assessor's dated observation with scope, method and record. Rehearsal, automated checks and self-review cannot fill that field. Store no personal or confidential material in public evidence.
