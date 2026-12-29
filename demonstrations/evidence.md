# Evidence register - synthetic workflow exercises

The criteria were frozen in 1bac060. The [workflow package](../workflow-transformation/README.md) covers quote review, repair replies and invoice matching. The [consulting packs](../case-studies/engagements/README.md) cover surveying, equipment hire and insurance. The [public portfolio](https://github.com/shaunmarsden/portfolio) already includes a service request approval exercise and local transfer lab. These examples instead test versioned clause selection, physical count correction and compensating a cross-service reservation. No sibling implementation was imported.

## Primary material and local interpretation

- [RFC 9110 section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), June 2022, explains limits on repeating operations. The receipt lookup and explicit uncertain state are local design decisions. There is no HTTP traffic.
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final), August 2020, addresses access to resources. The examples recheck scope and separate roles. A caller-supplied actor label is not authentication.
- [OpenAI structured outputs](https://openai.com/index/introducing-structured-outputs-in-the-api/), 6 August 2024, describes provider schema constraints. The local selector is a deterministic function. Exact text checking is possible because paraphrase is deliberately excluded.

## First observations and limits

[Tests](test_workflows.py) passed 12 of 12 on the first complete run. The deliberate failures remain executable. The desk withholds conflicting, missing, revoked and unsupported results. A counter's approval and a modified snapshot fail. A rejected request remains rejected. Two competing revisions cannot both update the stock.

The scripted trip first times out after the transport service commits. The separate process in the restart test confirms the existing booking with zero new create calls. A timeout before writing requires a lookup before retry. A wrong receipt stays on manual hold. A declined trip leaves a cancelled room. These are injected events, not observed supplier behaviour.

The local audit stores actor, sequence, reference and result. It is mutable and temporary. The mock assumes trusted fixture metadata, one dispatcher, reliable local storage, immediate status visibility and a cancellation endpoint that can be repeated. It cannot test distributed locks, real identity, cancellation outages, provider retention or model accuracy. For a production proposal use the [permissions guide](../guides/map-ai-tool-actions-and-permissions.md) and [rollout plan](../organisational-delivery/rollout.md).
