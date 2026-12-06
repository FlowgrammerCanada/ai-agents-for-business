---
name: error-reproduction
description: Use when a real output differs from the expected behavior.
---

> This file is for your AI, you don't need to read it.

# Reproduce and Isolate an Agent Error

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Freeze the baseline: role version, active request, allowed inputs, model/tool context if known, observable failure and known-good comparison. Do not rewrite the prompt before capturing a failing example.
2. Trace the first boundary where expectation and evidence differ: source access, task interpretation, instruction conflict, generation, or grader. Write one hypothesis and the smallest evidence check that would invalidate it.
3. Propose one bounded change to the actual failing boundary. If a tool or missing source explains the issue, do not expand role permissions to make an unrelated test pass.

## Check before saving

- Reproduction and diagnosis are distinct; unknown root cause remains a hypothesis.
- Candidate is separate from live role and has an exact revert target.

## Method reference

Adapted as a text-only workflow from [Superpowers systematic debugging](https://github.com/openai/plugins/blob/main/plugins/superpowers/skills/systematic-debugging/SKILL.md) concepts. No plugin or debugging commands are bundled.
