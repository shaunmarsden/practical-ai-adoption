# Architecture interview practice

These are fictional questions with example answers. Try answering before reading the explanation. A strong answer names the data, who makes the decision, a failure to test and a reason to choose the simpler route. The linked sources support the mechanisms. The proposed controls are design judgements.

## 1. Can a longer prompt replace search?

For a short, stable manual that every caller may read, test that first. Count the complete request and reserve output space. Repeat the test with an exception in different positions. If users have different rights or revisions change frequently, retrieve permitted passages at request time. [Liu et al.](https://arxiv.org/abs/2307.03172) found position effects in the systems they studied. A large advertised limit tells me what fits, not what will be used reliably.

## 2. Why did the nearest passage give the wrong answer?

Similarity can match the topic while missing an identifier or a negation. In [Larch Atlas](retrieval.md), filter for LA-17, effective version and caller access before ranking. Compare exact and approximate results on the same eligible set. If the right section never appeared, investigate ingestion or retrieval before rewriting the prompt. [Sentence-BERT](https://arxiv.org/abs/1908.10084) explains sentence representations.

## 3. How would you evaluate RAG without rewarding guesses?

Hold back questions with known supporting passages and questions with no answer. Score retrieval, cited support, correctness and abstention separately. A correct guess without the required evidence fails. Compare against returning the passage alone. [Lewis et al.](https://arxiv.org/abs/2005.11401) describe knowledge retrieval combined with generation. Local evidence requirements are additional.

## 4. Does a strict schema make a response safe to send?

No. A valid event ID can belong to another sailing. Reject unrelated references in code, have the reviewer compare meaning and require the latest approved rendering at release. Handle a refusal or truncated output without action. The [structured output announcement](https://openai.com/index/introducing-structured-outputs-in-the-api/) describes format constraints. The local semantic counterexample still passes a mechanical approval check.

## 5. Who runs the tool and whose rights apply?

For an application-defined function the host executes the requested operation. Bind the verified user to the service transaction, enforce both the service's remit and the user's current rights and return minimal fields. A token intended for another resource is unacceptable. See the [function calling flow](https://developers.openai.com/api/docs/guides/function-calling/) and [RFC 9700 section 2.3](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.3).

## 6. When would you let the model choose the next step?

Only where observations genuinely change the investigation and fixed lookups struggle. In [Wren Foundry](assistant.md), a sync delay has a fixed path. Inconsistent historic equivalence notes might justify a bounded investigation. Test against staff search. Stop on conflicts, repeated calls or exhausted limits. [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) distinguishes predefined paths from model-directed execution.

## 7. Why did an event register fail to prevent two sales tasks?

Two event IDs can refer to one enquiry. Reserve the business operation under a unique key before dispatch. Require destination deduplication or reconciliation. Recording two deliveries may be correct while creating two tasks is wrong. See [Stripe's delivery guidance](https://docs.stripe.com/webhooks) and [Flint Parade](commercial.md).

## 8. A write times out. Can we retry?

A timeout describes what the caller observed. The destination may have committed. Check the receipt by operation ID and retry only under a contract that makes repetition safe. Hold unresolved effects for reconciliation. [RFC 9110 section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) explains the retry distinction.

## 9. How can a cheaper model cost more?

Compare cost per accepted case after errors, retries and staff time. A half-price call needing three attempts costs more in inference alone. For a hard deadline measure time to a validated result, including queueing. Compare cached and uncached requests separately. [OpenAI's caching announcement](https://openai.com/index/api-prompt-caching/) describes prefix reuse, not a guarantee for any current quote.

## 10. Would moving the model in-house resolve access concerns?

Hosting changes who operates inference. It does not settle record access, logs, backups or stale results. Compare a managed service with self-hosting on the same data boundary and include on-call capacity. Require denial after role removal in both. [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) treats access as a resource decision.

## 11. What belongs in a production readiness review?

Walk through the versioned interface, authenticated caller, approved fields, expected error responses, timeouts, manual route and rollback owner. Confirm operators can find and reconcile uncertain cases. An [OpenAPI contract](https://spec.openapis.org/oas/v3.1.1.html) describes the interface. It cannot demonstrate recovery under load. Take the [rollout plan](../organisational-delivery/rollout.md) to the receiving team.

## 12. What evidence would make you withdraw the model?

An unauthorised disclosure warrants immediate containment. A persistent rise in checking effort can justify retirement even if drafts read well. Compare accepted quality, overrides, full effort and continued demand with the simpler route. Preserve records needed for review and verify withdrawal separately. See [NIST AI RMF, Manage 4.1](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) and the [post-launch decision](../worksheets/ai-post-launch-review.md).
