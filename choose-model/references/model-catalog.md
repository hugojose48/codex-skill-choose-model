# Codex model catalog

- `last_reviewed`: 2026-09-06
- `availability_source`: user-provided Codex model picker and current host model metadata
- `official_capability_source`: https://developers.openai.com/api/docs/models
- `official_5_5_source`: https://developers.openai.com/api/docs/models/gpt-5.5
- `official_5_4_mini_source`: https://developers.openai.com/api/docs/models/gpt-5.4-mini

This catalog describes models currently visible in the user's Codex plan. The public API catalog can contain additional models that are not available in the user's Codex picker; do not recommend those as directly selectable until account availability is confirmed.

## Available models

| Codex model | Role | Best fit | Default effort | Avoid as default when |
|---|---|---|---|---|
| `gpt-5.6-luna` | Economy | Repository discovery, summaries, routine commands, mechanical edits, narrow tests, and high-volume well-specified work | `low`; use `medium` for bounded coding | Requirements are ambiguous, several systems interact, or failure is costly |
| `gpt-5.6-terra` | Balanced default | Normal planning, feature development, refactoring, debugging, code review, and multi-tool execution | `medium`; use `high` for difficult debugging | The task is trivial enough for Luna or demands maximum reliability |
| `gpt-5.6-sol` | Highest-reliability available | Architecture, complex planning, hard bugs, migrations, security/privacy review, and high-stakes correctness | `high`; use `xhigh` only for exceptionally hard work | Work is routine or highly repetitive |
| `gpt-5.5` | Proven previous-generation fallback | Complex tool-heavy or long-context work when a 5.6 model is unavailable or a measured regression justifies it | `medium` or `high` | A 5.6 model works reliably; it is older and not the economical default |
| `gpt-5.4-mini` | Small legacy fallback | Simple coding, computer-use, or subagent work when Luna is unavailable or a benchmark favors it | `low` or `medium` | Luna is available and performs the task reliably |

Official documentation describes Sol as a flagship model for complex professional work, Terra as balancing intelligence and cost, and Luna as optimized for cost-sensitive workloads. It describes GPT-5.5 as a flagship for complex professional work and GPT-5.4 Mini as a faster, efficient model for coding, computer use, subagents, and high-volume workloads.

## Phase routing

| Phase | Normal choice | Escalated choice |
|---|---|---|
| Inventory, search, summarization | Luna `low` | Terra `medium` if synthesis is ambiguous |
| Work plan | Terra `medium` | Sol `high` for architecture, migrations, or high stakes |
| Small, mechanical implementation | Luna `low` or `medium` | Terra `medium` after a reasoning failure |
| Feature development and refactoring | Terra `medium` | Sol `high` for cross-cutting or risky changes |
| Routine test execution and formatting | Luna `low` | Terra `medium` when failures need diagnosis |
| Difficult debugging and root-cause analysis | Terra `high` | Sol `high` or `xhigh` after a well-scoped failed attempt |
| Security, privacy, destructive migrations, or medically consequential review | Sol `high` | Sol `xhigh` when complexity demonstrably requires it |

For a single ordinary development task, prefer Terra for both planning and execution to avoid duplicated context. Use Sol for the plan and Terra for execution only when the plan is genuinely difficult but the resulting steps are well bounded. Use Terra for the plan and Luna for execution when the steps are mechanical and independently verifiable.

## Update procedure

1. Capture the exact models visible in the user's current Codex picker or host model metadata. Do not infer subscription access from the public API catalog.
2. Fetch the official OpenAI model catalog and exact model pages from `developers.openai.com` or `platform.openai.com`.
3. Update roles only when current first-party evidence supports the change. Record uncertainty instead of inventing benchmark rankings.
4. Add newly available models only after both identity and user access are confirmed. Mark missing models as `unavailable` with a `last_seen` date before removing them on a later review.
5. Update `last_reviewed` and source URLs. Validate the skill, synchronize the installed copy, and commit only material changes.
6. In the maintenance report, list added, changed, unavailable, and unchanged models. If nothing changed, do not create an empty commit.

Reasoning-effort names can differ between the API and Codex surfaces. Use the values exposed by the current Codex host; if a recommended effort is unavailable, select the closest lower effort first.
