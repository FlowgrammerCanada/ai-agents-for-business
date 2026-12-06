# Interview, Research, and Signal Selection

Use these questions as a guide, not a form to dump into the conversation. Ask two or three at a time, follow the answers, and skip information already supplied. Write a brief summary before moving into research.

## Understand the offer

Open with: “What do you sell, who would you like to find, and where do you serve them?”

Follow up as needed:

- What result does your product or service help someone achieve?
- Who bought recently, and what was happening when they decided to look for help?
- Who benefits most? Who is a poor fit?
- Is the buyer an individual, a professional, a business owner, or a team?
- Which locations, languages, industries, or business sizes matter?
- What is a useful lead worth, and how much research would you do before reaching out?
- What website, offer document, or example can I read to understand this better?

If the user is still exploring, propose one narrow customer hypothesis and check it with them. Label it a hypothesis in the brief.

## Explore timing

- What happens shortly before someone needs this service?
- Do they announce it, ask for advice, hire, move, open a business, obtain a licence, join a group, or enter a register?
- Where do these people already talk or publish business updates?
- Are there trade bodies, professional registers, public filings, community forums, or local announcements worth investigating?
- How long after the event is the offer useful?
- Can you remember a past customer whose timing we could use as an example?

The user can answer “I don't know.” The builder's research should uncover options.

## Research possible sources

Start from the offer and customer rather than a preferred tool. Use [SIGNAL-IDEAS.md](SIGNAL-IDEAS.md) for hypotheses. Search for the exact market, location, trigger, and source type. Examples of query patterns:

```text
[customer type] [location] new registrations official register
[customer type] [location] hiring [relevant role]
[service problem] recommendations [location] forum
[profession] newly admitted members [jurisdiction]
[customer type] opening new location [area]
```

Replace the brackets with the user's context. Refine based on actual results. These patterns do not guarantee that a usable source exists.

For each plausible source:

1. Open the source and inspect a record or listing.
2. Confirm it covers the intended customer and geography.
3. Identify the event field and what its date means. “Last updated” may refer to the page, not the event.
4. Check whether the signal can be found again through a query, feed, API, public download, or page comparison.
5. Inspect access requirements, pagination, update frequency, available history, and current provider documentation where relevant.
6. Record a minimal evidence excerpt and the date checked in `source-register.csv`.
7. Identify likely false positives and whether the source has a usable business contact or reply route.

Favor original announcements, official registers, and first-person requests when available. A directory can establish membership; a dated admission announcement may establish timing. They support different claims.

Do not claim current pricing, API access, export rights, or new-member coverage without checking. If research cannot reach a source, mark it inaccessible or unverified. Explain what would be needed to use it. Do not invent a representative record.

## Present options before coding

Usually return three to five cards using this structure:

```text
Signal option:
Who it could find:
Observed event:
Why your offer may fit now:
Verified source and example link:
Evidence/date visible:
Detection approach:
Likely false positives:
Freshness window:
Setup, access, and known cost:
Feasibility: ready / needs setup / unverified
```

Include at least one source inspected in this build for each option labelled ready. Propose the best couple with reasons, then ask which the user wants. If only one is workable, explain that and let them choose it or continue research; do not pad the menu.

## Refine the chosen flags

For each selection, ask only what remains unclear:

- Which words, fields, events, or changes count?
- Which examples should be rejected?
- Is this enough on its own, or must another signal also be present?
- How recent must the event be?
- What would make the lead worth a closer look?
- What evidence should appear beside the flag?

Show one proposed match and one near-miss. Let the user correct the rules before implementation. Use a real inspected example where available; label any fictional example.

## Choose how findings reach the user

- Will you run this when needed or have it check on a schedule?
- Where would you like to review new findings?
- Which outreach channel do you use, and what tone sounds like you?
- What introduction or offer can we truthfully include in a draft?
- Should reviewed or contacted leads stay suppressed, and when should a new event bring them back?

Finish by reading back the business brief, selected flags, sources, run method, and output. Ask for a correction or acceptance of that concrete build. Do not restart questions the user has answered.
