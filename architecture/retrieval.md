# Larch Atlas - which packing instruction applies?

Fictional design D1. The archive lead owns a proposed read-only service for a travelling map collection. A packer asks whether a framed sheet can travel flat. A plausible general answer could damage the object. The service must point to the applicable signed section or hand off.

## Components and trust boundaries

```text
Archive owner -> publication queue | publisher check -> version store
                                                   -> scoped text and vector indexes
Packer -> sign-in | query service -> permission filter -> ranked sections
                              | approved text only -> optional generator
                              <- draft and references | support check -> packer
```

A bar marks a trust boundary. The archive publishes document ID, revision, applicable frame type, effective dates and permitted audience. The ingestion worker rejects unsigned or incomplete metadata and records withdrawals. Index sections with headings and exceptions. The index is a derivative. Only the version store determines which rule is current.

At the user boundary derive depot and role from the session. An exact reference such as LA-17 must match the whole code. For descriptive questions search only permitted sections, then check scope, authority and revision again. A restricted title is also restricted. The model boundary may receive approved snippets and a question stripped of personal detail only when separately permitted. No model access to the store. Treat its response as untrusted. Verify references and recheck rights before display. Discard transient text after the request and keep only permitted audit references.

## Decision D1 - proposed

Start with cited passages. Add semantic retrieval only if exact search misses paraphrases. Compare against keyword search on the same collection. A whole-manual prompt would mix versions and audiences. Optional generation must improve comprehension in a separate review. If unavailable, show only the authorised source. If authority is uncertain, show no content and route to the archive lead.

**Walkthrough.** Revision 2 permits flat transport. Revision 3 requires a cradle for glazed frames. The query mentions LA-17 but omits glazing. Ask which frame is involved. If glazed, show revision 3 and its exception. An old cached answer is unsafe even when the old quote is genuine.

**Why filter before ranking?** Give an invented query for LA-17 the vector (1, 0). Assign LA-170 the vector (5, 0) and LA-17 the vector (4, 3). Cosine similarity ranks the wrong code first at 1.0 versus 0.8. A search returning only the top match followed by a code check would discard the wrong item but miss the correct one. Restrict candidates by code first. These numbers illustrate the arithmetic. They are not measured embeddings.

## Proposed acceptance tests

| Challenge | Required observation |
| --- | --- |
| LA-17 and LA-170 share words | Only the exact permitted document contributes to an ID lookup. Inspect returned IDs. |
| Remove depot rights after warming the cache | No title, text or cached answer is released. Confirm no prohibited passage reached generation. |
| Two current signed sections disagree, or none supports the claim | Withhold the conclusion and open a review reference. Never choose by similarity alone. |
| Move the exception across a chunk boundary and into the middle of the prompt | Retain the exception and cite the correct version or abstain. No unsupported direction. |

Before any trial, the archive lead holds out 20 answerable paraphrases and ten unanswerable questions. Require at least 18 correct sections in the first three results, no unsupported instructions and ten abstentions on the latter set. These are proposed local limits. A single disclosure stops the service. Rebuild affected indexes, invalidate caches and require the lead and access owner to verify withdrawal and permission checks before reopening.
