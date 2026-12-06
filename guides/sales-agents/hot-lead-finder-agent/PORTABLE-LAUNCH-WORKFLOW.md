# Portable Launch Workflow

This file carries the guided build behavior needed for this guide. It is not an OpenClaw installation or a copy of a platform-specific `launch-agent` skill.

If the user already has `launch-agent`, use it with this build guide. Preserve the user's environment and its permissions. Where platform conventions differ, translate the behavior into supported native instructions or actions.

## Guided sequence

1. Read the build guide and package references.
2. Ask about the business in small question groups. Maintain `business-brief.md`.
3. Research candidate sources and signals. Show evidence and practical options.
4. Let the user select the flags. Define the first-version outcome.
5. Show the short build brief, including any new service, spending, or external destination.
6. Implement in the existing environment. Save the configuration and evidence.
7. Run, grade against `outcome.md`, and fix failures. After three failed iterations, explain the blocker.
8. Complete the run instructions and show the result. Verify scheduling and notification separately if enabled.

Maintain a `build-sheet.json` with the offer, ICP, selected signals, sources, runtime, outputs, run limits, permissions, and acceptance status. It is the shared record of decisions. Update it when the user changes a decision; do not make them repeat context.

## Capability check

| Capability | If available | If absent |
|---|---|---|
| Skill installation | Use existing `launch-agent` or the builder's supported instructions format | Attach this workflow and the guide as project/chat instructions |
| Live browsing/source access | Research and verify sources | Ask for source pages/exports or move that step to an available browsing tool; mark sources unverified until inspected |
| Code execution and files | Build and run a local detector or native equivalent | Produce a runnable project for a capable environment, or a labelled manual scan workflow |
| Persistent state | Save seen-event and review history | Require a user-retained state file between manual runs; disclose that unattended deduplication is unavailable |
| Background scheduling | Configure after a successful manual run and confirm the next run | Deliver on-demand operation with clear instructions; do not promise alerts while chat is closed |
| Notifications | Send a test alert to the user's chosen destination when authorized | Use the local report and show how to review it |

Avoid assuming that ChatGPT, Cursor, v0, Grok, OpenClaw, or any other product exposes the same capabilities in every account. Check the actual setup.

## Credentials and external actions

Ask for credentials only when a chosen source or destination needs them. Use supported secret storage and never request a key in chat. User approval of a business idea does not authorize buying a subscription or sending outreach. Retain the source and channel constraints in the generated detector.
