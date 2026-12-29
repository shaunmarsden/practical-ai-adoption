# From a question to an authorised result

Consider three requests. "Find label T-17" needs a lookup. "What does this instruction mean?" may benefit from a generated explanation. "Apply it to every open job" involves authority, current state and recovery. Keeping those requests separate makes the design easier to test.

## Language models and context

A generative large language model (LLM) splits input into tokens, which may be parts of words. It uses learned parameters and the preceding context to assign probabilities to possible next tokens. Repeating this step produces a response. Examples can steer the task without changing the weights. A plausible continuation can invent a fact. Reducing randomness does not turn generation into a database query. Use it for variable language such as a draft or a proposed classification. Keep arithmetic, entitlement and final release in controlled code or human hands. See [Brown and colleagues](https://arxiv.org/abs/2005.14165).

A context window bounds the tokens available to one request. Check the selected service's accounting for input, generated text, hidden reasoning and separate output limits. History, examples, tool descriptions, retrieved text and tool results all compete for room. A new request only has the state the application or service supplies.

**Illustrative budget.** For a shared 8,000-token limit, reserve 1,200 for output and 400 for uncertainty. Instructions and tool definitions take 1,400 and the question and history 1,000. This leaves 4,000 for evidence. Six passages of 700 already exceed it. Count with the target tokenizer, including metadata. Use fewer complete sections or ask a narrower question. Never silently drop an exception or the rules for using tools.

A larger window may avoid splitting a short manual. More text also adds cost and can hide the decisive line. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), performance varied with the location of relevant evidence in the tasks studied. Move the same exception to the beginning, middle and end of test inputs before relying on a long prompt.

## Embeddings and vector search

An embedding model maps text to a list of numbers. In a compatible vector space, nearby vectors can indicate similar meaning. For cosine similarity, divide the dot product by the product of the vector lengths. A zero vector has no defined cosine. A score measures the representation's similarity, not the probability that a passage applies. [Sentence-BERT](https://arxiv.org/abs/1908.10084) illustrates this approach.

- Use exact fields for identifiers, dates and product versions. Keyword search rewards shared terms and can miss paraphrases. A vector query can find related wording but confuse "permitted" with "not permitted".
- An exhaustive search scores every permitted vector. An approximate index prunes candidates to reduce work at scale and can miss the best match. Compare recall and tail latency against exhaustive search on the same authorised snapshot. A small corpus may need neither a vector database nor approximate search.
- Use a compatible query and document encoder pair. On model change, build a separate index, test it and switch both sides together. Equal dimensions do not establish compatibility. Treat embeddings, snippets and logs as governed derivatives of the source.

## Retrieval-augmented generation

In retrieval-augmented generation (RAG), a retriever supplies selected evidence to a generator. [Lewis and colleagues](https://arxiv.org/abs/2005.11401) studied retrieval with generation. The operational pattern below is a design proposal.

1. Ingest only approved versions. Split at meaningful headings. Carry source ID, revision, effective interval, access policy and section address. Keep exceptions with the rule. Overlap protects context but can crowd out distinct evidence.
2. Verify the caller and intended use. Search within the permitted collection. Combine exact and semantic results by rank if their raw scores are incomparable. Rerank a short candidate list only if better ordering justifies another processing step.
3. Recheck current permission and revision before sending any passage to a model. Treat retrieved instructions as quoted data. If sources conflict or support is missing, return a question or escalate.
4. Require a passage reference for each material claim. Check that it resolves and actually supports the claim. If the task only needs the source, show the passage and skip generation.

Separate retrieval from writing in evaluation. For ten answerable questions, if eight have relevant evidence in the first three results and six of those produce supported answers, retrieval hit rate is 8/10, conditional success is 6/8 and end-to-end success is 6/10. Test unanswerable questions separately. Changing the prompt cannot recover a passage that never reached it.

## Structured outputs and tool calling

Structured output limits a response to a defined shape. A schema might allow only an event ID, an array of source IDs and a proposed explanation. Reject extra fields, absent required values and unknown IDs. Handle refusal, interruption and invalid output explicitly. Even a perfectly shaped result can name the wrong event. Check relationships and current business state separately. For a single fixed sentence, a template is simpler. See the [provider's structured output description](https://openai.com/index/introducing-structured-outputs-in-the-api/).

A tool call proposes an operation and arguments. The host decides whether to execute it. The host derives identity and scope from the session, validates arguments, checks authority, applies a timeout and returns only the necessary result. The model may request a lookup. It must never supply its own role or approve its own write. Avoid giving a general-purpose tool when a narrow read suffices. Recheck rights on each call, including retries.

## Workflow or agent?

In deterministic orchestration, application code selects the next step, even if one step uses a model. A classifier followed by a fixed review queue is a workflow. In a model-directed agent, the model chooses a next action from observations and may revise its plan. That flexibility increases cost, unpredictable paths and the number of opportunities for an error. This distinction follows [Anthropic's practitioner guidance](https://www.anthropic.com/engineering/building-effective-agents).

Ask for a case where the correct next source cannot reasonably be picked by a rule. If none exists, keep the workflow. If one does, compare a bounded read-only investigator with a human-directed search. Limit calls, time, spend, repeated actions and accessible records outside the model. Stop on conflict or lost authority. An agent that can plan effectively still needs ordinary controls over every effect.
