# Shared Starter Application

This is a deliberately small Node.js application shell for all the guide builds in this repo. It supplies the infrastructure every guide needs while leaving the guide-specific form, normalization, scoring, and analysis for `launch-agent` to implement.

## Included

- Server-side Apify token test
- Actor allowlist
- Run-level item and USD charge caps
- Asynchronous Actor start and status polling
- Raw dataset persistence before analysis
- Separate analysis files
- Local run history
- Configure, Run History, and Results screens
- Markdown and CSV download hooks
- Visible empty and error states

## Requirements

- Node.js 20 or newer
- An Apify account and token

No npm dependencies are required.

## Start

1. Copy `.env.example` to `.env`.
2. Add `APIFY_TOKEN` locally.
3. Copy the selected guide's `app-config.example.json` to `config/agent.json`. Use `config/agent.example.json` only when creating a new guide.
4. Replace the placeholder inputs in `config/agent.json` with the user-approved test scope.
5. Run:

```text
npm start
```

6. Open `http://127.0.0.1:8788`.

## What `launch-agent` must customize

For the chosen guide:

1. Replace the generic JSON input editor with the guide-specific Configure fields.
2. Convert the form into the exact Actor input.
3. Normalize raw items into a stable evidence schema.
4. Replace `src/analyze.mjs` with guide-specific scoring and analysis.
5. Render the guide’s exact `output-template.md` structure.
6. Export the guide’s required CSV columns.
7. Run and grade the guide’s acceptance test.

Do not remove the allowlist, multi-field cap validation, raw-record storage, error states, or evidence-link checks.

## Data layout

```text
data/
  runs.json
  raw/<local-run-id>.json
  analysis/<local-run-id>.json
```

`data/` is ignored except for `.gitkeep`. A verified example should go in the guide’s `sample-output.md`, not in live run storage.
