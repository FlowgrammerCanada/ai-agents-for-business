# Build Your Multi-Agent Operating Standard

Use [INTEGRATION.md](INTEGRATION.md) with the shared setup and wrap-up prompts.



Build a coordinator that knows your other agents, assigns work to the right one, checks the result and brings it back to you. You choose who can communicate, what each agent may do and when the team must ask for help.

Use this guide together with `launch-agent`. The skill guides the interview, build and testing. This guide supplies the job, team rules and evidence needed to call the result working.

## Bring a task and your existing setup

Bring a business task where two agents could contribute different work. Examples include researching a prospect and preparing a call brief, turning source material into reviewed content, or investigating an operational issue and checking the proposed response.

If you already have agents, bring their names and a description of what they do. You do not need to know the technical connection method. Your builder will inspect what is available. If you have no agents yet, it can help you define two small specialists for this exercise.

OpenClaw, Hermes and other capable environments are options. You do not need accounts with every model provider. A single environment with separate agent roles can be enough.

## Start here

1. Download or clone this repo into a permanent folder.
2. If `launch-agent` already works, skip setup. Otherwise use [the setup prompt](prompts/01-setup-launch-agent.txt).
3. Give your builder access to this folder and paste [the build kickoff](prompts/02-build-multi-agent-standard.txt).
4. Explain your task and the agents you already use. Answer a few questions at a time.
5. Approve a small team, its communication routes and operating limits. Your builder connects it and runs one real assignment.
6. Test the handoff, a failure case and the stop control. Keep the run instructions and prepare your demo.

Allow about two hours. A useful first build is one coordinator with two specialists. The guide adapts that starting point to your task and available tools.

If your chat cannot call other agents, the builder must tell you. A manual handoff exercise is useful preparation, but it is not a working automatic team. See [runtime routes](RUNTIME-ROUTES.md).

## You should leave with

- A coordinator with a saved directory of agents and their capabilities.
- A working route for assigning work and receiving results.
- Your agreed rules for authority, communication, resource use and approvals.
- A saved task record showing who did what and what passed review.
- Run, stop and recovery instructions, plus test results.

## Package map

| File | Use |
| --- | --- |
| [BUILD-GUIDE.md](BUILD-GUIDE.md) | Full builder instructions |
| [LAUNCH-AGENT-COMPANION.md](LAUNCH-AGENT-COMPANION.md) | Use the skill and guide together |
| [INTERVIEW-AND-TEAM-DESIGN.md](INTERVIEW-AND-TEAM-DESIGN.md) | Discover your task, existing agents and useful workflow |
| [RUNTIME-ROUTES.md](RUNTIME-ROUTES.md) | Choose and verify a supported connection |
| [OPERATING-RULES.md](OPERATING-RULES.md) | Configure control, limits and permissions |
| [HANDOFF-CONTRACT.md](HANDOFF-CONTRACT.md) | Assignment, reply and ownership rules |
| [OUTPUT-SPEC.md](OUTPUT-SPEC.md) | What the user and coordinator should see |
| [templates/](templates/) | Editable examples for the generated system |
| [sample-output.md](sample-output.md) | Fictional example of a completed workflow |
| [outcome.md](outcome.md) and [VALIDATION.md](VALIDATION.md) | Grade the build |
| [LAUNCH.md](LAUNCH.md) | Complete the handoff |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Recover when something fails |
| [NEXT-DIRECTIONS.md](NEXT-DIRECTIONS.md) | Useful upgrades |
| [SOURCES.md](SOURCES.md) | Research and official implementation guides |
