# Designing stages that fit the sale

## A stage needs a meaning

For every proposed stage, write a stable ID, display name, entry evidence, exit condition, required fields and a usual next action. Required fields should appear when useful; do not make someone know the final price on the first enquiry.

The following are original guide examples, not mandatory sales methods:

| Sales motion | Possible open-stage names | Possible won rule to confirm |
| --- | --- | --- |
| Consulting project | Enquiry received; Fit confirmed; Scope agreed; Proposal delivered | Agreement signed |
| Home service | Enquiry received; Site visit booked; Quote delivered | Quote accepted and required deposit received |
| Software sold with a trial | Need confirmed; Evaluation agreed; Trial underway; Commercial review | Subscription or contract activated under agreed terms |
| Simple custom order | Request received; Details confirmed; Price delivered | Order accepted under the seller's agreed payment terms |

Use stages for meaningful distinctions in how the sale is managed. “Hot,” “working on it” and “probably closing” have no consistent entry evidence. “Email sent” may be an activity; “Proposal delivered” can be a stage when delivering that proposal is a real milestone in this business.

The builder should not create a separate pipeline for each product if they all sell the same way. HubSpot's guidance similarly distinguishes different processes from different brands using the same stages. [Source](https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines).

## Status is separate from stage

| Status | Meaning and required action |
| --- | --- |
| Open | Actively pursued; owner and next action/date, or a visible missing-next-step warning |
| Won | Your won rule is satisfied; record evidence and closed date |
| Lost | Opportunity ended without a sale; record closed date and a reason, allowing “unknown” with a note |
| Deferred | Not active now; record reason, review date and owner; exclude from active pipeline totals |

Retain the last open stage for context when closing or deferring. Display closed and deferred views separately. Do not automatically mark a deal lost because a date passed.

A due follow-up does not authorize contacting someone against their preferences. A do-not-contact record must be clearly marked and must not suggest an outbound action. A review or administrative action may still be appropriate.

## Movement and correction

- Moving forward requires the destination's evidence and required fields. Blocking validation explains what is missing; it never fabricates it.
- An early sale can skip stages when the won rule is met. Record the reason and evidence; do not fake intermediate conversations.
- Moving backward or reopening a closed deal is possible with a reason and history. Reopening clears the current closed date and outcome fields while retaining the old close event in history; set a fresh next action.
- Stage labels can change without changing their stable IDs. Block removal of a stage used by records until an explicit migration is previewed and approved.
- Stage/status changes and the associated history write succeed together or both fail. A cosmetic edit does not reset the stage entry date or last meaningful interaction.

## Worked stage definition

Fictional consulting example: `proposal_delivered` means the customer has received a specific proposal for the discussed project. Required evidence: sent date and a note identifying the proposal. Required fields: proposed amount/currency/basis, owner and next action/date, unless a visible no-contact exception applies. Exit: signed agreement, a documented decline, or an agreed deferral. A draft proposal sitting on the seller's laptop does not qualify.

Make the rule match your business. Do not copy this definition if proposals are irrelevant.
