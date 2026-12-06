# Role Skill Pack: Creative and Content

Use with the existing role method, not instead of it.

Choose the channel-native brief first. Use the visual brief for a static asset or the story pass for a short video. Produce a draft and production brief, not a published post or generated asset.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Channel-Native Content | Use when turning an approved message into an asset for one channel. | `skills/channel-content/SKILL.md` |
| Visual Brief and Short Video | Use to turn the draft’s central idea into a producible image or video brief. | `skills/creative-brief/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: channel-content
description: Use when turning an approved message into an asset for one channel.
---

> This file is for your AI, you don't need to read it.

# Channel-Native Content

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Decide whether people arrive searching for an answer or encounter it while scrolling. In the first case answer the query first; in the second start with a real moment the audience recognizes.
2. Note the first visible line and what an audience can understand before clicking. State one action and one format constraint for the selected channel. Retain the approved audience, CTA state and claim wording.
3. Write the draft in the chosen format. Mark copy that will be visible without opening the full post; include one accessible fallback if the hook relies on an image.

## Check before saving

- The draft is useful in the chosen channel rather than a generic cross-post.
- No invented handles, URL, permission or claim.

## Method reference

Adapted from [Corey Haines’s content-strategy skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/content-strategy) (MIT). Use the method with the evidence assigned to the current request.

---

---
name: creative-brief
description: Use to turn the draft’s central idea into a producible image or video brief.
---

> This file is for your AI, you don't need to read it.

# Visual Brief and Short Video

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. For static: define one focal subject, visible layered order, exact overlay wording, optional original background prompt, crop-safe constraints, and alt text tied to the visual’s purpose.
2. For video: propose two openings. Use a familiar setup and one surprising turn; orient the viewer within about two seconds, make the stakes concrete, map timed beats by complication or consequence, answer the hook and give one reason to share.
3. Separate the asset concept from actual cleared assets. If adapting a recording, keep source timestamps and speaker meaning; show any omission that changes context.

## Check before saving

- Mute check: identify subject, hook and payoff from frames alone; include captions for speech.
- No rendering, external uploads, posting or copying reference footage.

## Method reference

## Short-video checklist: Stop → Stay → Feel → Finish → Send

- **Stop:** Start with a familiar format and add a surprising turn. Write two possible openings.
- **Stay:** In about two seconds, show who and where we are, why to trust the speaker, and which question the video will answer.
- **Feel:** Show a concrete moment from the viewer’s life. Make the stakes easy to picture.
- **Finish:** Put each beat on a timeline. Each beat should add something and follow as a complication (“but”) or consequence (“therefore”). Pay off the opening question.
- **Send:** Write a one-sentence retell and one reason a viewer would send it to a friend. For an edit, note where you’ll check early drop-off, completion and shares separately.

Source for format-specific craft: [Corey Haines’s video skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/video) (MIT).
