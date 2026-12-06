# Start Here: Competitor Intelligence Agent

You will build one working growth tool, competitor positioning and pricing intelligence from public data, using your preferred AI builder and real public data collected through Apify.

> Build it once. Prove it is useful. Automate it only after it earns the right to exist.

## Before you start

Required:

- Your existing AI builder account: OpenClaw, Codex, Claude Code, Cursor, V0, Hermes, or another builder that can create and run an application
- An Apify account that you create yourself at apify.com
- Your own Apify API token (see `APIFY-SETUP.md`). This repo contains no token.
- Node.js 20 or newer on your computer, to run the starter app

Optional:

- A Google Sheet or local CSV for output
- A model API key if you want the finished application to call an AI model directly (you get your own from the model provider)

Never paste an API token into chat. Store it in the project's local `.env` file when your builder asks for it.

## Step 1: Get this guide folder

Download or clone this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business). This guide is the folder `guides/research-agents/competitor-intelligence-agent-apify/`. Remember its full local path. Keep your working project in a separate permanent folder.

## Step 2: Adapt `launch-agent` to your builder

Open your preferred AI builder. Copy and use:

- `prompts/01-install-launch-agent.txt`

Replace the placeholder with the full path to this folder's skill:

```text
guides/research-agents/competitor-intelligence-agent-apify/skills/launch-agent
```

The supplied skill was written for OpenClaw. Your builder should study it, translate its OpenClaw-specific mechanisms into native equivalents, confirm what changed, and stop before starting a build.

## Step 3: Start the build interview

After your builder confirms that `launch-agent` is usable, copy and use:

- `prompts/02-start-growth-engine.txt`

Your builder should use `BUILD-GUIDE.md` in this folder as the source of truth and interview you until it has enough information to build.

## Step 4: Add your Apify token only when asked

Create a local `.env` in the generated application (the starter app includes `.env.example`):

```text
APIFY_TOKEN=your_token_here
```

The file must be excluded from version control. The token must stay server-side and must never appear in browser code, screenshots, exports, or chat transcripts.

Run the one-minute token test in `APIFY-SETUP.md` before spending credits on an Actor.

## Step 5: Build the same five-stage loop

Every guide uses the same architecture:

```text
Configure real targets
  -> run a capped Apify Actor
  -> preserve raw records
  -> analyze and rank with citations
  -> show results and export
```

The application is not complete unless it has:

1. A Configure screen with a visible run cap and Run button
2. Run History showing time, status, record count, and errors
3. Results with a skimmable summary, evidence links, and CSV or Markdown export

## Step 6: Pass the v0 quality gate

Before scheduling anything, confirm:

- A real Actor ran with your real inputs
- Raw records were saved separately from the analysis
- Every important conclusion links to evidence
- The output helps you make a decision or take a next step
- Empty and failed runs are visible and never generate invented findings
- Nothing was sent, posted, registered, or written to a CRM

## Suggested pacing

| Time | Work |
|---|---|
| 0–10 min | Adapt `launch-agent`, test the token |
| 10–25 min | Complete the interview and real inputs |
| 25–55 min | Build Apify collection, raw storage, and analysis |
| 55–75 min | Finish results, citations, history, and export |
| 75–90 min | Run the acceptance test and review one useful finding |

## If you get stuck

Use `TROUBLESHOOTING.md`. Check the Actor input schema and run cap before rewriting prompts.
