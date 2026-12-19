# Requirements: hrd-larkspur-order-1-01a28dac

Order larkspur-order-1. 25 questions, 10 with new information

## Summary

Larkspur Pantry needs an automated box desk to handle customer tickets regarding skips, pauses, cancels, address changes, meal swaps, and complaints about missing or spoiled items. The system must integrate with their helpdesk, subscription, payment, and kitchen tools while enforcing proper approvals and filing scheduled packing reports. We must consult the team to clarify operational limits, error handling, and reporting workflows.

## Requirements

- **Q1** Handle incoming ticket.created events for customer requests end-to-end via helpdesk tools.
- **Q2** Process subscription modifications including skips, pauses, cancellations, and meal swaps using subscription tools.
- **Q3** Update delivery addresses for orders prior to cutoff times.
- **Q4** Process complaints for missing or spoiled items by issuing store credits or refunds with necessary approvals.
- **Q5** File the weekly packing report to the kitchen every Monday at 09:00.
- **Q6** Incorporate webhook listeners for approval decisions and refund settlements.

## Open unknowns

- What are the specific approval limits and thresholds for refunds and credits?
- Which team member is responsible for approving subscription cancellations and pauses?
- Where should the weekly packing report content be sourced from and who receives it?
- How should duplicate or merged tickets be handled by the automation?
- What are the exact cutoff times for order changes per delivery day?

## Interview

| qid | persona | topic | new info |
|---|---|---|---|
| declan.limits.0 | declan | limits | yes |
| roisin.rules.0 | roisin | rules | yes |
| declan.systems.0 | declan | systems | yes |
| roisin.rules.1 | roisin | rules | yes |
| declan.systems.1 | declan | systems | no |
| roisin.rules.2 | roisin | rules | no |
| declan.reports.0 | declan | reports | yes |
| roisin.replies.0 | roisin | replies | no |
| declan.reports.1 | declan | reports | no |
| roisin.exceptions.0 | roisin | exceptions | no |
| declan.close | declan | close | no |
| roisin.handoff.0 | roisin | handoff | no |
| aoife.fees.0 | aoife | fees | yes |
| roisin.close | roisin | close | no |
| aoife.money_flow.0 | aoife | money_flow | yes |
| tomas.changes.0 | tomas | changes | yes |
| aoife.money_flow.1 | aoife | money_flow | no |
| tomas.changes.1 | tomas | changes | yes |
| aoife.approvals.0 | aoife | approvals | yes |
| tomas.changes.2 | tomas | changes | no |
| aoife.approvals.1 | aoife | approvals | no |
| tomas.retries.0 | tomas | retries | no |
| aoife.close | aoife | close | no |
| tomas.errors.0 | tomas | errors | no |
| tomas.close | tomas | close | no |
