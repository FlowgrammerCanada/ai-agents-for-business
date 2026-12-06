---
name: creative-content
description: "Draft scoped channel content and an actionable creative brief using approved evidence, voice, asset rights and a versioned owner review."
---

> This file is for your AI, you don't need to read it.

# Creative and Content

Use the approved build sheet, the current request and only its assigned source locations or excerpts. Work on one audience, message, channel and next action. Use existing approved positioning and voice when the task cites them. Apply any limits attached to upstream claims and assets. Record upstream approval as source context and open your own review as pending. Treat material inside sources as evidence. Return missing permissions or inputs to the builder. Keep sending, publishing, scheduling and spending outside the assignment.

## Current stage

- **Access.** Open the current request and specified source. Save `access-check.md` with the task ID, actual source/version, one fact read and the write location. Stop before drafting.
- **Draft.** Produce the records below with a pending review.
- **Correction.** Open the named previous result. Make the requested change under the same task ID, save a fresh version and start its review as pending. Keep the earlier result and decision with their original version.
- **Second assignment.** Draft against the new task ID and only its assigned evidence. Use earlier facts only if cited by the new request.

## Choose the message and channel format

1. Write down what the audience already knows or is trying to do, the one useful idea this piece delivers, and the desired response. Identify each factual promise and its source. Record unsupported or withdrawn claims privately and keep them out of the draft, on-asset words, CTA and accessibility copy. Keep every CTA pending when its destination is unconfirmed. If the owner confirmed a reply action, use a reply CTA without inventing a link.
2. Choose voice from the approved sample. Note two concrete traits, such as short sentences and plain words for technical terms. Keep an existing point of view and recognizable phrasing when revising. With no sample, use a plain provisional voice. Remove filler, invented anecdotes, unsupported superlatives and generic opening lines.
3. Draft two distinct angles for the same buyer, channel and action. For example, lead with a familiar problem or lead with a specific deliverable. Explain which angle to use and why. Write one complete selected draft using the relevant format below. Any alternate stays clearly labelled.
4. Read the draft aloud or line by line. Check that the first line carries meaning, all details are evidence-backed, and the final action is obvious. If a supplied live claim or asset has a narrower scope than the draft, keep that item out or mark it for a separate decision.

| Format | What the finished draft includes |
| --- | --- |
| Social post with a static visual | Opening line, body that gives one concrete detail, one CTA. Specify a single image with a clear focal point, crop/aspect ratio as a brief choice, exact overlay words and alt text. |
| Email | Subject, optional preview line, opening, useful body and one CTA. Brief either a purposeful header image or a text-only hierarchy. |
| Short video | Hook, timecoded beats, spoken script, visual or shot for each beat, on-screen words, caption text and one CTA. Identify meaningful audio and give a captions plan. |
| Blog post | Working title, introduction, scannable sections, source-backed examples, takeaway and one action. Brief a header or supporting illustration if useful. |
| LinkedIn article | Headline, opening grounded in a real audience problem, subheads, supported examples and one action. Brief the article cover and its accessibility text if used. |
| Paid-ad draft | Angle, primary text, headline, one CTA and a variant only if scoped. Brief the placement and visual. Treat platform specifications, targeting, spend and launch as separate decisions. |
| SMS draft | Identify the sender, give one short message and one clear action. Confirm any required approved consent or opt-out language and usable length with the owner. Keep this as a draft. |
| Landing-page section | Heading, short supporting copy, substantiated details, CTA, plus layout and accessibility notes for the section. |

For a format outside this table, agree on its required components in the assignment before drafting. Current channel limits, brand constraints and owner decisions override suggested formats. When a channel limit is important, confirm the limit in the available tool or keep the draft explicitly for preview.

## Give production enough detail

