# Multi-Agent Operating Standard

![Several small tabletop robots share a clear set of role tiles and a handoff board.](../../../images/cards/multi-agent-operating-standard.webp)

A set of agents with clear roles, permissions and handoffs. This is a step-by-step guide your AI tool follows to build the agent with you.

**Works with:** Your own AI tool (OpenClaw upgrade notes included)

**Skills it uses:** the shared [skills library](../../../skills).
## Before you start

- **An AI tool that can read your files, such as Claude Code, Codex, Cursor, Hermes or OpenClaw.** If it cannot load skills, it can follow the skill files as written instructions.
- **This repo on your computer.** Download it (green **Code** button, then **Download ZIP**) or clone it, and give your AI tool access to the folder.
- **The launch-agent skill.** It is by Craig Major / Flowgrammers and is licensed under the MIT License (see the repo's LICENSE-CODE file). It lives in the repo's [skills/launch-agent](../../../skills/launch-agent) folder. If it is not set up in your tool, use [prompts/01-setup-launch-agent.txt](prompts/01-setup-launch-agent.txt).
- **No account or API key is needed** to build the first version. If you later connect another service, you set up that account yourself. This repo contains no keys.
- **What you bring:** a business task two agents could split, and your existing agents if you have any.

## How to use it

1. Open your AI tool.
2. Give it this folder, or attach [START-HERE.md](START-HERE.md).
3. Send the kickoff message from the guide, then answer the questions your AI asks about your business.
4. Review the first result, ask for fixes, and run the agent again.

Part of [AI agent teams](../README.md) · [All guides](../../../INDEX.md)
