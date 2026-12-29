# Designing AI systems for work

Start with one decision the system must support. Write down the smallest acceptable result, the person who can act on it and the cost of being wrong. If the same input must always produce a result defined by a known rule, implement the rule first.

This is a design reference and a local exercise. The four organisations, records and performance assumptions are fictional. These systems have not been built or deployed.

## Choose a design

| Problem | First option to test | Reason to add complexity | Worked decision |
| --- | --- | --- | --- |
| Find an approved instruction | Exact reference or keyword search | Different wording hides relevant passages | [Document retrieval at Larch Atlas](retrieval.md) |
| Allocate a sales enquiry | Decision table and transaction | None when all fields are defined | [Commercial operations at Flint Parade](commercial.md) |
| Explain a service delay | Template with checked fields | Several events need a readable summary | [Customer service at Dovetail Ferry](service.md) |
| Investigate a discrepancy | Fixed, authorised lookups | A result can change which evidence is needed next | [Governed assistant at Wren Foundry](assistant.md) |

Read [how the components work](components.md) and [how to run and evaluate them](operations.md). Use the [interview questions](interview.md) to defend a choice. Inspect the [source register and challenge results](evidence.md) against the [original acceptance plan](acceptance.md).

## Copyable architecture decision record

- Decision owner, date, status and deadline:
- One representative input, required output and unacceptable effect:
- Current route, observed failure, non-AI alternative and work displaced:
- Which choices follow fixed rules? Which require interpretation? Which require a person?
- Diagram with each system owner, direction, data fields, authority and retention:
- Decision, rejected options and evidence that would reverse it:
- Model, index, prompt, policy and interface versions if applicable:
- Baseline, quality floor, peak load, time limit, cost ceiling and stop rule:
- Adverse test, expected state, observed state and evidence reference:
- Fallback, open-item reconciliation, support cover and restart authority:

Carry the record into the existing [permission map](../guides/map-ai-tool-actions-and-permissions.md), [governance decision](../worksheets/ai-governance-decision-record.md) and [rollout plan](../organisational-delivery/rollout.md). A design review cannot grant production access.

## Try the checks

From the repository root, with Python 3 and its standard library:

```sh
python3 -m unittest discover -s architecture -v
```

The [local examples](policy_examples.py) exercise selected rules and calculations with invented data. The [tests](test_designs.py) run without accounts, model calls or network access. Each case also specifies tests that require a future implementation.
