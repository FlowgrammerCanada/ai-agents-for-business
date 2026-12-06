# Use this guide with /launch-agent

The skill manages how you build. This guide defines what a useful Sales Pipeline Builder must do.

Read the installed skill and its required references. Do not install an unrelated skill just because its name is similar. If the skill is missing, use the setup prompt and use the launch-agent folder included with this guide. Do not claim it ran when it did not.

| Skill phase | Sales Pipeline Builder work |
| --- | --- |
| Interview and plan | Understand the offer and a real sale; agree stage definitions, next actions, local storage and success tests |
| Stage and launch | Open the overview after approval; build the local tracker and its saved data path |
| Grade and iterate | Test real deal updates, due dates, restart, backup/restore and safeguards |
| Run without you | Provide the tested on-demand launcher and daily routine; no recurring job by default |
| Wrap-up | Update the overview, pass/fail evidence, handoff and numbered improvements |

## One source of truth

Keep `build-sheet.json` as the source for business and build decisions. Add the approved pipeline configuration there or reference its generated projection. Customer deal records live in the tracker's data store, not in the build sheet.

Use the skill's working folder inside a permanent project location. Do not put the only copy in a chat attachment, cache, temporary folder or disposable worktree. Reuse an existing approved project if appropriate.

Retain the skill's `agent.md`, `outcome.md`, `first_prompt.txt`, `evals/`, `agent-overview.html`, `NEXT-DIRECTIONS.md`, `LAUNCH.md` and configuration-reference files. Add the tracker source, dependencies/lockfile if relevant, tests, stage configuration and launcher. Keep private data and backups out of shared source-control commits.

`agent.md` describes the builder or optional on-demand pipeline assistant: approved scope, stage rules, no invented facts, no outreach or status changes without the user's instruction. Do not introduce a permanent autonomous agent simply to operate a table.

## Adaptation without duplication

The original skill targets OpenClaw. Use its verified available mechanisms in your environment. If another environment cannot execute that skill, state the limitation and ask whether to use this guide's interview/build/test process manually. Label that route honestly; do not present a pasted prompt as an installed skill.

You have chosen a local tracker. Confirm the local output and access needs; do not re-open a broad integration menu unless their answer requires it. Additional delivery channels are separate scope, not prerequisites.

No tracker-specific credentials should be necessary for the default local build. Existing AI account access may be needed to build it. Never paste secrets into this guide or their customer data file.
