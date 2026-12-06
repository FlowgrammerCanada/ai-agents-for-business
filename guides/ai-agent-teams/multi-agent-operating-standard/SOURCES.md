# Research Behind This Guide

Research checked September 4, 2026. These are primary research and official guides. Consult current versions and actual tool schemas during implementation. Product documentation does not prove account availability or effective permissions.

## Design advice

- [Google DeepMind: Intelligent AI Delegation](https://arxiv.org/abs/2602.11865), Nenad Tomašev, Matija Franklin and Simon Osindero, February 2026. Informs explicit responsibility, authority and trust in assignments.
- [Google Cloud: How agents can delegate better](https://cloud.google.com/blog/products/ai-machine-learning/how-agents-can-delegate-better), August 2026. Informs verifiable task contracts, minimal context and escalation for ambiguous requests.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), December 2024. Informs the small first workflow and measured use of additional agents.
- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), June 2025. Informs precise delegation, division of work, observation and evaluation.

## Platform implementation references

- OpenClaw: [subagents](https://docs.openclaw.ai/tools/subagents), [session tools](https://docs.openclaw.ai/concepts/session-tool), [ACP](https://docs.openclaw.ai/tools/acp-agents), [security](https://docs.openclaw.ai/gateway/security).
- Hermes Agent: [delegation](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation), [delegation patterns](https://hermes-agent.nousresearch.com/docs/guides/delegation-patterns), [Kanban board](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban).
- OpenAI: [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [orchestration](https://developers.openai.com/api/docs/guides/agents/orchestration), [guardrails and approvals](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals), [running agents](https://developers.openai.com/api/docs/guides/agents/running-agents).
- Claude: [subagents](https://code.claude.com/docs/en/sub-agents), [teams](https://code.claude.com/docs/en/agent-teams), [cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging), [Managed Agents](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration).
- Grok: [multi-agent research](https://docs.x.ai/developers/model-capabilities/text/multi-agent), [function calling](https://docs.x.ai/developers/tools/function-calling), [Bot collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration).
- Interoperability: [A2A specification](https://a2a-protocol.org/latest/specification/), [task lifecycle](https://a2a-protocol.org/latest/topics/life-of-a-task/), [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/), [MCP security practices](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/docs/2026-07-28/tutorials/security/security_best_practices.mdx).

## Limits of the research

The team size and numeric limits in this guide are proposed guide settings, not numbers prescribed by these sources. A role prompt alone is not a tested security boundary. Experimental Claude features and Grok Bot rollout require checks in the user's environment. The researched Grok Bot approval page had documentation-quality inconsistencies, so no safety guarantee relies on it.

Do not infer universal cross-platform support, automatic recovery or a hard spending cap from these references. The live connection and acceptance tests establish what the user's build can claim.
