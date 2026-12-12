# Own and Sustain AI Adoption Across Teams

**Start here:** Pick one workflow where use is lower than expected. Ask its manager and a person doing the work to describe the last ordinary case and the last exception. Record what prevented appropriate use in the [ownership record](../worksheets/ai-adoption-ownership.md).

Use the [team diagnostic](diagnose-why-team-ai-adoption-is-not-working.md) to distinguish barriers. The [access guide](the-gap-between-ai-access-and-actual-use.md) explains why provision, reported use and evidence of useful work differ. The [stalled-project guide](why-ai-projects-stall-after-the-demo-works.md) helps investigate the move from demonstration to routine work. This guide turns those findings into named responsibilities, interventions and follow-up.

## Put decisions with people who can make them

| Structure | When it can fit | What to watch |
| --- | --- | --- |
| Central ownership | Teams share one workflow, infrastructure or narrow approval boundary. A central team can run a common service and support it consistently. | A distant queue may overlook local exceptions. Name a local contact with authority to stop unsafe use. |
| Delegated ownership | Teams' work differs and competent local owners can operate within agreed controls. | Teams may duplicate tools or apply controls differently. Keep a shared inventory, common minimum rules and an escalation route. |
| Shared ownership | Several workflows share a platform but have different outcomes, review needs and working patterns. | Joint meetings can obscure who decides. Assign a single accountable role to each decision and agree a handoff and response time. |

The sponsor owns the business objective and resource trade-offs. Ask them to protect manager and reviewer time, settle conflicts and decide what stops. The workflow owner sets accepted quality, owns errors and chooses the fallback. Technical owners operate the service, manage versions and access, and own incident response and rollback. Name who can approve each data, tool and action boundary. Sponsorship, a licence and a champion role do not confer that authority.

Name the person who can pause use and the person who can authorise restart for each workflow. Keep the fallback in place until the restart decision is recorded. The restart owner checks evidence that the cause of the pause has been addressed, that named reviewers and deputies can cover the proposed shifts, and that the relevant data, tool and action permissions still apply. After a technical change, include the technical owner's findings and a fresh check of ordinary and difficult cases. If a permission or other condition remains unresolved, keep the affected route paused. Record the decision, evidence, date and scope, then tell the people doing and reviewing the work.

## Remove the barrier in the work

Listen to employees from different shifts and access needs. Ask them to show an ordinary case, an exception and a case where they chose the manual route. Offer a way to raise problems without individual usage scoring. Managers should schedule practice and review cover in the actual rota. Use [role-based practice](build-role-based-ai-capability.md) when observation shows a capability gap. Repeat on a different case and inspect what people catch without prompting.

Where the workflow has no useful AI step, retain or improve the conventional route. Where use is blocked by missing permission or review coverage, resolve the boundary or keep the fallback. Where the tool does not fit, compare against the existing process before promoting it. Record one intervention per suspected cause in the [intervention plan](../worksheets/ai-adoption-intervention-plan.md).

Tell each affected team why the change is being considered, what work and information it covers, what remains optional, how to recognise an exception, and whom to contact for help or to stop. Send the same boundary to shift leads and reviewers. At the next review, show what staff reported, what was changed and which decisions remain open.

## Check use and value after launch activity fades

Keep three measures separate:

- **Reach:** People eligible, with access and with support available, by relevant team or shift.
- **Appropriate use:** Eligible cases sampled and cases that followed the agreed route, including source checks and manual handling when appropriate. Show counts for AI-assisted and manual cases and reasons for exclusions. Track repeated use in ordinary periods where AI is suitable. A login cannot show whether a case followed the route.
- **Outcomes and burden:** Accepted quality, exceptions, whole-job time and support effort compared over similar workloads. Use the [whole-task measurement guide](how-to-tell-whether-ai-actually-helped.md).

Agree a sampling window and source before the intervention. Report missing cases and avoid publishing small groups that expose individuals. Recheck during a later ordinary period and after changes in staffing, tool version or workflow. Keep the route if quality, permission and effort still support it. Narrow, pause or retire it when review fails, benefit disappears or the process changes. Keep a named owner for support and a date for the next decision. Use the [post-launch decision record](../worksheets/ai-post-launch-review.md) to document the decision and track handover and closure.

## Evidence and its limits

- DSIT's 2025 survey, published in 2026, interviewed 3,500 UK businesses. A lack of identified need and limited skills were commonly reported barriers. Respondents had technology oversight, and the survey could not measure shadow adoption. This supports asking about several barriers. It does not identify the cause in a specific team. [Original report, sections 1, 4 and 8](https://www.gov.uk/government/publications/ai-adoption-research/ai-adoption-research)
- Dillon and colleagues randomly offered an integrated assistant to knowledge workers across 66 firms, studying 7,137 workers. This was an experiment about access and work patterns in firms that partnered with Microsoft. It did not randomise central versus local ownership. Use it to motivate measuring actual work after provision. [Original working paper](https://www.nber.org/system/files/working_papers/w33795/w33795.pdf)
- Brynjolfsson, Li and Raymond's customer support study found about 15% more issues resolved per hour on average after access to assistance, with substantial variation across workers. That outcome belongs to the studied workflow. It neither supplies a local target nor demonstrates that training or a champion network caused the gain. [Published paper](https://doi.org/10.1093/qje/qjae044)
- OpenAI's Enterprise AI report recommends executive sponsorship and combines central governance with local champions. Treat these as vendor recommendations informed by selected examples, without comparative evidence that the structure causes better outcomes. The ownership choices above are practical judgement. [Vendor report](https://openai.com/business/guides-and-resources/the-state-of-enterprise-ai-2025-report/)

See the [fictional Ternwick example](../examples/ternwick-adoption-ownership-example.md) and [walkthrough evidence](../evidence/adoption-ownership-2026-12-03/README.md).
