# Frozen financial model challenges

These are invented acceptance checks. They were set before the implementation was run.

- Alderfen replaces 100 of 200 accepted monthly jobs with assisted work. Manual effort is 30 minutes per accepted job. Assisted effort is 12 minutes per attempt, with 80% accepted. Expect 25 hours released, 20 usable, 8 redeployed and 12 tied to avoidable cover at GBP 25 per hour. Expect GBP 300 forecast benefit, GBP 150 recurring cash cost and GBP 300 upfront cash cost. Cash payback is month 2 over a three-month horizon. An unverified forecast produces zero verified benefit.
- If Alderfen uses the same hours for service backlog and has no removable cover, time and usable capacity stay positive, with zero financial benefit and no payback.
- If Alderfen's assisted effort rises to 28 minutes per attempt at 80% acceptance, assisted work takes 35 minutes per accepted job. Expect an 8 1/3 hour workload increase and no usable capacity. Remove the now unsupported capacity allocations and test a cash cost increase.
- Reject a plan that allocates the same usable hours twice. Reject zero acceptance, impossible adoption, non-finite inputs, negative costs, and a verified benefit without an evidence reference. Equal cash costs and benefits give a zero net result and count as reaching cash break-even.
