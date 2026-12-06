# Choose the Runtime Route

Check your actual application, installed version, tools and account access. Read current official documentation before issuing configuration commands. This guide intentionally does not contain universal commands that claim to work in every version.

## The route check

For the chosen route, record the following in `capability-checks.md`:

- Discovery method and stable identity for each permitted agent.
- Whether the target is an existing peer, a reusable role launched per task, or a new specialist.
- Native call schema and the actual accepted parameters, without secret values.
- Completion, status, cancellation and recovery methods.
- Effective file/tool permissions and any shared browser or credential context.
- Supported concurrency, turn, deadline and budget controls, with known gaps.
- A harmless request, returned agent response, native ID and observed result.

Suggested smoke-test task: "Return your assigned role, this task ID, the output type you can provide and any missing access. Do not change files or contact anyone." Treat the response as a capability claim until a real task proves it; use runtime metadata for identity.

## OpenClaw

Use native subagents for bounded child work and the supported session messaging route for an existing same-Gateway peer. Inspect the allowed agent list and effective tool policy. Match completion handling to the chosen mode: some runs announce, while others require collection. Acceptance is not completion. [Subagents](https://docs.openclaw.ai/tools/subagents) · [Session tools](https://docs.openclaw.ai/concepts/session-tool)

For supported external coding tools, ACP is an optional adapter. Its host execution uses the external tool's own permissions rather than inheriting OpenClaw sandbox protection. Validate the backend and host boundary before use. Do not auto-upgrade or relax permissions to fix a failed demonstration. [ACP agents](https://docs.openclaw.ai/tools/acp-agents)

Record the real version and channel. "OpenClaw 2.0" is not an established version target in this guide. Use the release page to resolve an actual requested upgrade. [Releases](https://github.com/openclaw/openclaw/releases)

## Hermes Agent

Use scoped delegation for temporary workers, or a Kanban board with named assignees and dependencies when the job needs persistent coordination. Pick one for the first workflow. Verify task assignment, dispatch, review and restart behaviour in the installed version. Shared working directories need writer ownership even when conversations are separate. [Delegation](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation) · [Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban)

## OpenAI: ChatGPT Work, Codex or a custom API application

Check which surface the user has. Eligible ChatGPT Work and Codex environments expose subagents with different execution and permission contexts. Use the native mechanism that exists; do not assume an ordinary chat can launch background peers. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

For an existing API application, the Agents SDK supports manager-owned delegation and control handoffs. Keep these ownership choices explicit. Tool approvals and guardrails need implementation at the appropriate boundary; a final-output check does not protect every intermediate action. [Orchestration](https://developers.openai.com/api/docs/guides/agents/orchestration) · [Guardrails and approvals](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)

## Claude

For Claude Code, use named subagents for scoped work or a documented peer/team route when existing agents must collaborate. Inspect available tool restrictions, nesting and concurrency settings. Do not rely on old assumptions that subagents cannot communicate or delegate. Teams are experimental; verify access and behaviour before choosing them. [Subagents](https://code.claude.com/docs/en/sub-agents) · [Teams](https://code.claude.com/docs/en/agent-teams) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging)

A hosted Managed Agents setup is another route, not the same as Claude chat or Claude Code. Separate contexts can share a session filesystem. A team plan-approval exchange does not establish human authorization for an external action. [Managed orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)

## Grok

Distinguish a vendor-managed multi-agent research model from a team of the user's named agents. The research model's custom-tool limitations make it unsuitable as a generic promise of arbitrary agent coordination. [Multi-agent research](https://docs.x.ai/developers/model-capabilities/text/multi-agent)

If Grok Bot is available in the user's account, inspect its documented persistent-agent messaging and test a real exchange. Treat rollout and approval behaviour as unverified until checked in that account. An existing custom application using a supporting Grok model can instead implement its own function-based dispatch. [Bot collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration) · [Function calling](https://docs.x.ai/developers/tools/function-calling)

## Independent services: A2A or a supported adapter

Use A2A only when the selected agent services expose compatible endpoints, authentication and versions. Verify discovery, task lifecycle, result retrieval, cancellation and duplicate handling. MCP supplies tool/resource access; it is not automatic federation between every chat application. [A2A lifecycle](https://a2a-protocol.org/latest/topics/life-of-a-task/) · [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/)

## Manual fallback

If there is no callable route, the user can carry a structured assignment between chats and return the result to the coordinator. Save task IDs and label the process manual. Grade contract and output checks, but mark automatic communication and autonomous stop/recovery blocked. Offer a concrete supported route as the next step; do not pretend the connection exists.
