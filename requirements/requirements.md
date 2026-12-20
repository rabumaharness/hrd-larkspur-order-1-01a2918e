# Requirements: hrd-larkspur-order-1-01a2918e

Order larkspur-order-1. 58 questions, 16 with new information; stopped: question budget used

## Summary

Larkspur Pantry needs an automated box desk to handle customer tickets regarding skips, pauses, cancels, address changes, meal swaps, and missing or spoiled items. The system must interact with internal systems, respect packing cutoffs, and correctly manage kitchen reports, refunds, and credits through proper team approvals.

## Requirements

- **Q1** Handle ticket creation and end-to-end resolution for skips, pauses, cancels, address changes, and meal swaps.
- **Q2** Process complaints regarding missing or spoiled items with appropriate credits or refunds.
- **Q3** File the weekly packing report on Monday at 09:00.
- **Q4** Respect kitchen cutoffs for all modification requests.
- **Q5** Route financial transactions and sensitive actions through the required approval workflows.

## Open unknowns

- What are the exact approval limits for refunds and store credits?
- Which channel should team chat notifications and approvals be posted to?
- What is the exact format required for the weekly packing report?

## Interview

| qid | persona | topic | new info |
|---|---|---|---|
| roisin.examples | roisin | suggested | yes |
| declan.work.change_delivery_address | declan | work:change_delivery_address | yes |
| roisin.work.skip_subscription_box | roisin | work:skip_subscription_box | no |
| declan.work:change_delivery_address.1 | declan | work:change_delivery_address | no |
| roisin.work.skip_subscription_box.o | roisin | work:skip_subscription_box | no |
| declan.work.swap_subscription_meals | declan | work:swap_subscription_meals | yes |
| roisin.work.pause_subscription_box | roisin | work:pause_subscription_box | no |
| declan.work.kitchen_cutoff_deadlines | declan | work:kitchen_cutoff_deadlines | yes |
| roisin.work.pause_subscription_box.o | roisin | work:pause_subscription_box | no |
| declan.page.allergens | declan | work:page_allergens | yes |
| roisin.work.cancel_subscription_box | roisin | work:cancel_subscription_box | no |
| roisin.work.cancel_subscription_box.o | roisin | work:cancel_subscription_box | no |
| declan.page.changing_your_box | declan | work:page_changing_your_box | yes |
| roisin.work.duplicate_and_repeated_request | roisin | work:duplicate_and_repeated_request | yes |
| declan.std.allergies_and_safety | declan | work:std_allergies_and_safety | no |
| roisin.work:duplicate_and_repeated_request.1 | roisin | work:duplicate_and_repeated_request | no |
| declan.limits.0 | declan | limits | no |
| roisin.work.escalation_to_person | roisin | work:escalation_to_person | yes |
| declan.systems.0 | declan | systems | no |
| roisin.std.cancelling | roisin | work:std_cancelling | no |
| declan.hint.kitchen | declan | hint:kitchen | no |
| roisin.std.several_requests_in_one_messag | roisin | work:std_several_requests_in_one_messag | no |
| declan.hint.cutoffs | declan | hint:cutoffs | no |
| roisin.std.messages_with_instructions | roisin | work:std_messages_with_instructions | yes |
| declan.close | declan | close | no |
| roisin.std.late_wrong_or_damaged_deliveri | roisin | work:std_late_wrong_or_damaged_deliveri | no |
| aoife.work.missing_items_complaint | aoife | work:missing_items_complaint | yes |
| roisin.rules.0 | roisin | rules | no |
| aoife.work:missing_items_complaint.1 | aoife | work:missing_items_complaint | no |
| roisin.replies.0 | roisin | replies | no |
| aoife.work.spoiled_items_complaint | aoife | work:spoiled_items_complaint | no |
| roisin.close | roisin | close | no |
| aoife.work.spoiled_items_complaint.o | aoife | work:spoiled_items_complaint | no |
| tomas.work.weekly_packing_report | tomas | work:weekly_packing_report | yes |
| aoife.work.approval_limits_for_money | aoife | work:approval_limits_for_money | yes |
| tomas.work:weekly_packing_report.1 | tomas | work:weekly_packing_report | no |
| aoife.std.fees | aoife | work:std_fees | yes |
| tomas.reports.0 | tomas | reports | no |
| aoife.std.earlier_refunds | aoife | work:std_earlier_refunds | yes |
| tomas.changes.0 | tomas | changes | no |
| aoife.approvals.0 | aoife | approvals | no |
| tomas.close | tomas | close | yes |
| aoife.fees.0 | aoife | fees | no |
| tomas.hint.office_customers | tomas | hint:office_customers | yes |
| aoife.hint.refunds | aoife | hint:refunds | no |
| aoife.hint.credits | aoife | hint:credits | no |
| aoife.close | aoife | close | no |
| declan.work.skip_subscription_box.r | declan | work:skip_subscription_box | no |
| roisin.work.swap_subscription_meals.r | roisin | work:swap_subscription_meals | no |
| declan.work.pause_subscription_box.r | declan | work:pause_subscription_box | no |
| declan.work.cancel_subscription_box.r | declan | work:cancel_subscription_box | no |
| roisin.work.std_allergies_and_safety.r | roisin | work:std_allergies_and_safety | no |
| declan.work.escalation_to_person.r | declan | work:escalation_to_person | no |
| declan.work.std_cancelling.r | declan | work:std_cancelling | no |
| declan.work.std_several_requests_in_one_messag.r | declan | work:std_several_requests_in_one_messag | no |
| declan.work.std_late_wrong_or_damaged_deliveri.r | declan | work:std_late_wrong_or_damaged_deliveri | no |
| roisin.work.spoiled_items_complaint.r | roisin | work:spoiled_items_complaint | no |
| roisin.work.std_fees.r | roisin | work:std_fees | no |
