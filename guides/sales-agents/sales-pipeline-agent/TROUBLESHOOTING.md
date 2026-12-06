# If the build gets stuck

| Problem | What to do |
| --- | --- |
| The stages do not fit | Walk through a real sale again; replace irrelevant milestones before adding more fields |
| Too many stages | Merge distinctions that do not change evidence or next action; tasks can remain on the deal |
| Every prospect appears as an open deal | Reapply the approved opportunity-entry rule; preview any reclassification, do not delete records |
| The builder keeps asking CRM questions | Return to what is sold, what happened with one buyer and what follow-up is needed |
| Data disappears after refresh/restart | Treat as a failed build; inspect actual storage, save errors and data path; do not call browser-only storage a durable backup |
| Data appears in another browser but not this one | Verify both launches point to the same local data store and server; don't create a second silent database |
| Today looks like yesterday | Check timezone/date-only handling; never fix by hardcoding today's date |
| Pipeline value looks too large | Check closed/deferred/demo/archive exclusions, duplicate deal IDs, currency and monthly versus one-off amounts |
| A note edit makes an old deal look fresh | Separate updated time, meaningful interaction time and stage-entry time |
| Import makes duplicates | Stop; restore test copy if needed; inspect IDs and import identity; never merge all same-company rows |
| Backup exists but cannot restore | Fail the backup criterion; verify schema, configuration and history contents; preserve the original database |
| The app will not reopen | Test the documented launcher and runtime prerequisites; report the actual error, not a guessed command |
| You need phone/team access | Explain the local-only limit; agree a later shared system with authentication and conflict handling |
| Time is nearly over | Defer charts, board polish, CSV import and AI suggestions; keep save, follow-up, restart and backup tests |

If `/launch-agent` is missing, use [the setup prompt](prompts/01-setup-launch-agent.txt). A missing capability is a limitation to resolve or disclose, not permission to claim an installation or test passed.
