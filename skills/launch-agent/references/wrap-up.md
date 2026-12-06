<!-- SPDX-License-Identifier: MIT -->

# Wrap-up — celebrate, show what they built, point at what's next

Close out the saved build using evidence. State whether it is working/tested, partially working, or planned/manual. Do not claim it runs unattended unless an approved trigger and delivery have been verified. Show what the user owns and the next useful improvement.

## 1. Read the state

- Read `./my-agent/`: `build-sheet.json`, `IDS.env`, `NEXT-DIRECTIONS.md`, `outcome.md`, `evals/`, `agent-overview.html`. If no `my-agent/` folder, say so and point them at `/launch-agent`.
- Check for live sessions: are any still running? If so, ask: wait or wrap with what's done.
- Nothing launched yet → wrap the plan only; status is "○ Planned."

## 2. Produce the wrap-up

1. **Report the result.** Name the build, its actual execution status and what the user can use today.

2. **Overview page.** Regenerate `agent-overview.html` with live status, run log, eval verdicts, schedule with next run times. **Open it in their browser** — it's the closing artifact.

3. **"Here's what you built"** — primitives recap table, one row per primitive that exists:
   - Emoji · what it is (one plain sentence) · what it's set to · ID/reference · which card on the page shows it
   - Muted rows for primitives deliberately not used → "see NEXT-DIRECTIONS"
   - Run log table: run · rubric version · verdict · one-line note

4. **"Here's what's next"** — 1–2 extensions from the v1/v2 plan that matter most for this use case, pitched concretely:
   - What it does for them, what it takes, how small the change is
   - Standard candidates: delivery integration (email/Slack, approval-gated), memory store for recurring runs, wire a mocked integration for real, generated dashboard/interface

5. **Hygiene sweep — quiet by default:**
   - Preserve test evidence; ask before archiving or deleting sessions
   - Check schedule kickoff for literal dates (should use relative: "today", "last 14 days")
   - Verify secrets never touched chat
   - Save a passed run as `evals/case-01/expected.md` if no golden case yet
   - Make only safe, in-scope corrections. Ask before changing schedules, external systems, access or retained data.

6. **Last words** — one short line: everything lives in their workspace, `LAUNCH.md` recreates it anywhere, they can rerun `/wrap-up` anytime.

## Notes

- Idempotent: running again refreshes the page and tables.
- Don't re-litigate design decisions — this skill reports and suggests; changes go through `/launch-agent`.
