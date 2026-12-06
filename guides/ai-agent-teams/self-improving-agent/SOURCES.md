# Method and optional sources

The included method works from two outputs, or produces a proposal with untested status from one. It needs no evaluator service.

- Compare paired outputs on fixed tests and combine check outcomes with owner judgment, adapted from [Anthropic’s Skill Creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md).
- Save concrete examples and explicit graders, adapted from [OpenAI Evals](https://github.com/openai/evals). The examples in this guide run with the included record checker.
- Protect working behavior and turn validated recurring failures into narrowly scoped rules. The owner controls any adoption.

## Optional platform documentation

This guide includes each setup and the saved-file route.

- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt) · [Creating and editing GPTs](https://help.openai.com/en/articles/8554397-create-a-gpt)
- [Codex custom agents](https://developers.openai.com/codex/subagents) · [Codex cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
- [Claude app Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Cursor subagents](https://cursor.com/docs/context/subagents) · [Grok Bot setup](https://docs.x.ai/grok-bot/bots)
- [OpenClaw agent workspace](https://docs.openclaw.ai/concepts/agent-workspace) · [OpenClaw agent commands](https://docs.openclaw.ai/cli/agents) · [OpenClaw named sessions](https://docs.openclaw.ai/cli/agent) · [Hermes profiles](https://hermes-agent.nousresearch.com/docs/user-guide/profiles)
