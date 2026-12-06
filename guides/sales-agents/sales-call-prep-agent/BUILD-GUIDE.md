# Sales Call Prep Agent: build guide

For your AI builder: follow these instructions with the member. The member does not need to run the technical steps themselves.

Use [INTEGRATION.md](INTEGRATION.md) with the shared setup and wrap-up prompts.

## The job

Build an on-demand agent that prepares you for a specific sales conversation. The briefing must connect verified meeting context to what you sell, help you ask useful questions and suggest an appropriate next step without assuming the buyer is ready to purchase.

Use the installed `/launch-agent` skill together with [LAUNCH-AGENT-COMPANION.md](LAUNCH-AGENT-COMPANION.md). This guide supplies the sales-specific interview, research rules and acceptance tests. Keep one conversation and one build sheet.

The original Meeting Prep Agent contributed the short executive summary, Opening 60 Seconds, separated facts and analysis, booking-context priority and explicit research gaps. Preserve these. Replace account-specific instructions, fixed dates, automatic email delivery and claims of guaranteed access with verified capabilities in your own environment.

## 1. Learn your business

Start with: "What do you sell, and what kind of sales call would you like to feel better prepared for?"

After their answer, ask: "Can you walk me through a recent call and what you wish you had known before it?"

Then use [INTERVIEW.md](INTERVIEW.md) in small clusters. Reuse facts already provided. Learn the offer, intended buyer, proof they can substantiate, constraints, call type and desired outcome. Do not turn this into a marketing strategy exercise or force enterprise sales terminology onto a small business.

Choose one first call type: discovery, demo, proposal review, renewal or another clearly described conversation. A useful discovery outcome may be learning that the prospect is not a fit. The agent must not convert every meeting into a closing pitch.

Save reusable business context separately from individual call inputs. A change to the seller's offer should not require rewriting past briefings. Keep the approved business profile version on each run.

## 2. Agree on the first version

Read back these decisions before implementation:

| Decision | Answer to approve |
| --- | --- |
| Offer | What is sold, for whom, with supported proof and limits |
| First call type | Stage, usual length and realistic objective |
| Inputs | Person/company identifiers, agenda, known history and permitted documents |
| Research | Allowed sources, recency needs, time and cost limits |
| Output | Short briefing, supporting evidence, preferred reading destination |
| Permissions | Read sources; save output; any explicitly authorized self-delivery |
| First tests | Known call, held-back example and failure cases |
| Later work | Numbered improvements and prerequisites |

Ask neutrally where you want to read the briefing. Keep a permanent canonical copy even if they choose an authorized email or private channel copy. Verify the actual recipient/destination before configuring delivery. If access is unavailable, agree a file-only first version and label the integration deferred.

Propose a 10-minute research budget and a 90-day news lookback as adjustable defaults. The time budget is a stop condition, not a speed guarantee. Recent news is optional when it has no bearing on the call. Define a cost cap if paid tools expose enforceable limits; otherwise disclose the limit and use conservative call/page limits. Do not imply a prompt alone enforces a billing cap.

Get approval, then create and open the skill's overview page before staging the rest of the project. Record decisions in `build-sheet.json`. Templates are examples until approved.

## 3. Build the reusable agent

Read [RESEARCH-RULES.md](RESEARCH-RULES.md) and [OUTPUT-SPEC.md](OUTPUT-SPEC.md) before implementation. Use [templates/agent-instructions.md](templates/agent-instructions.md) as a starting point for generated instructions, not an installed skill on its own.

Implement this sequence:

1. Load the approved business profile and current call request.
2. Resolve the meeting and people. Stop for material ambiguity before personalizing.
3. Read permitted booking answers and relationship notes; identify what needs confirming.
4. Research only the facts relevant to this call, keeping an evidence ledger.
5. Separate source-backed facts, attributed statements, hypotheses and recommendations.
6. Produce the short call briefing plus a source appendix and research gaps.
7. Validate identity, claims, usefulness and permissions; save with a unique run ID.

Keep the default on demand. It can be implemented as a reusable skill, configured agent or workflow in your existing environment. Verify the platform's actual tools and installation route. Do not require a new agent platform, standalone application or multi-agent system just to generate a briefing.

Use the least access needed. Manual request plus public research is a valid first version. Calendar lookup, selected document reading and CRM history are optional adapters. Confirm only the permissions used, not blanket access to an inbox or drive. A model account and network access may be required; say so.

Generated project outputs must include the approved profile, call-request template, agent instructions, evidence/output templates, build sheet, first prompt, overview, six outcomes, test cases/results, saved briefing and run instructions. Store private call data separately from shareable code/templates. Do not copy the original author's accounts or private examples into your build.

## 4. Produce the first briefing

Use a call you approved. If no real call is available, use the labelled fixture and mark business-fit validation provisional. Do not invent a customer to make a test look real.

Resolve identities using the supplied company domain, role or other professional context. Read a calendar event first when the user asks for a specific scheduled call and the connection is authorized. Otherwise ask for the missing details. Booking answers are evidence of what the buyer said, not verified facts about their whole business.

Make the opening sound like you. Ground it in a relevant fact or something the buyer said, then invite confirmation. Avoid flattering claims, personal trivia and statements about what someone must feel. The call plan should adapt to the answer, not dictate a pitch regardless of fit.

Use [OUTPUT-SPEC.md](OUTPUT-SPEC.md). Show the actual file, not a description of what the agent would produce. Save evidence and run status before any optional self-delivery. Internal briefing contents must not be sent to the prospect.

## 5. Test and improve

Grade against [outcome.md](outcome.md) using [VALIDATION.md](VALIDATION.md). Read the brief and explain the opener, the three most important questions and the proposed next step. Click/check the factual sources, including the fact used in the opening.

Run the held-back example and failure cases. Record pass, fail or not tested with evidence. Fix failures and rerun, following the skill's maximum three build iterations before involving you in a scope or blocker decision.

The agent should produce a shorter, labelled limited-evidence brief when research is unavailable. Identity ambiguity is different: ask for clarification and avoid person-specific findings. Do not claim a disconnected calendar, blocked profile or stale source was verified.

## 6. Hand over and rehearse

Complete [LAUNCH.md](LAUNCH.md). Run a second request without repeating the business interview. Show the permanent output location and the source/gap sections. Record access requirements, costs if known and any limitations.

For a demo, use anonymized or fictional data: state the offer and call objective, show the opening and top questions, open one source, and explain one uncertainty the agent did not guess away.

The [next versions](NEXT-DIRECTIONS.md) cover post-call notes and draft follow-up, calendar-triggered prep, pipeline handoff and audio. They are separate improvements, not reasons to delay a useful pre-call agent.