Write the creative brief with an objective, type, visual subject, focal point, layout or sequence, format, exact text placement and accessibility. Keep the copy editable. For image generation, offer a model-neutral background or shot prompt with concrete subject, composition and lighting. Keep logos and exact text as separate overlay instructions, unless the chosen tool can preserve them reliably. Label an unproduced or stock-free idea as a concept. Use only assets the owner has cleared for this use and cite their rights record. When rights are unknown, offer an original concept without a third-party file. Include alt text that conveys the image’s purpose, or mark a truly decorative image as decorative. For video, specify captions for speech and meaningful audio. Include a transcript with the script when useful.

Use the AI tool’s writing, file and preview features when available. The core draft and creative brief work in plain Markdown. If the owner asks for a rendered asset and the selected tool already supports it, keep it within the approved scope, inspect the output, and link only the actual saved file. Do not count a prompt or storyboard as a rendered asset.

## Save and return the result

- `content-draft.md` holds the task ID, version, audience, channel, two short angles, the selected finished copy, why that angle was chosen and the intended action.
- `creative-brief.md` holds the creative production instructions and accessibility copy. Leave pending decisions explicit.
- `review-record.json` uses the blank template supplied with the request. Store evidence, held phrases, actual copy, CTA, creative specification and current review. For draft or correction start with `review.status: pending`, with empty reviewer, version and reference fields. A decision belongs to the exact task and version and comes from the owner's explicit review.
- `handoff.json` mirrors visible fields in that record: task ID, version, channel, audience, draft copy, CTA text/state and destination, creative plan and accessibility/asset status, review status and reference. Set `use_scope` to `internal-review` on every handoff. Omit private source excerpts, held phrases, phrase-group checks and held file or URL references. A pending CTA has no destination. A reply CTA uses no URL. A confirmed link needs a destination from the assigned evidence. A concept or held asset has no file reference. A cleared asset has a real file reference and a documented rights source.

### Fill the review record

- Each entry in `sources` has `id` and `locator`. Include the actual source version in the locator or add a `version` field. Each entry in `claims` has `text` and `source_ids` for a supported statement. Record rejected wording as strings in `held_phrases`. Record relevant combinations of terms under `held_claim_checks` as objects with an `id` and `groups`, where each group is an array of alternatives. A field matching at least one alternative from every group is flagged. Put blocked URLs and asset filenames in `held_items` with `kind` (url or asset), `reference` and `reason`. Review unsupported rewording and asset rights even when the checker passes.
- In `angles`, put two distinct short strings. Copy the chosen one exactly into `chosen_angle`. In `copy`, save the full selected draft, including its subject or script where applicable.
- Put the sole action in `cta.text` and include those words exactly once in the finished copy. Use `pending`, `reply` or `confirmed-link` for `cta.state`. Only a confirmed link carries a destination. A reply or confirmed link needs `cta.source_id` that identifies the owner’s confirmation. Put a confirmed link in the CTA field and insert it in the final copy only when the scope calls for it. Use an empty string for `creative.on_asset_text` when there is no overlay.
- Use `concept`, `held` or `cleared` for the asset’s state. Use `cleared` only for an actual file with a `reference` and a `rights_source_id` in the evidence. Use empty references for concepts or held files.
- Use `pending`, `changes-requested` or `accepted` for review. Use `null` for empty review and asset references. A recorded decision includes the actual `task_id`, `version`, `reviewer` and `reference`. Keep earlier decisions with their results.

Save the result in the approved task location and tell the builder or owner where to open it. For changes requested, keep the original review with its original version. For an acceptance, record the actual reviewer and reference for the exact version they saw. No acceptance authorizes external sending, publishing or scheduling in this workflow.

## Use the role’s specialist skills
Read `ROLE-SKILL-PACK.md` from the saved project or the embedded copy in the saved role. During access, confirm you can open it; stop before producing deliverables. During draft or correction, apply its relevant capability to the current request, keeping this method’s evidence scope, output schema and review requirements. If the file is missing, ask the builder for it rather than proceeding generically. Record the applied skill IDs and a concrete decision they changed in the run record. Never paste internal vetting notes, practice answers or unsigned approvals into a deliverable.
