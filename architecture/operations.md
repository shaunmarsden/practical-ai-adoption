# Integration, performance and operation

## Define the connection

An application programming interface (API) defines requests, responses and errors between components. A synchronous lookup fits when a person needs an immediate value and the source can meet the deadline. For long jobs, return a tracking reference after durable acceptance. Show pending until a separate status check confirms completion. An [OpenAPI description](https://spec.openapis.org/oas/v3.1.1.html) can document the contract. It does not establish permission or delivery guarantees.

A webhook reverses who starts the exchange. A source sends an event when something changes. Use it to avoid constant polling if the source supports delivery and recovery. Otherwise a scheduled pull with a checkpoint and overlap may be easier to reconcile. Verify origin and freshness using the provider's supported verification library before accepting a webhook. Reject invalid or unexpected events. [Stripe documents repeat and out-of-order delivery](https://docs.stripe.com/webhooks) for its service. Check each supplier's actual contract.

| Contract question | Suggested handling | Failure exposed |
| --- | --- | --- |
| What arrived? | Store source, event ID, object ID, revision and receipt time. Acknowledge only after durable intake. | Acknowledging before storage can lose the event. |
| Is it new? | Deduplicate deliveries by source and event. Separately reserve the intended business effect atomically. | Two different notifications can describe one action. |
| What changed? | Compare with the authoritative revision. Re-read after gaps. Reject a stale update even when delivered last. | Arrival order can overwrite a later decision. |
| Did a write happen? | Persist pending work and a stable operation ID before dispatch. Use destination deduplication and status lookup. | Timeout after commitment is an unknown result. A second write can duplicate the first. |

Where possible, commit the business change and its outgoing event together in one transaction. A worker can deliver the saved event later. Delivery can still repeat. If a destination cannot confirm or deduplicate a consequential action, route uncertainty to a person. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) do not confer exactly-once delivery.

## Identity and permissions

Authentication establishes a principal. Authorisation asks whether that principal may take this action on this object now. A workload identity identifies a service. Delegated authority limits what it can do for the user. Avoid a broad service account that silently bypasses the user's limits. Check issuer, intended recipient, validity and scope through established identity middleware. Enforce object and tenant access at the resource, including background jobs. Revoke stale grants. Keep credentials outside model input and telemetry.

A service may need permission to read a case but lack permission to disclose it to a model provider. Check both. A reviewer approving a message should see the destination, exact content and source revision. Bind approval to those values and an expiry. Compare again at commitment under a consistent state check. Any change needs a fresh decision. See [NIST on resource access](https://csrc.nist.gov/pubs/sp/800/207/final) and [OAuth security guidance](https://www.rfc-editor.org/rfc/rfc9700.html).

## Choose the least costly acceptable model

Freeze a representative set before comparing candidates. Keep expected answers with the assessor. Include ambiguous records, refusals, uncommon terminology and different access groups. Run the same permitted inputs through the manual or rules baseline, a smaller model and a stronger candidate. Record versions, prompt, sampling settings, failures, repeated runs and assistance. Reject an option that fails a mandatory control before comparing speed or price.

A smaller model may handle short extraction cheaply but create more corrections. A larger model can help on difficult language while adding delay. Route only if the router itself is tested, including misrouted hard cases. Use retrieval for changing reference facts. Consider fine-tuning for repeated behaviour only with permitted training material, held-out tests and a maintenance owner. Training is a poor mechanism for revoking access to a fact.

## A fictional budget

Suppose a request takes 80 ms for access checks, 220 ms for retrieval, 900 ms to first model token, 1,800 ms for the remaining output and 100 ms to validate. Sequential completion is 3,100 ms. Streaming can show progress earlier but an incomplete draft must not trigger an action. Measure end-to-end median and 95th percentile under representative concurrency. Adding separate component percentiles does not give the overall percentile.

Assume invented prices per million tokens of GBP 2 for ordinary input, GBP 0.50 for reused input and GBP 8 for output. With 2,000 ordinary, 1,000 reused and 500 output tokens, one call costs GBP 0.0085. At 100 calls for 85 accepted items the model costs GBP 0.01 per acceptance. Without reuse it costs GBP 1 for the batch. Add retrieval, storage, idle infrastructure, retries, human review and abandoned attempts. Use the [financial model](../guides/model-ai-workflow-finances.md) for the wider business case. No provider price or realised saving is implied.

| Cache | Benefit | When to bypass |
| --- | --- | --- |
| Repeated prompt prefix | A provider may reuse computation on a shared prefix. Generation still runs. | Little shared text or incompatible retention policy. Measure actual hits. |
| Retrieved passages | Reduces lookup time. Key by permitted scope, query, corpus, policy and encoder version. | Permission changes, uncertain freshness or deletion. Recheck the underlying record even on a hit. |
| Final response | Avoids generation for identical stable public questions. | Personalised, time-sensitive or action-bearing results. A similar question may need a different answer. |

[Provider cache example](https://openai.com/index/api-prompt-caching/). Check the current service contract before relying on a retention period or a discount.

## Deployment and failure recovery

| Pattern | Suitable when | Cost and failure to plan for |
| --- | --- | --- |
| Hosted model behind an application service | Fast experiments with permitted data and variable load | Provider outages, quotas, version change and external processing. Decline if the data boundary cannot be met. |
| Managed private endpoint | Network routing and tenant controls need tighter management | Added configuration and fixed costs. Private routing alone does not settle provider access or retention. |
| Self-hosted inference | Local control is required and a team can operate the model | Capacity, patching, licence terms and idle hardware. Avoid without operational cover. |
| Local device or scheduled batch | Offline use or a queue can tolerate delay | Local copies and version drift, or stale batch results. Recheck permissions when synchronising. |

Set a total deadline. Retry only transient, safe operations within it, with capped delay and random variation. Stop repeated calls during a sustained outage, shed excess work into a bounded queue and alert the support owner. Never switch to an unapproved backup model. Give staff the manual backlog and time of the next update.

Before expanding, release to one isolated group. Log request references, versions, durations, cost, refusal, overrides, review and final state without raw sensitive text by default. Investigate missing logs. Compare errors caught and errors escaping separately by group. Pause on loss of a required control. Roll back compatible model, prompt, schema and index versions together. Reconcile side effects separately and follow the [incident record](../worksheets/ai-governance-incident-and-change-log.md) and [retirement process](../worksheets/ai-post-launch-review.md).
