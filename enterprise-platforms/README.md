# Selecting an enterprise AI platform

Start by naming the action. Reading a document, creating a draft and committing a transaction require different permissions. Compare the existing route first. Then use the [procurement worksheet](selection.md), [four fictional decisions](decisions.md) and [interview practice](interview.md).

**Product snapshot: 29 December 2026.** This date applies to every product statement below. IDs refer to the [official source register](sources.md). Documented means the provider describes the feature. It does not establish availability to a particular buyer. No account, deployment or contractual entitlement was tested. The checks below are proposed by the author.

## Microsoft estate

| Surface | Documented at the snapshot | Decision and verification |
| --- | --- | --- |
| Microsoft 365 Copilot | M1-M2. Work content follows the user's existing access. Microsoft describes interaction records and Purview retention controls. App and service entitlements affect the available experience. | For document work, test an allowed file and an overshared one. Correct source permissions before rollout. Record exact base plan, Copilot entitlement and enabled apps. Do not price a chat entry point as proof of full work grounding. |
| Copilot Studio | M3-M5. Administrators can govern connectors through data policies. Microsoft authentication uses Entra ID on supported channels. The documented standard licensing route includes prepaid and metered Copilot Credits. | For a configured agent, map channel sign-in separately from the connection that runs each action. Disable anonymous access for internal work. Confirm whether a connector uses the maker or caller, where transcripts live and which actions consume credits. |
| Azure AI services and Microsoft Foundry | M6-M8. Microsoft describes task APIs under Foundry Tools. Models sold by Azure have deployment-specific processing boundaries. Global and DataZone differ from ordinary geographic processing. The catalogue distinguishes token-based, provisioned and asynchronous batch options. | Compare a specialised API with a general model. Check the exact model, region, deployment type, quota, processing area, monitoring and stored state. Do not extend Azure-sold model terms to every marketplace offering. A provisioned option needs a utilisation case. |

A proposed internal search agent should first pass a negative test. Remove a user's document access, repeat through the published channel and inspect citations, logs and cached answers. A successful maker preview alone is insufficient.

## Google estate

| Surface | Documented at the snapshot | Decision and verification |
| --- | --- | --- |
| Gemini in Google Workspace | G1-G3. Administrators and content owners can constrain access. The plan comparison lists Gemini in Gmail for Starter and broader app coverage on higher tiers. History behaviour depends on the experience. G2 identifies beta-specific access conditions. | Check the exact edition, organisational unit and app. Separate the standalone Gemini app from an in-app panel. Verify history, exports, Vault coverage and deletion for each. Exclude beta-only behaviour from mandatory requirements. |
| Vertex AI generative services | G4-G8. The linked Vertex AI documentation currently uses Gemini platform terminology. Project IAM covers users and service accounts. Regional and global endpoints exist. The location page warns that an endpoint alone cannot guarantee residency. Search grounding has a documented retention exception. Evaluation tooling can compare models. Pricing varies by model, processing and cache use. | Identify the API and project on the order. Test with a narrow service account and enforce end-user document access separately. Review grounding, caching, logs, dataset location and evaluation availability individually. Reject a zero-retention proposal that relies on incompatible grounding. |

For a custom agent, draw the separate document connector, hosted model, tool executor and approval service. Require a demonstration of the selected agent runtime in the required region. The sources above do not confirm every agent feature in every location.

## OpenAI estate

| Surface | Documented at the snapshot | Decision and verification |
| --- | --- | --- |
| ChatGPT Enterprise | O1-O2. OpenAI describes enterprise single sign-on and workspace retention administration. Connected app availability depends on plan, region, role and interface. A connection may require individual authorisation. | Do not transfer Enterprise controls to a personal or Business account by assumption. Verify app scopes, sync storage, third-party processing, custom assistant sharing, offboarding and audit export. Price the proposed seats and any additional consumption separately. |
| OpenAI API | O3-O4. Default abuse-monitoring logs can contain customer content and are normally retained for up to 30 days with exceptions. Additional controls require eligibility. Application state varies by endpoint. Rates depend on model and usage. | Build an application boundary with project permissions, a tool allow-list and a human release step. Check each endpoint, storage flag, files, regional processing and eligibility in writing. A workspace retention policy does not answer an API question. |

For tool use, test whether a valid function proposal with an unauthorised object ID is refused by the host. An acceptable generated answer is insufficient evidence of correct authorisation.

## Anthropic estate

| Surface | Documented at the snapshot | Decision and verification |
| --- | --- | --- |
| Claude Enterprise | A1-A2. Anthropic advertises enterprise sign-on, role controls, audit logs and connectors. A1 labels Enterprise Frontier Safeguards beta for eligible platform customers. Commercial chat storage and deletion have their own rules. | A1 is a vendor product description. Ask for a demonstration of group removal, connector permissions and retention on the quoted Enterprise plan. Do not rely on a Team comparison or a beta safeguard. Clarify seat commitments and usage charges. |
| Claude API | A2-A5. The privacy page describes deletion of API inputs and outputs within 30 days with exceptions including files, agreements, policy and legal needs. The technical documentation distinguishes arrangements and geographic controls for inference and storage. Model and cache usage affect charges. | Confirm the direct provider or cloud contracting route. Check the feature-specific retention table, inference geography, workspace storage, tool execution location and failover. A contractual exception for one API path cannot be assumed for connectors or chat history. |

## Compare like with like

Workplace assistants suit existing human work if the source permissions and interface fit. A configured agent adds channel, connector and publishing decisions. A custom application can enforce a precise approval and recovery protocol but requires an engineering and operations owner. A conventional form or rule may meet the requirement with less ongoing risk.

For any route, keep a separate record of the identity making the call, the principal the source sees, the information a provider receives, the person who can override an answer and the service that can commit a change. Follow the [existing permission map](../guides/map-ai-tool-actions-and-permissions.md). Review the [acceptance plan](acceptance.md) before treating this research as complete.

## Custom agent release checks

Official documentation snapshot, 29 December 2026. The right column is a proposed acceptance test.

| Evidence at review date | Test before commitment |
| --- | --- |
| M9. Copilot Studio requires publication and supports multiple channels. Authentication and data policies can block channels. | Test the published revision as an ordinary member and a removed member on every intended channel. Verify an unpublished edit cannot change the live response. |
| G9. The Google managed runtime documentation describes agent identity and service accounts. | Capture the effective principal at each data source. Check the same agent in two projects cannot cross their document boundary. |
| O5. OpenAI documents workspace-dependent GPT permissions and retirement or migration conditions. | Confirm the named workspace still supports the proposed creation and publication path for the intended lifetime. Require an export and replacement plan. |
| A6. Claude Managed Agents is documented as beta and stateful. | Exclude it from a no-preview procurement. For a permitted experiment, map stored sessions and outputs independently of ordinary message retention. |
