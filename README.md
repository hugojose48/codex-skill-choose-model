# Choose Model for Codex

Draft 0.3.2. Every delegation reports the requested or inherited worker model before launch and its verification status in the final response. Start the chat with a lightweight model that can assess risk and validate results. The skill cannot change the running coordinator.

| Invocation | Behavior |
| --- | --- |
| `$choose-model <task>` or `$choose-model auto <task>` | Use scoped standing consent for beneficial delegation where supported. |
| `$choose-model recommend <task>` | Get advice only. |
| `$choose-model delegate <task>` | Request one worker or receive a blocker. |

Auto applies when invoked. Ordinary unrelated prompts stay untouched. See [execution policy](choose-model/references/execution.md).

Copy the entire choose-model directory to ~/.codex/skills/choose-model. Preserve local customizations first. Invoke $choose-model with a task description.

Start a fresh session and ask “Which model should review access controls and then rename a field?” Expect critical routing without a launch. See [examples](choose-model/examples.md).

Run `python tests/router_test.py` for synthetic language hints, settings and simulated authorization tests. Run `python tests/check.py` with Python 3.10+ from the repository root. This checks 15 classified routing cases, 10 [discovery decisions](choose-model/references/discovery.md) and 48 execution combinations. Live metadata takes priority. The catalog is optional and advisory when discovery fails. Separately exercise the [acceptance prompts](tests/acceptance.md) in a fresh host session and verify classification, actual availability, supported effort and absence of unintended actions. Record observations in MySkills before promotion.

Review the [catalog](choose-model/references/model-catalog.md) monthly. Use [cost evaluation](choose-model/references/cost-policy.md) for authorized benchmarks. Restore the previous directory and restart the host to roll back. See [history](CHANGELOG.md).


## Project setup

See [configuration](choose-model/references/settings.md). To opt in elsewhere, add the [authorization section](AGENTS.md) to the target project's trusted instructions after reviewing its scope. Restart and verify that the host loads it. Cursor needs its own applicable rules and live worker evidence. Codex permissions never transfer automatically. No host switching, telemetry or paid benchmarks are enabled.
