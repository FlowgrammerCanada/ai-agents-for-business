# Build Your Hot Lead Finder

Use [INTEGRATION.md](INTEGRATION.md) with the shared setup and wrap-up prompts.



Build an agent that finds people or organizations showing a current need for what you sell. Your agent helps you discover useful buying signals, watches the signals you choose, and brings you evidence, relevant links, and a draft you can use to start a conversation.

You can start with an idea for a business. You do not need a CRM, a contact list, an Apify account, or an existing automation system.

## Bring your business context

Be ready to explain what you sell, who it helps, and where you operate. A website, offer document, or example of a good customer will help. If you are unsure who your best customers are, the interview will help you narrow the first search.

Use the AI setup you already have. The guide supports an existing `launch-agent` workflow and provides a portable equivalent when your builder cannot install skills. OpenClaw is optional.

## Start the build

1. Download or clone this repo into a permanent folder you can find again.
2. Give your AI builder [the setup prompt](prompts/01-setup-launch-agent.txt), together with this folder or its files. If `launch-agent` already works in your setup, go straight to step 3.
3. Paste [the kickoff prompt](prompts/02-build-hot-lead-finder.txt). Replace the path placeholder or attach the guide and supporting files.
4. Answer the interview questions. Your agent will research possible signals and return concrete options with source links.
5. Choose a couple of signals. Your builder creates and tests the detector around your choices.
6. Review the first findings, try the links and drafts, and run it again to check that it remembers what you have already seen.

If your chat tool cannot browse, run code, save state, or work in the background, say so during setup. The builder should explain the limitation and give you a runnable project for a capable environment or a repeatable manual scan. A manual scan must be labelled manual; a prompt alone is not an unattended monitor.

## What you should leave with

- Your business brief and selected signal definitions.
- A detector you can run again, with saved history where the environment supports it.
- A lead review report with the event, evidence, relevance, date, source links, and outreach draft.
- Clear instructions for running, reviewing, and adjusting it.
- Test results showing what works and what still needs attention.

Allow about two hours for the first build. The target is a useful detector for a couple of signals. A complete sales platform is a later project.

## Files to use

| File | Purpose |
|---|---|
| [BUILD-GUIDE.md](BUILD-GUIDE.md) | Complete instructions for your builder |
| [INTERVIEW-AND-RESEARCH.md](INTERVIEW-AND-RESEARCH.md) | Questions, source discovery, and signal selection |
| [SIGNAL-IDEAS.md](SIGNAL-IDEAS.md) | Examples to help the builder research your market |
| [PORTABLE-LAUNCH-WORKFLOW.md](PORTABLE-LAUNCH-WORKFLOW.md) | Guided build process for different AI setups |
| [templates/](templates/) | Business brief, source register, signal rules, and lead record |
| [OUTPUT-SPEC.md](OUTPUT-SPEC.md) | Report, alerts, links, and outreach drafts |
| [sample-output.md](sample-output.md) | Fictional example showing the expected result |
| [outcome.md](outcome.md) | Six pass/fail criteria |
| [VALIDATION.md](VALIDATION.md) | Tests the user's detector should pass |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Fixes for common problems |
| [LAUNCH.md](LAUNCH.md) | Handoff checklist for the completed detector |
| [NEXT-DIRECTIONS.md](NEXT-DIRECTIONS.md) | Optional upgrades after the first result works |
