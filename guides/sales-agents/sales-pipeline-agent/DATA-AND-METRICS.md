# Data and simple totals

## Minimum record

Use stable IDs for deals and stages. One deal represents one possible purchase, not one person or company for all time. A lean local app may keep contact details on the deal rather than building a separate contact-management system.

| Fields | Rules |
| --- | --- |
| deal_id; title; offer; customer; contact | Stable identity; human-readable sale; contact details optional when unavailable |
| stage_id; status; stage_entered_at | Valid configured stage; open/won/lost/deferred; actual transition timestamp |
| owner; next_action; next_action_due | Owner always known for open/deferred; missing open action/date is a visible data-quality issue |
| amount; currency; value_basis | Amount may be unknown/null; never silently zero; basis might be one-off or monthly |
| source; evidence; notes | Provided by you or explicitly sourced; no invented events |
| created_at; updated_at; last_interaction_at | Separate general edits from meaningful sales interactions |
| expected_close_date; closed_date | Estimate optional and labelled; actual close date for won/lost |
| outcome_reason; outcome_evidence; deferred_review_date | State-dependent; preserve changes in history |
| do_not_contact; archived_at; revision | Respect preferences, recoverable archive and edit-conflict protection |

Add the few offer-specific fields required by approved stages, such as a proposal sent date, site visit date or trial end date. Reflect them consistently in forms, validation, imports and backups. Store contact methods only as needed. No passwords, payment-card data, health details or private identifiers are necessary for this tracker. Choose field lengths and import size limits, then validate consistently.

Maintain a separate append-only event history with event ID, deal ID, time, actor, event type and before/after or evidence. Corrections are new events; this small local history is useful context, not a tamper-proof compliance audit.

## Dates and activity

Store event timestamps with timezone information, preferably UTC. Store date-only action deadlines as `YYYY-MM-DD` and evaluate against the user's configured local date. Do not turn midnight UTC into the previous day's date for display.

For date-only deadlines, overdue means before today; due today is not overdue. Completing an action logs it and either sets the next one or leaves a visible missing-next-step issue. Rescheduling an action records the change.

Stage age measures time in the current stage. Inactivity measures time since the last meaningful interaction, or creation when none exists. Overdue measures a missed action date. These are distinct. A note typo correction changes `updated_at`, not the other clocks. An old opportunity with a future agreed follow-up can be inactive without being overdue.

A stage-specific inactivity warning is a review flag, not a lost status or a reason to violate contact preferences. State the configured threshold; disable it if unapproved. Pipedrive's documented inactivity behaviour illustrates why next-activity dates and last-updated timers should not be treated as the same thing. [Source](https://support.pipedrive.com/en/article/the-rotting-feature).

## Core dashboard definitions

Exclude archived and demo records by default. Label the view's filters and the as-of date.

| Display | Definition |
| --- | --- |
| Open deals | Count status=open |
| Open value | Sum known amounts for open deals, separately by currency AND value basis |
| Unknown value | Count open deals with amount=null; zero is a known value |
| Due today | Open deals whose nonempty next action has due date=today |
| Overdue | Open deals whose nonempty next action has due date before today |
| Missing next step | Open deals with no action or no due date |
| Deferred reviews due | Deferred deals with review date on/before today, shown separately |
| Won / lost | Counts for an explicitly selected closed-date period; do not mix with the open snapshot |

Do not add CAD to USD, or monthly fees to one-off project totals. Use decimal-safe arithmetic or currency-aware minor units, not floating-point rounding that loses cents. Unknown currency or basis prevents a subtotal until resolved.

Open value is unweighted possible deal value, not expected cash, recognized revenue or a promise. Won deal value is also not proof of payment. Skip probability-weighted forecasts and conversion charts in v0. If later requested, agree denominators, date cohorts, reopened-deal handling and probability calibration first. Never assign stage probabilities just to fill a chart.

The fictional fixture in [templates/fixtures.example.json](templates/fixtures.example.json) tests these definitions at a fixed date. It is not a forecast or customer dataset.
