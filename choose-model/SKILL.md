---
name: choose-model
description: Select the least costly currently available Codex model and reasoning effort that can reliably handle a task or task phase. Use when choosing a model, planning model-specific work, creating an authorized task or delegation, or reviewing the model catalog; do not interrupt an active task solely to switch models.
---

# Choose Model

Optimize for total successful work, including retries and review, rather than the lowest price or smallest model on a single turn.

## Select

1. Identify the phase: discovery, planning, implementation, verification, or high-risk review.
2. Estimate complexity, ambiguity, tool use, context size, reversibility, and cost of failure.
3. Read [references/model-catalog.md](references/model-catalog.md) when an exact model recommendation or override is needed.
4. Choose the least costly available model whose documented role covers the phase.
5. Start with the catalog's default effort. Raise effort only for a concrete reason; prefer clearer scope and acceptance criteria before increasing it.

Prefer one capable model for a cohesive task. Split phases across models only when separate tasks or delegated work are already authorized and the expected savings exceed the duplicated context and coordination cost.

## Escalate

Escalate one tier when any of these apply:

- The cheaper model failed once for a reasoning-related cause after receiving adequate context.
- The task crosses several subsystems, has unclear requirements, or requires difficult diagnosis.
- A wrong result could create security, privacy, financial, medical, legal, migration, or destructive-change risk.
- Independent review needs stronger reasoning than routine command execution.

Do not escalate merely because a task is long. Long, well-specified mechanical work can remain on an economical model.

## Respect execution boundaries

Model selection does not authorize creating a new task, spawning a subagent, changing external state, or switching the current task's model. Recommend the model in the current task unless the user has already authorized the mechanism needed to apply the choice. Never restart completed work just to use a different model.

## Keep the catalog current

Treat the user's current Codex model picker or current host model metadata as authoritative for account availability. Treat official OpenAI documentation as authoritative for published capabilities. API pricing is only a relative signal and may not match subscription usage limits.

Refresh the catalog when the user asks, when its `last_reviewed` date is more than 30 days old, when a selected model is unavailable, or during an authorized periodic maintenance run. Follow the update procedure in the catalog. Do not browse on every ordinary invocation while the catalog is fresh.
