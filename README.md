# choose-model

Codex skill for selecting the least costly model and reasoning effort that can complete a task reliably.

The catalog distinguishes between discovery, planning, implementation, verification, and high-risk review. It also records the date and sources for each review to avoid recommendations based on outdated models.

## Installation

Copy the `choose-model` folder into the Codex skills directory:

```text
~/.codex/skills/choose-model
```

It can then be invoked with `$choose-model` or selected automatically when a model choice is needed.

## Maintenance

Account availability is checked against the current Codex model picker. Capabilities are verified only with official OpenAI documentation. The catalog is reviewed monthly or whenever a recommended model becomes unavailable.

## License

MIT
