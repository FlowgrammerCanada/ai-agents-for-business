# Platform adapters for the shared team

Documentation review: October 2, 2026. Setup guidance is not a runtime pass. Rehearse each route in the intended product/account; keep existing agents and records. Use only the adapter for the current platform. Platform setup may add scoped role/profile entries, but never replace global defaults or unrelated configuration.

## Common setup

Keep one project-contained business-team package: operating rules, business brief, three role methods, and persistent task/result/activity records. Create small native entry files that load those instructions. Do not run Peter's global installer or assume symlinks distribute files across machines.

The user supplies BUILD-GUIDE once with ONE-PROMPT. It includes the rules, methods, contracts, and adapters. The builder materializes the package; the user does not find and paste separate skills.

Map each installed role to its canonical method. Confirm every child receives the rules, method, business/task context, shared record paths, and write access. Use imports/preloads only where they actually load the instructions; otherwise embed them. Refresh generated entry files from the source, rather than editing divergent copies.

## Cursor

- Rules: project AGENTS.md or scoped .cursor/rules.
- Methods: project .agents/skills or .cursor/skills. Keep one canonical method source.
- Named roles: .cursor/agents/<name>.md with YAML name and description followed by complete instructions.
- Skill discovery or menu visibility is not a launch. Use exact names and the guide's wait/retry sequence.
- Verify Chief of Staff can itself start Market Research and both processes can write the shared records. Parent-chat research cannot replace that test.
- Use Agent mode with the Task tool available. Keep the tree top-level builder → Chief → Research; do not launch that chain inside an Agent Builder subagent. Cursor supports a bounded nesting tree, and another wrapper can exceed it. Do not change hooks or permissions blindly when a call is denied.

