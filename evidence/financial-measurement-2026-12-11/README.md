# Financial measurement evidence register

The public sources below inform the method. They do not set model inputs or provide forecasts for any worked case. Sources checked on 11 December 2026.

| Source and location | Supported point | Application and limit |
| --- | --- | --- |
| [HM Treasury, Magenta Book guidance on evaluating AI interventions](https://www.gov.uk/government/publications/the-magenta-book/guidance-on-the-impact-evaluation-of-ai-interventions-html), key challenges and opportunities | Establish a baseline or counterfactual, consider variation and unintended outcomes, and plan evaluation early. | Compare accepted output across routes and record alternative explanations. A model of matched volume does not establish causal impact. |
| [HM Treasury, Government Efficiency Framework](https://www.gov.uk/government/publications/the-government-efficiency-framework/the-government-efficiency-framework--2), cash and non-cash efficiencies | Cash-releasing savings and monetisable non-cash gains are distinct, and claims need defensible evidence. | Distinguish usable and redeployed capacity from avoided spending or contribution. Adapted to a local budget view rather than used as government reporting guidance. |
| [HM Treasury, Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), sensitivity analysis and switching values | Stress-test uncertain assumptions and find values at which the appraisal changes. Recognise opportunity costs. | The model reports a short-horizon cash threshold and an internal cost view. Neither is a discounted social appraisal. |
| [Brynjolfsson, Li and Raymond, Generative AI at Work](https://www.nber.org/system/files/working_papers/w31161/w31161.pdf), customer support field study, Figure 5 | The study measures resolutions per hour and shows differing effects by worker experience and skill in the studied setting. | Count accepted output and check variation across local cohorts. No reported effect size is used as an input. |

## Verification record

- [Frozen expectations](expectations.md) preceded execution. The three invented cases were then checked against a separate batch and cash ledger in the [test file](../../tools/financial-measurement/test_model.py). The check uses explicit counts and cash transactions rather than the model's per-unit calculation. Both were authored in this assignment. This is independent arithmetic, with no independent reviewer or human validation.
- The [first run](first-test.txt) retained one failed check. With zero upfront cost and negative operating cash in every month, the first implementation reported month zero as break-even. The corrected rule checks month-end balances and returns no payback for that case.
- The corrected run covers the ledgers, zero setup, adverse benefit assumptions, separate verified benefit and invalid inputs, including double allocation. The tested assumptions are fictional and provide no workplace, finance or usability evidence.
- The first repository documentation check flagged the missing guide row in the evidence matrix. The row was added before rerunning the check.
