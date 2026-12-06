<!-- SPDX-License-Identifier: MIT -->

# Founder interview → OpenClaw agent config

How the skill turns a short, iterative interview with a technical founder into a concrete, launchable OpenClaw agent configuration.

## The shape

The interview is a **mapping exercise**. Every answer locks in one or more decisions. Output is a build sheet (`build-sheet.json` + human-readable files) that fully determines:

| Decision | OpenClaw primitive(s) |
|---|---|
| Who the agent is, what it does, must never do | System prompt, model choice, skill config |
| What "done" looks like | Outcome rubric, eval cases |
| What it needs to read/know | Tools (web, files, APIs), Supabase tables, Qdrant collections, MCP servers |
| What it produces and where | Output files, Supabase rows, email/Slack drafts, n8n webhook payloads |
| When it runs | On-demand session vs cron schedule vs event trigger |
| What software it needs | Python packages, Node deps, system tools (n8n, FFmpeg, etc.) |
| What it's allowed to touch | Tool permissions, API scope, read-only vs write |
| One worker or several | Single skill vs multi-agent orchestration |
| Whether it gets smarter | Memory stores, vector DB, session history |
| Who interacts with it, and how | Discord, API, dashboard, scheduled output |

## The starting point

- One agent skill or gateway config
- Best available model for the task
- Only the tools required and approved for the selected task; check actual availability
- Outputs written to workspace or configured destination
- Drafts-first (write actions gated behind approval)

From there, build what the job needs — scoped into versions.

---

## The interview

Eight question clusters, run **iteratively** — never as a form.

### Q1. The job — "Tell me about yourself and what you'd like to build."

Open and unrestrictive. Listening for: a job with real judgment + tool work, inputs they can actually provide.

**Maps to:** agent name, core system prompt, archetype (ops chore / research-analyst / product feature / customer-facing worker).

Rules:
- Let them explain first. One open follow-up before any reshaping.
- If the environment cannot perform the requested job, explain the observed limit and offer a supported route. Do not label a task universally impossible because the current runtime lacks a tool.
- If they describe a pipeline → capture whole pipeline, build stage one today.

### Q2. Done — "Show me what a good result looks like. What would you check to know it's right?"

Ask after the job is understood, under "🎯 Outcome & evals."

Listening for: checkable, binary-ish criteria. Push past "a useful summary" to "a markdown file with the 5 most important items, each with a link and one line of why."

**Maps to:** the Outcome rubric — 3–6 explicit, independently gradeable criteria.

Rules:
- Vague criteria → noisy grading
- If they have a known-good past example → derive rubric from it
- Max 3 iterations before escalating to founder

### Q2b. Evidence — "Do you have real examples we can test against?"

| What they have | What we do |
|---|---|
| 2–5 real past cases with known-good results | Golden set. One as v0 kickoff, rest held back. |
| One known-good artifact, no inputs | Derive rubric from it, use as reference. |
| Real inputs but no "right answers" | Founder grades run #1 by hand. |
| Nothing on hand | Synthesize 2–3 plausible inputs during interview. |
| Sensitive data | Use only if comfortable; structure > values. |

### Q3. Inputs — "What does it need to read or know?"

Triage every input into one of these:

| Input | OpenClaw tool | Setup |
|---|---|---|
| Public web pages / docs | `web_fetch`, `web_search` | None |
| Private web apps behind login | Browser automation skill, MCP server with auth | Credential in secrets store |
| Local files / workspace | `read`, `exec` | Workspace path |
| Database / API data | Supabase (pg), Qdrant (vector), REST API | Connection string, API key |
| SaaS data (GitHub, Linear, Notion) | MCP servers, API skills | OAuth or token |
| Email / calendar / messages | Gmail/Outlook MCP, Discord skill, iMessage skill | Auth |
| Past agent sessions | Session history, memory search | None |
| Audio / video / images | FFmpeg, Whisper, vision models | File access |

### Q4. Outputs — "What does it produce and where should it land?"

Present ALL delivery options as equal choices. Don't bias toward any one method. The founder's use case determines the right answer.

| Output | OpenClaw mechanism | Setup | Best for |
|---|---|---|---|
| Workspace file (.md, .json, .csv) | `write` tool | None — zero setup | Research reports, data exports, build artifacts |
| Email to inbox | Rusty Email, Gmail MCP, Himalayas | SMTP or OAuth | Reports you read on your phone, client deliverables, digests |
| Discord message | Discord skill | Bot token | Team alerts, community updates, standup notifications |
| Slack message | Slack webhook, Slack MCP | Webhook URL | Team alerts, client comms, pipeline notifications |
| Supabase database | Supported database client | Approved scoped credentials and access policies; verify row-level security where applicable | Structured data or dashboards only when selected |
| Social media drafts | Insert to `public.drafts` (Supabase) | Supabase | Content calendars, review-before-publish workflows |
| Dashboard / realtime UI | Supabase realtime, Streamlit, Metabase | DB connection | Live metrics, client portals, monitoring views |
| n8n workflow trigger | HTTP webhook → n8n | Webhook URL | Multi-step pipelines, cross-system orchestration |
| Text/SMS | Twilio API, iMessage skill | API key or device access | Urgent alerts, customer notifications |
| Multiple destinations | Combination of above | Per-destination setup | Content engines, multi-channel distribution |

**Ask neutrally:** "Where should the output land?" — present the option menu without pushing any default. Multiple destinations are fine if the use case calls for it. The Research Agent/Publishing Agent split is a pattern to mention if relevant, not a rule to enforce.

**Rules:**
- Don't default to "files only" or "drafts only." Let the use case decide.
- If delivery requires credentials the founder doesn't have on hand, say what's needed and where to get it. Mock the output in v0, wire real delivery in v1.
- If the founder approves live delivery and supplies access, verify the exact recipient, content boundary and permitted action before wiring and testing it. Possession of credentials alone is not authorization.
- Email is a common pattern (report in your inbox = read anywhere), but present it as one option among equals, not the default.

### Q5. Cadence — "How often does this need to run?"

| Pattern | Mechanism |
|---|---|
| One-off / on-demand | Manual session or `/trigger` |
| Recurring on a schedule | OpenClaw cron, n8n scheduled workflow |
| Event-driven | Webhook, Supabase edge function, Discord bot listener |
| Streaming / real-time | SSE, WebSocket, continuous session |

### Q6. Boundaries — "What should it never do? What needs your approval?"

| Concern | Mechanism |
|---|---|
| Never send/publish without review | Drafts table, approval gate |
| Never access certain domains | Networking allowlist, tool restrictions |
| Never use certain tools | Tool denylist in config |
| Always ask before writing to DB | `always_ask` permission policy |
| Rate limits / cost caps | Max iterations, token budget, rate limiter |

### Q7. Learning — "Should it get smarter over time?"

| Need | Mechanism |
|---|---|
| Remember user preferences | Memory store, MEMORY.md |
| Learn from past runs | Session history, eval feedback loop |
| Search past knowledge | Vector DB (Qdrant), memory search |
| Build a knowledge base | Markdown files, Supabase tables |

### Q8. Scale — "One agent or an ensemble? How should it grow?"

| Need | Mechanism |
|---|---|
| Single focused worker | One skill, one session type |
| Multi-step pipeline | n8n workflow orchestrating multiple sessions |
| Specialist team | Multiple skills with coordinator agent |
| Customer-facing | Per-user sessions, vault-per-user pattern |
| High volume | Queue + worker pool, batch processing |
