# Meeting Prep and Follow-Up Agent

![A small tabletop robot wearing a tiny headset arranges a clock, a blank agenda and two index cards.](../../../images/cards/meeting-prep-and-follow-up-agent.webp)

Prepares you for meetings and drafts the follow-up. This is a step-by-step guide your AI tool follows to build the agent with you.

**Works with:** Your own AI tool (with the launch-agent skill)

**Skills it uses:** the shared [skills library](../../../skills).
## Before you start

- **An AI tool that can read your files, such as Claude Code, Codex, Cursor, Hermes or OpenClaw.** If it cannot load skills, it can follow the skill files as written instructions.
- **This repo on your computer.** Download it (green **Code** button, then **Download ZIP**) or clone it, and give your AI tool access to the folder.
- **The launch-agent skill.** It is by Craig Major / Flowgrammers and is licensed under the MIT License (see the repo's LICENSE-CODE file). It lives in the repo's [skills/launch-agent](../../../skills/launch-agent) folder. Install it first; the other skills this guide uses are in the same [skills](../../../skills) folder.
- **No account or API key is needed** for the first version. If you later connect email, a spreadsheet or another service, you set up that account yourself. This repo contains no keys. A few skills can use optional command-line tools that you install yourself (for example `blogwatcher`, `gog` or Node.js); each skill's `SKILL.md` says what it needs.
- **What you bring:** a person, company or meeting you want to prepare for.

## How to use it

1. Open your AI tool.
2. Give it this folder, or attach [BUILD-GUIDE.md](BUILD-GUIDE.md).
3. Send the kickoff message from the guide, then answer the questions your AI asks about your business.
4. Review the first result, ask for fixes, and run the agent again.

Part of [Sales and prospecting agents](../README.md) · [All guides](../../../INDEX.md)
