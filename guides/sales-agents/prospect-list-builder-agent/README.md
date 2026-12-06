# Prospect List Builder Agent

![A small tabletop robot ranks a short row of prospect cards and sets a marker on the best fits.](../../../images/cards/prospect-list-builder-agent.webp)

A ranked list of prospects from real public sources. This is a step-by-step guide your AI tool follows to build the agent with you.

**Works with:** Your own AI tool + Apify

## Before you start

- **An AI tool that can read your files, such as Claude Code, Codex, Cursor, Hermes or OpenClaw.** If it cannot load skills, it can follow the skill files as written instructions.
- **This repo on your computer.** Download it (green **Code** button, then **Download ZIP**) or clone it, and give your AI tool access to the folder.
- **The launch-agent skill.** It is by Craig Major / Flowgrammers and is licensed under the MIT License (see the repo's LICENSE-CODE file). A copy is in this guide's [skills/launch-agent](skills/launch-agent) folder. Start with [setup/START-HERE.md](setup/START-HERE.md).
- **An Apify account and API token that you create yourself** at [apify.com](https://apify.com). See [setup/APIFY-SETUP.md](setup/APIFY-SETUP.md). The token goes only in your own local `.env` file; this repo contains no token.
- **Node.js 20 or newer** on your computer, to run the starter app in [shared/starter-app](shared/starter-app).
- **What you bring:** a real job in your business to work on, or choose the practice example. Your AI asks the rest.

## How to use it

1. Open your AI tool.
2. Give it this folder, or attach [START-HERE.md](START-HERE.md).
3. Send the kickoff message from the guide, then answer the questions your AI asks about your business.
4. Review the first result, ask for fixes, and run the agent again.

Part of [Sales and prospecting agents](../README.md) · [All guides](../../../INDEX.md)
