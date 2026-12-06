# Troubleshooting

## “My token does not work”

- Confirm `.env` contains `APIFY_TOKEN` exactly.
- Remove quotes and whitespace around the value.
- Restart the local server.
- Use the server-side token test.
- Report the status code, never the token.

## “The Actor says invalid input”

- Open the Actor link in `ACTOR-CATALOG.md`.
- Check the current Input tab or input schema.
- Compare field names and types with `apify-input.example.json`.
- Remove optional fields and retry the smallest input once.
- Do not repeatedly retry a paid run.

## “The Actor is running forever”

- Check the run in Apify Console.
- Confirm page/result caps are present and non-zero.
- Stop the run from Apify Console if it exceeded the intended scope.
- Reduce crawler depth, pages, targets, or post/review counts.

## “The run succeeded but I have no records”

- Preserve the empty dataset as evidence of the run.
- Check whether the target is public and accessible without login.
- Check query spelling, geography, URL format, and date window.
- Try one broader query or one known public target.
- Return a visible “nothing found” state; do not ask the AI to fill gaps.

## “The output makes claims with no links”

- Stop grading the prose and inspect normalized records.
- Ensure every normalized record retains `sourceUrl` and `collectedAt`.
- Require evidence IDs in the analysis schema.
- Reject any finding whose evidence IDs cannot be resolved to source URLs.

## “The AI analysis is generic”

- Confirm the user supplied an objective, ICP, offer, or decision lens.
- Reduce the evidence set to the strongest records.
- Make scoring criteria explicit.
- Require ranked findings and one recommended next action.
- Do not add more sources until the first lane produces a useful output.

## “The CSV is unusable”

- Use one record per row.
- Keep nested evidence as a joined list or separate evidence export.
- Escape commas, quotes, and newlines.
- Include source URL and collection time.
- Open the exported CSV in a spreadsheet before declaring success.

## “The builder wants to schedule or send immediately”

Move the request to `NEXT-DIRECTIONS.md`. The guide’s v0 is research and drafts only. Automate after the acceptance test passes and the user confirms the output deserves another run.

## Error state requirements

The UI must display:

- Which stage failed: validation, Actor start, Actor run, dataset fetch, normalization, analysis, or export
- Human-readable message
- Run ID when one exists
- Timestamp
- Retry guidance

Never display tokens, authorization headers, raw `.env` contents, or private cookies.
