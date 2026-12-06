---
name: hacker-news-scraper
description: "Find relevant public Hacker News stories and comments for a research question."
---

# Hacker News Scraper

Read [USAGE.md](USAGE.md) before applying this copy or any of its supporting references.

Use this skill to search Hacker News for stories, comments, Ask HN, or Show HN posts around a keyword, company, product, or category.

This is a free-first research and signal skill.

## When to Use

Use this skill when the user wants to:

- search Hacker News for a company, tool, or topic
- find recent Show HN launches in a category
- monitor technical sentiment about a product space
- discover founder or developer language around a problem
- track mentions of a competitor or client category

## Core Rules

1. Use the free Algolia HN Search API.
2. Keep the run cheap and fast.
3. Separate stories from comments when the question needs it.
4. Summarize patterns, not just links.
5. Save structured output for reuse.

## Inputs

Collect:

1. query or topic
2. time window in days
3. mode:
   - story
   - comment
   - ask_hn
   - show_hn
4. result limit
5. whether the user wants raw results, summary, or both

If the user does not specify details, default to:

- last 30 days
- story mode
- 25 results
- summary + raw links

## Workflow

### Step 1: Define the Search

Turn the request into:

- one main query
- optional related keywords
- a time window
- a tag filter

### Step 2: Query HN

Use the Algolia HN Search API to fetch matching results.

Support these modes:

- story
- comment
- ask_hn
- show_hn

### Step 3: Normalize the Results

For each item, preserve:

- title
- URL
- HN URL
- author
- points
- comments count if available
- created date
- text snippet where useful
- tag/mode

### Step 4: Analyze the Signal

Summarize:

- total matches
- strongest stories by points
- repeated themes
- notable complaints, requests, or excitement
- whether the category looks hot, quiet, or saturated

For Show HN runs, call out:

- repeated product types
- patterns in what builders are shipping
- any launches relevant to Flowgrammer, OpenClaw, TorontoStarts, or a client niche

### Step 5: Output

Save outputs under:

- `data/hacker-news/<slug>-hn-results-<stamp>.json`
- `data/hacker-news/<slug>-hn-summary-<stamp>.md`

The markdown summary should include:

- search parameters
- top results
- common themes
- notable quotes or snippets
- recommended next actions

## Good Next Steps

After the scan, typical next actions are:

- competitor research
- community signal tracking
- content ideation
- lead hypothesis generation
- follow-up scans on adjacent keywords

## Guardrails

- Do not overstate weak signals from a tiny sample.
- Do not confuse technical curiosity with buying intent.
- Do not present HN sentiment as representative of the whole market.
- Call out when results are sparse or noisy.

## Trigger Phrases

- search hacker news
- show hn in this category
- what is hacker news saying about
- hn mentions of this tool
- developer sentiment on this topic
- recent show hn launches