Sources: [rules](https://prod.cursor.com/docs/rules), [skills](https://prod.cursor.com/docs/skills), [subagents](https://prod.cursor.com/docs/subagents).

## Claude Code

- Rules: project CLAUDE.md can import project AGENTS.md using @AGENTS.md.
- Methods: .claude/skills or the supported shared skill location. Named specialists: .claude/agents/<name>.md with name, description, and instructions.
- Use supported skill preload/import or embed full methods. Verify what each child receives.
- Check effective Agent/delegation permissions and nesting limits in the installed version. Current documentation supports bounded nested calls, but defaults differ across releases. Keep the tree builder → Chief → Research and ensure Chief has the Agent tool; a restrictive tools list that omits it breaks orchestration.
- If this installation cannot delegate from a child, use its supported named-main-session route: start `claude --agent chief-of-staff` in the same project, then give that named Chief the saved task. The builder should start it where supported; otherwise supply the exact one-time launch action and resume instructions. This is the configured Chief process, not the builder role-playing it. Verify the active name and actual named Research invocation. Keep existing settings intact; do not require experimental agent teams or a global installer.
- Do not assume these Claude Code mechanisms apply to Claude Cowork.

Sources: [memory/imports](https://code.claude.com/docs/en/memory), [subagents](https://code.claude.com/docs/en/sub-agents).

## Codex local: desktop, CLI, or IDE

- Rules: project AGENTS.md. Methods: .agents/skills/<skill-name>/SKILL.md.
- Named custom agents: .codex/agents/<name>.toml. Required fields: name, description, developer_instructions. This is TOML, not Cursor/Claude Markdown frontmatter.
- Give each role its full method, rules, and record-access instructions through developer_instructions or a verified loading mechanism. Omit model overrides unless the owner requests them.
- Use supported native spawning, waiting, returns, and follow-up. Explicitly request the core Chief → Research delegation and verify named nested delegation/tools in this environment. Do not add another Agent Builder wrapper or change global concurrency/model settings to force a pass.
- Keep sandbox/approvals intact. Built-in worker/explorer agents cannot silently replace this pilot's named roles.

Sources: [AGENTS.md](https://developers.openai.com/codex/guides/agents-md), [skills](https://learn.chatgpt.com/docs/build-skills), [custom subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents).

## ChatGPT and hosted Work

Do not equate hosted ChatGPT with local Codex. Local AGENTS.md files, symlinks, and .codex/agents configurations are not automatically installed in a hosted conversation.

Provide the self-contained guide and business context through supported project files/instructions or available capability packages. Probe this account's native delegation and persistence tools. Eligible hosted Work environments support subagents, but that does not establish support for local custom-role configuration or named nested launches.

Attempt the strict named-process proof only where supported. If persistent named roles, nested launches, or shared writes are unavailable, label that step blocked and any alternative assisted. Do not invent a native facility or expect hosted ChatGPT to read a local folder.

Sources: [skills/distribution](https://learn.chatgpt.com/docs/build-skills), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## Grok Bot

- Use the self-contained `platforms/GROK-BOT-GUIDE.md` and its one-message kickoff. Create or improve named Bots for Agent Builder, Chief of Staff, and Market Research; add the other three roles only when useful. This guide supplies the business-specific methods and Team HQ contract.
- Put lasting role ownership and boundaries in each Bot's profile description; give task-specific questions in chat. The Bots on one account share a cloud computer, files, browser sessions, and logins, but keep separate conversations and context. Use a shared Team HQ location, not assumed shared memory.
- Chief of Staff can message Market Research directly or use a group when the handoff should be visible. Require the specialist to write its own result/activity, then have Chief of Staff review and log its own action. A group message alone is not the durable result.
- Save a successful method as a Grok Bot skill only after the one-time test. Routines are optional later; no routine is required to build the team.
- Use current Grok Bot documentation for setup behavior. Do not assume each Bot has its own virtual machine.

Sources: [Bots](https://docs.x.ai/grok-bot/bots), [collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration), [shared computer](https://docs.x.ai/grok-bot/computers), [skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations).

## ChatGPT Dots

- Use the self-contained `platforms/DOTS-GUIDE.md` and its one-message kickoff. At launch one Dot is available per eligible user; do not promise a six-Dot roster. Give that Dot the founder-facing Chief of Staff job and the methods for other roles.
- A Dot can do a bounded specialist task itself. If this account has local computer access, it can also create Work or Codex tasks. Distinguish those child tasks from persistent named agents; only claim a named-agent handoff when an actual named child ran and its identity and output are visible.
- Keep Team HQ in an accessible persistent location. The Dot's memory or activity list is helpful context, not a replacement for the task/result/activity source of truth or the owner-facing Control Center.
- If the Dot cannot reach the session files, attach the self-contained guide in the Dot chat. If it cannot create a separate specialist task or share the records, complete an honest Dot-only assisted run, label the native-team proof unavailable, and do not fabricate another agent's activity.
- Availability and computer permissions depend on account rollout and workspace settings; the guide tests what is present instead of sending the user into account setup detours.

Sources: [getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [workspace controls](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces).

## Claude Cowork

Use the granted working folder and supported instructions/tools. Check actual named-role creation, delegation, persistence, and child-written activity. Do not assume .claude/agents discovery or Claude Code's nested Agent calls apply. Keep the shared playbook, but do not claim a native-team pass without the evidence.

## OpenClaw

Use the self-contained `platforms/OPENCLAW-GUIDE.md` and its one-message kickoff. Keep operating rules and methods in the business workspace. Workspace AGENTS.md supplies instructions; use supported workspace/shared skill locations. Never substitute personal paths.

Inspect existing configured roles and native delegation tools before changing anything. Configure named roles only through this installation's supported mechanism and approved scope. Confirm each role receives the context and can access the same records; separate agent workspaces are not automatically a shared writable folder.

Verify actual named launches/returns and permissions. An anonymous subagent is not the named Market Research role. Shared skills are not automatic task pickup or cross-machine synchronization. Use a verified native workboard as Control Center if it meets the record/activity contract; otherwise build a small visible interface.

Sources: [multi-agent routing](https://docs.openclaw.ai/concepts/multi-agent), [subagents](https://docs.openclaw.ai/tools/subagents), [workspace](https://docs.openclaw.ai/concepts/agent-workspace), [skills](https://docs.openclaw.ai/tools/skills).

## Hermes Agent

Use the self-contained `platforms/HERMES-GUIDE.md` and its one-message kickoff. Named Bots are profiles with separate memory, skills, credentials, and chats. Bot Chat can message another Bot; a generic `delegate_task` child is not the named specialist. Hermes Kanban is the preferred Team HQ: a durable cross-profile task board with named assignees, comments, runs, and a dashboard. It needs an active gateway/dispatcher for ready tasks to execute. Use the native dashboard when it shows the required state, result, and actor activity.

Sources: [Bot Mode](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode), [Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban), [delegation](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation).

## Paperclip

Use the self-contained `platforms/PAPERCLIP-GUIDE.md` and its one-message kickoff. In a new company, Paperclip requires a CEO first; that CEO is the session Chief of Staff. Add Agent Builder and Market Research as working subordinates with configured adapters. Paperclip's issue, dashboard, agent runs, comments, and Activity Log are Team HQ; do not build a second app or forge activity. Check adapter, budget, heartbeat, and approval state. Wait for the owner's decision on strategy or hire approvals. Grade the actual CEO assignment, Research run/result, and CEO review.

Sources: [company](https://docs.paperclip.ing/guides/getting-started/your-first-company/), [agents](https://docs.paperclip.ing/guides/org/agents/), [dashboard](https://docs.paperclip.ing/guides/day-to-day/dashboard/), [issues and checkout](https://docs.paperclip.ing/guides/day-to-day/issues/), [activity](https://docs.paperclip.ing/guides/day-to-day/activity-log/), [skills](https://docs.paperclip.ing/guides/org/skills/).

## Mixed platforms

This guide makes methods and records portable; it is not a message bus. A connected tracker needs demonstrated read/write access from every platform. A prepared handoff never logs another agent's work or counts as native dispatch. Build no cross-platform messaging service for this pilot.
