<!-- SPDX-License-Identifier: MIT -->

# Example Agents

Real patterns the skill can produce. Show 2–3 in the opening to illustrate the range.

## 1. Weekly Competitor Intelligence Digest

**What:** Every Monday morning, an agent scans competitor websites, product updates, and news, producing a structured markdown report with key moves, pricing changes, and recommended responses.

**Primitives:** 🤖 agent · 🗓️ cron (weekly) · 🔌 web_search + web_fetch · 📤 markdown file

**v0 ships:** Web scraping + structured report to workspace file.
**v1 adds:** Email delivery via Gmail MCP. Supabase archive with trend dashboard.
**v2 adds:** Qdrant vector search over historical reports for pattern detection.

---

## 2. Inbound Lead Qualifier

**What:** When a new lead form is submitted, an agent qualifies it against ICP criteria, enriches with web research, scores it, and writes a structured summary to Supabase. Above-threshold leads trigger a Slack notification.

**Primitives:** 🤖 agent · 🔌 webhook trigger · 🔌 Supabase · 🔌 Slack · 🧠 memory (ICP + past leads)

**v0 ships:** Manual paste of lead data → agent enriches + scores + writes to Supabase.
**v1 adds:** n8n webhook trigger from form → auto-qualify → Slack alert.
**v2 adds:** Outbound prospecting (find + qualify cold leads). Auto-draft outreach email.

---

## 3. Social Media Content Calendar Engine

**What:** Given a topic list and brand voice, the agent generates a month of social posts across platforms, writes them to Supabase drafts table with scheduling fields, and produces a visual calendar.

**Primitives:** 🤖 agent · 🗓️ cron (weekly) · 🔌 Supabase · 🔌 web_search (trends) · 🧠 memory (brand voice)

**v0 ships:** Generate 1 week of posts → Supabase drafts table. Manual review before publishing.
**v1 adds:** Auto-schedule posts. Multi-platform variants. Image prompt generation.
**v2 adds:** Performance feedback loop (read analytics → adjust strategy).

---

## 4. Customer Support Triage Agent

**What:** Reads incoming support tickets (from Supabase or email), classifies urgency and category, drafts response for common issues, escalates complex cases with full context to human.

**Primitives:** 🤖 agent · 🔌 Supabase/Gmail · 🔌 Discord/Slack (alerts) · 🧠 memory (FAQ + past resolutions)

**v0 ships:** Batch process a CSV of tickets → classify + draft responses → output file.
**v1 adds:** Gmail MCP to read from inbox. Auto-respond for low-risk categories (with approval).
**v2 adds:** Vector search over past resolutions. Learning from human corrections.

---

## 5. Daily Standup Bot

**What:** Every morning, checks what shipped yesterday (GitHub commits, n8n workflow runs, Supabase changes, deployment logs), compiles a standup summary, posts to Discord.

**Primitives:** 🤖 agent · 🗓️ cron (daily) · 🔌 GitHub · 🔌 Supabase · 🔌 Discord

**v0 ships:** Check GitHub commits + generate summary → post to Discord.
**v1 adds:** n8n workflow status. Supabase row changes. Blockers detection.
**v2 adds:** Per-team member summaries. Yesterday's goals vs actuals comparison.

---

## 6. Meeting Prep Agent

**What:** Before a scheduled meeting, researches the company/people, pulls recent news, checks CRM history, produces a one-page prep doc with talking points and questions.

**Primitives:** 🤖 agent · 🔌 calendar trigger · 🔌 web_search · 🔌 CRM · 📤 structured brief

**v0 ships:** Manual "prep me for meeting with X about Y" → research + brief.
**v1 adds:** Calendar integration (reads next meeting, auto-preps 30 min before).
**v2 adds:** CRM enrichment. Post-meeting summary + action items.

---

## 7. Content Repurposing Engine

**What:** Takes a long-form piece (podcast transcript, blog post, video), extracts key insights, and repurposes into LinkedIn posts, Twitter threads, newsletter snippets, and short video scripts.

**Primitives:** 🤖 agent · 📤 multi-format output · 🔌 Supabase drafts · 🧪 evals (voice consistency)

**v0 ships:** Paste transcript → generate 5 social posts → drafts table.
**v1 adds:** Audio/video input (Whisper transcription). Platform-specific formatting.
**v2 adds:** Scheduled publishing. A/B variant generation. Performance feedback loop.

---

## Pattern: what makes a good agent candidate

- **Clear input data** — structured or unstructured, but accessible
- **Repetitive judgment work** — not pure automation, needs thinking
- **Checkable output** — you know good when you see it
- **ROI obvious** — saves hours/week or unlocks new capability