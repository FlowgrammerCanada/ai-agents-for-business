# Handoff Instructions for the Generated Detector

This is a checklist for the builder. Replace it in the user's project with exact, tested instructions. The guide package itself does not contain a prebuilt live detector.

Record:

1. Where the project, business brief, signal rules, sources, state, reports, and test results live.
2. How to install any required runtime and start the detector, or invoke the native agent workflow.
3. How to configure a required secret without exposing its value.
4. The exact command or prompt for a normal scan, its caps, and expected output location.
5. How to review evidence, edit a draft, open a contact route, and mark reviewed/dismissed/contacted.
6. How to change the offer, geography, signals, and lookback without discarding history.
7. How to inspect failed runs and retry without losing checkpoints or repeating alerts.
8. How to pause/resume scheduled checks and where the next run is shown, if configured.
9. How to retain or remove evidence/state in accordance with the user's needs and source conditions.
10. What was tested, what remains manual, and any limits on source coverage.

## First run prompt to customize

```text
Run my Hot Lead Finder using business-brief.md, selected-signals.json,
and source-register.csv. Use the agreed collection limits. Preserve source
evidence and existing state. Report new or materially changed matches with
dates, reasons, source/contact links, and outreach drafts for my review.
Keep source failures and uncertain evidence visible. Do not send outreach.
```

Verify these instructions from the user's actual environment before calling the handoff complete.
