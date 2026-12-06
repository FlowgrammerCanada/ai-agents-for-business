# Improvements after the first working version

Replace this suggested sequence with your priorities. Keep the mechanism, dependency and permission needed for each item. Do not silently build these during the guide.

## Version 1: Make daily use easier

1. Add CSV import with explicit field mapping, a dry-run preview and stable-ID duplicate protection, if not included today. Test on a copy first.
2. Add optional board view and saved filters after the table, saving and next-actions view work. Preserve keyboard stage controls.
3. Add a review summary generated from the local data: due actions, missing next steps and inactive deals. Start on demand. Scheduling requires an explicit request and a verified scheduler; a sleeping laptop cannot run a local job reliably without an appropriate wake mechanism.

## Version 2: Connect one useful source or destination

1. Connect Hot Lead Finder through a review queue or approved import. The user decides which signals become opportunities; preserve source links and stable source IDs, and apply the entry rule.
2. Draft a follow-up from the approved deal record. Show evidence used, uncertainty and a user-opened contact link. Sending remains a separate authorized action; do-not-contact preferences always apply.
3. If an existing CRM is needed, pick the source of truth and conflict rules before building one-way import or sync. Preview mappings and keep a recovery copy.

## Version 3: Support a team or better reporting

1. Replace local-only assumptions with authenticated shared storage, access controls, backups and conflict handling. Review privacy requirements before hosting; do not expose the single-user server publicly.
2. Add reporting from adequate history: define stage transitions, reporting cohorts and reopened-deal rules. Calibrate any probabilities using relevant data; do not inherit arbitrary percentages from a sample pipeline.
3. Add a delivery handoff after won if it solves a real problem. Keep sales status, billing status and delivery status distinct.
