# Customer Success and Support | Start here

Draft a supported customer reply or route the issue.

1. **Attach the full guide.** Share [CUSTOMER-SUCCESS-SUPPORT-GUIDE.md](CUSTOMER-SUCCESS-SUPPORT-GUIDE.md) with your AI (or open it in the workspace it can read), then send [ONE-PROMPT.txt](ONE-PROMPT.txt) to start Launch Agent. **Only if your tool cannot read the full guide**, paste [QUICK-START-FOR-AI.txt](QUICK-START-FOR-AI.txt) instead. If pasting in parts, say “Done” when all parts are sent.
2. **Choose one task.** Describe your own job, or say “Use the practice case.” Answer the Launch Agent’s questions and approve the scope before it drafts. Check the first draft against its sources. Save the reusable instructions and skill pack as `SAVED-ROLE.md`, separate from the draft.
3. **Run it again.** Open a fresh chat or task in the same tool. Attach, paste or point it at `SAVED-ROLE.md`, then send this line with only the new assignment and its materials:

> Use my saved Customer Success and Support instructions and skill pack for the assignment below. Use only the materials I provide for this assignment, and give me a draft to review. Do not send, publish, or update a live system.

**ChatGPT, Claude, Grok / Grok Bot, OpenClaw, Hermes:** Send the line above in a fresh private chat or session. It also works in Cursor / Grok Build, Codex and Claude Code when using the saved file directly.

If you already configured a named project agent, use its exact message instead:

| Tool | Send this line |
| --- | --- |
| Cursor / Grok Build | Use the customer-success-support subagent configured in this project. Read my saved Customer Success and Support instructions and apply them to the assignment below. Use only the evidence for this assignment and return a draft for my review. Do not send, publish or update a live system. |
| Codex | Spawn the customer_success_support custom agent for the assignment below, wait for its result, and show me the draft. Use only the evidence for this assignment and return a draft for my review. Do not send, publish or update a live system. |
| Claude Code | Use the customer-success-support subagent for the assignment below. Read my saved Customer Success and Support instructions before starting. Use only the evidence for this assignment and return a draft for my review. Do not send, publish or update a live system. |
| Codex cloud, with scoped repo instructions | Read this module’s AGENTS.md and SAVED-ROLE.md. Apply them to the assignment below and return a draft for review. |

Use [optional platform setup](PLATFORM-SETUP.md) for ChatGPT, Claude, Grok / Grok Bot, Cursor / Grok Build, Codex, Claude Code, OpenClaw and Hermes. It explains account requirements and where each route opens.

[Saving results and optional Statebase](storage/SETUP.md) · [Get unstuck](TROUBLESHOOTING.md) · [Compare worked examples after your run](../../../worked-examples/customer-support-agent/REVIEW-AFTER-YOUR-RUN.md)

**Builder:** your AI while it sets up the role. **Kickoff:** the first message that starts Launch Agent. **Skill pack:** reusable methods the role follows. **Handoff:** a reviewed result you pass to another person or role.

[Choose a different role](../../../INDEX.md)
