# Platform interview preparation

Use these as reasoning exercises. All product references use the [official register dated 29 December 2026](sources.md). None describes a personal deployment.

1. **Why might an assistant reveal too much while respecting permissions?** The underlying group may already grant excessive access. Check source permissions before and after removal, including cached answers and connected apps. See M1, G1 and O2.
2. **When would you choose Studio over a workplace assistant?** When a configured workflow and supported channel meet a specific requirement. Validate effective identity, connector policy, publication and consumption. M3-M5 and M9. Retain ordinary search if it already works.
3. **Would a regional endpoint settle a residency requirement?** Ask separately about storage, inference, optional tools, failover, logs and the signed terms. G6 explicitly warns about endpoint assumptions. M7 and A4 distinguish geographic controls.
4. **Does an Enterprise subscription settle API retention?** No. Map the contracted service and endpoint, then inspect files, sessions, monitoring, feedback and deletion exceptions. Compare O1 with O3 and A2 with A3.
5. **How do you compare a seat with token pricing?** Use the same accepted volume. Include unused seats, credits, retries, review, support and peak demand. Compare the [worked cost cases](decisions.md). M5, G8, O4 and A5 describe different meters.
6. **Can a preview be a mandatory production dependency?** Only if the organisation permits that risk and the required support and exit conditions are documented. Salt Lantern forbids it. Recheck the release state rather than relying on a feature demonstration. See A6 and G2.
7. **What would a platform evaluation miss?** A managed evaluation may compare responses without testing the published channel, revoked permissions or downstream effects. Use the same inputs, inspect actual effects and require a human decision before expansion. See G7 and the [worksheet](selection.md).
8. **What should survive a supplier change?** Retain approved prompts, schemas, synthetic cases, source references, decision history and an export test. Revalidate every connection. A working model replacement does not establish equivalent governance.
