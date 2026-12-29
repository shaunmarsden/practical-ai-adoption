# Architecture evidence register

The [criteria](acceptance.md) were committed at 08408ce before implementation, against main 6b9e9fb. This is AI-assisted design work using synthetic examples. No employer material, client data, private repositories or live business systems were used. No demonstrated personal proficiency, independent validation or deployed performance is claimed.

## Overlap and reuse

The public owner listing and selected public README files were reviewed before drafting. This was an overlap check, not a source-code audit. [ChatSearch](https://github.com/shaunmarsden/chatsearch) describes a fork with local history search. No extension, source code or personal history was used. [AI for Commercial Teams](https://github.com/shaunmarsden/ai-for-commercial-teams) and [Practical AI Sales Workflows](https://github.com/shaunmarsden/practical-ai-sales-workflows) address practical work. The [claims checker](https://github.com/shaunmarsden/claims-vs-evidence-checker) points to [Sibling Projects](https://github.com/shaunmarsden/sibling-projects). This package leaves those tools in place and examines the architecture behind evidence, permissions and recovery.

The [existing oversight guide](../guides/before-you-let-ai-tools-work-together-unsupervised.md) and [workflow evidence](../workflow-transformation/evidence.md) already address handoffs and permission failures. The new material adds component trade-offs, deployment decisions and executable illustrations. Reuse the [research index](../research/adoption-index.md) for organisational evidence and the [capability index](../CAPABILITY-EVIDENCE.md) for existing work samples.

## Source register

Public material checked 29 December 2026 in the working session. Research dates are first preprint submissions. Technical standards use the cited edition. Undated living pages carry an access date only. No inference price, context limit, service guarantee or current product tier is asserted.

| Primary material and date | Verified point | Limit or interpretation |
| --- | --- | --- |
| [Brown et al.](https://arxiv.org/abs/2005.14165), 28 May 2020 | Research on autoregressive language modelling and examples supplied at inference. | Examples are a steering method. Correctness still requires checks. |
| [Liu et al.](https://arxiv.org/abs/2307.03172), 6 July 2023 | Empirical variation with evidence position in long contexts. | Test placement on the chosen model. No universal accuracy penalty. |
| [Reimers and Gurevych](https://arxiv.org/abs/1908.10084), 27 August 2019 | Sentence embeddings compared using cosine similarity. | No local relevance threshold follows. |
| [Lewis et al.](https://arxiv.org/abs/2005.11401), 22 May 2020 | Retrieval paired with generation for knowledge-intensive tasks. | Access filtering, abstention and version handling are proposed engineering choices. |
| [OpenAI structured outputs](https://openai.com/index/introducing-structured-outputs-in-the-api/), 6 August 2024 | Provider describes schema constraints and exceptions for refusal or interrupted output. | Format success cannot prove semantic accuracy. |
| [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling/), accessed 29 December 2026 | Application executes a requested function in the documented flow. | The host must define its own authorisation checks. |
| [OpenAI prompt caching](https://openai.com/index/api-prompt-caching/), 1 October 2024 | Provider example of prefix reuse. | The local GBP rates are invented. |
| [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), 19 December 2024 | Practitioner distinction between fixed orchestration and model-directed work. | Vendor advice cannot establish that autonomy improves the fictional cases. |
| [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html), 24 October 2024 | Interface description specification. | A documented operation may still be incorrectly implemented. |
| [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), June 2022 | HTTP semantics of repeated requests. | A durable reservation and destination receipt require application design. |
| [Stripe webhook documentation](https://docs.stripe.com/webhooks), accessed 29 December 2026 | Supplier describes event order and duplicate considerations. | Supplier-specific behaviour. A candidate CloudEvents release page was inaccessible and was not used. |
| [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html), January 2025 | OAuth best current practice includes audience restriction. | An accepted token does not grant every object permission. |
| [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final), August 2020 | Resource-centred access decisions. | These examples implement no authentication. |
| [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10), 26 January 2023, [Manage 4.1](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) | Voluntary guidance covers monitoring and recovery. | No certification or legal opinion. |

## Adverse review and reproducible results

Run the [index command](README.md#try-the-checks) against [the tests](test_designs.py) and [policy examples](policy_examples.py). These tests and designs share an authoring process. The functions receive synthetic, typed values and trusted state from the caller. They are unsuitable as security controls. No independent or blind evaluation occurred.

| Design | Local observation | What a real implementation would still have to prove |
| --- | --- | --- |
| D1 | Exact code and revision exclude the similar ID. Reusing the passage list with revoked scope returns nothing. Blank, absent and competing current passages yield no answer. | Actual access enforcement before retrieval, cache invalidation, recall, citation accuracy and refusal quality. |
| D2 | Event-only deduplication leaves two IDs for one enquiry. A shared lock permits one reservation across ten submissions. A stale revision and competing owners are rejected. Unknown cannot return to pending. | The lock is process-local and volatile. There is no durable transaction, delivery, receipt verification or multi-worker crash test. |
| D3 | Changed case, destination, version, text or expiry fails the comparison. Missing cover and unrelated IDs fail. A matched false refund promise passes the mechanical check. | The last result is a retained counterexample. A reference can be valid while the claim is false. Real review, atomic release and downstream correction remain untested. |
| D4 | Disallowed action, changed subject, revoked grant, repeated call, fourth read and deadline stop the example. | No model interpreted an instruction. Actual brokerage, resource policy, concurrent reservations and cancellation of running work remain untested. |

**First failure retained.** The initial 12 tests passed. A separate zero-budget probe still admitted a free read. A new test spent the final unit and requested a free status lookup. The first expanded run had one failure in 13, with `AssertionError: True is not false` in `test_exhausted_budget_even_if_next_read_is_free`. The admission rule now checks remaining budget before comparing the quoted cost. All 13 passed on rerun. This is a local stop rule, not a universal billing requirement.

The cost check confirms GBP 0.01 per accepted result for the example batch and GBP 1 total without prefix reuse. No model latency, savings, production capacity or security properties were measured.

## Final local run

Two numerical checks added after the budget correction showed that the closest synthetic vector can have the wrong code and rejected zero, mismatched and non-finite examples. The final architecture suite passed 15 of 15. All 30 local reference occurrences resolved, including the heading fragment. All package text passed an ASCII check.

At the repository root, `python3 .github/scripts/repo_checks.py` passed on 156 Markdown files. The six finance tests and eight pilot tests in the capability index passed. `npm test` passed 74 tests and `npm run test:compare` completed with AD-19 and N16 still identified as limits. These existing suites do not exercise the new design examples. Run the architecture command separately.
