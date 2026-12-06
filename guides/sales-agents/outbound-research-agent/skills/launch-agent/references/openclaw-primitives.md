<!-- SPDX-License-Identifier: MIT -->

# OpenClaw Agent Primitives — Features & Patterns Inventory

> Source: OpenClaw documentation and real-world usage patterns.
> Truth order: **live OpenClaw docs win** over this file.
> This is the design substrate for the "launch your agent" skill.

## What OpenClaw agents are

OpenClaw is a **provider-agnostic agent orchestration platform**. Unlike CMA (Anthropic-only, sandboxed Linux containers), OpenClaw agents can:

- Use any model (OpenAI, Anthropic, Google, xAI, DeepSeek, OpenRouter, local)
- Access any tool (shell, files, browsers, APIs, MCP servers, custom skills)
- Run on any schedule (cron, heartbeat, webhook, event-driven)
- Store state anywhere (files, Supabase, Qdrant, memory stores)
- Integrate with anything (n8n, Discord, Slack, email, social media)
- Deploy anywhere (local, server, Tailscale mesh)

## The core primitives

| Primitive | What it is | OpenClaw equivalent |
|---|---|---|
| **Skill** | Reusable, triggered workflow with tools + references | `skills/<name>/SKILL.md` |
| **Session** | One running agent instance with history | Gateway session |
| **Cron** | Scheduled recurring execution | Gateway cron or n8n schedule |
| **Memory** | Persistent cross-session knowledge | MEMORY.md, memory store, Supabase |
| **Tool** | What the agent can do | Shell exec, file read/write, web fetch, browser, MCP, APIs |
| **Secrets** | API keys and credentials | `.env`, Vaultwarden, macOS Keychain |
| **Integration** | External service connection | MCP servers, n8n webhooks, Discord/Slack bots |

## Skills

Skills are the fundamental unit of reusable agent behavior in OpenClaw.

```yaml
# SKILL.md frontmatter
name: my-agent
description: "What it does"
```

A skill contains:
- `SKILL.md` — workflow instructions loaded when triggered
- `scripts/` — deterministic helpers (Python, bash)
- `references/` — docs loaded only when needed
- `assets/` — templates, output resources

**Trigger patterns:**
- User says a phrase matching the description
- `/skill-name` slash command
- Cron job invokes it
- Another agent calls it via `sessions_send`

**Tool access:** Skills inherit the gateway's tool policy. Customize with `allowed-tools` in frontmatter.

## Sessions

Sessions hold conversation history, tool output, and state.

- **Create:** `/new` or `sessions_spawn` for sub-agents
- **Resume:** session persists, agent picks up context
- **Sub-agents:** `sessions_spawn` with `mode: "run"` for one-shot, `mode: "session"` for persistent
- **Streaming:** tool output streams live in the session

## Scheduling

| Method | When to use |
|---|---|
| **Cron** (`gateway.cron`) | Exact timing: "every Monday at 9 AM", timezone-aware |
| **Heartbeat** (`HEARTBEAT.md`) | Flexible periodic checks every ~30 min, batching |
| **n8n schedule** | Complex trigger logic, multi-step pipelines |
| **Webhook** | Event-driven: form submit, GitHub push, Stripe event |
| **Supabase Edge Function** | Database triggers, realtime events |

**Cron syntax:**
```yaml
cron:
  - schedule: "0 9 * * 1"    # 9 AM every Monday
    timezone: "America/Toronto"
    task: "run weekly digest"
    session: "weekly-digest"
```

## Memory & State

| Store | Use case | Persistence |
|---|---|---|
| Workspace files | Agent outputs, build artifacts | Disk, git-tracked |
| `MEMORY.md` | Long-term preferences, facts | Workspace root |
| `memory/YYYY-MM-DD.md` | Daily logs | Workspace |
| Supabase tables | Structured data, queues, drafts | Cloud DB |
| Qdrant collections | Vector search, semantic memory | Cloud vector DB |
| Session history | Conversation context | Gateway |

**Memory pattern:**
1. Agent writes insights to `memory/YYYY-MM-DD.md`
2. Periodic memory maintenance distill into `MEMORY.md`
3. Session startup reads `MEMORY.md` + recent daily files

## Tools

Available out of the box:
- `exec` — shell commands, Python scripts, ffmpeg
- `read` / `write` / `edit` — file operations
- `web_search` / `web_fetch` — internet access
- `image` / `image_generate` — vision + generation
- `sessions_spawn` / `sessions_send` — sub-agent orchestration
- `memory_search` / `memory_get` — knowledge retrieval
- `code_execution` — sandboxed Python (xAI)

Extended via skills:
- Browser automation
- Supabase queries
- Discord / Slack messaging
- Email (Himalaya, Gmail)
- Social media
- Video processing (FFmpeg)

## Model Selection

OpenClaw is model-agnostic:

```yaml
# Per-skill or per-session model override
model: openai/gpt-5.5       # Fast, capable default
model: google/gemini-3.1    # Long context
model: xai/grok-4.3         # X data access
model: openrouter/deepseek/deepseek-v4-pro  # Cost-effective
```

Choose based on: task complexity, speed needs, cost sensitivity, tool reliability.

## Secrets & Credentials

| Method | Use case |
|---|---|
| `.env` in workspace | Local dev, API keys |
| Vaultwarden (self-hosted) | Team secrets, agent access |
| macOS Keychain | Local-only credentials |
| Environment variables | Server deployments |

**Key hygiene:** Never in chat or transcripts. `.env` is chmod 600, in `.gitignore`. Review staged changes for exposed credentials before git push.

## Integrations

| Integration | Mechanism | Setup complexity |
|---|---|---|
| Supabase | REST API, realtime | Low — URL + anon key |
| n8n | Webhook nodes | Low — webhook URL |
| Discord | Discord skill | Low — bot token |
| Slack | Webhook / MCP | Medium — app setup |
| Email (Gmail) | Gmail MCP / Himalayas | Medium — OAuth |
| Twitter/X | Bird CLI / xAI search | Medium — auth |
| GitHub | GitHub skill / MCP | Low — token |
| Notion / Linear / etc. | MCP servers | Medium — OAuth |

## Output patterns

| Output type | Mechanism |
|---|---|
| File on disk | `write` tool → workspace |
| Supabase row | Python script with Supabase client |
| Email draft | Draft table or email tool |
| Discord message | Discord skill |
| Webhook to n8n | HTTP POST |
| Dashboard | Supabase realtime → Streamlit/Metabase |

## Multi-agent patterns

| Pattern | How |
|---|---|
| Sequential pipeline | n8n workflow: agent A → agent B → agent C |
| Parallel fan-out | `sessions_spawn` multiple sub-agents, collect results |
| Coordinator + specialists | Main agent spawns specialists for sub-tasks |
| Debate / review | Two agents review each other's output |

## Deployment patterns

| Pattern | How |
|---|---|
| Local (Mac) | Gateway running on laptop/Mac Mini |
| Always-on server | Gateway on VPS or Mac Mini with Tailscale |
| Team access | Tailscale mesh or shared server |
| Client deployment | Per-client gateway instances or multi-tenant |

## Limits to know

- No built-in sandboxed containers (use Docker if needed)
- No native phone calls or SMS
- No sub-second hard real-time
- Session context window limited by model
- File system is the host filesystem (scope carefully)

## Cost considerations

- Model API costs (tokens in/out)
- Supabase free tier → $25/month Pro
- n8n: self-hosted free, cloud has limits
- Qdrant: free tier → paid at scale
- Compute: local is free, cloud VPS ~$20-50/month