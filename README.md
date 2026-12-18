# Math Trainer

Short, active practice in **Machine Learning**, **Machine Learning for Signal Processing (MLSP)** and **Dynamical Systems**.

Imagine a sensor whose readings need correcting. Yesterday you had reliable averages over a long recording. Today you only get one new observation at a time, and the sensor drifts. What should you optimise? Which information would you use? Would you still use yesterday’s method?

The trainer asks for a decision like that before revealing a formula. You can reason on paper or type a draft and compare one step at a time. A method you chose yourself and a calculation you carried out correctly count as separate achievements.

## Run locally

The first playable version includes one greenhouse calibration exercise. From the repository root, use uv with Python 3.11 or newer.

```sh
uv sync --locked
uv run --offline app --no-browser
```

Open [practice](http://127.0.0.1:8080/practice). Omit `--no-browser` to open it automatically. All maths renders locally.

Start **On paper** or choose **Type here** for an optional scratchpad. Commit your goal and method before comparing either. During work, check a decimal or choose **I have an answer** to compare on paper. The final breakdown separates self-review from numerical checks.

Leaving or reloading clears drafts and starts a fresh attempt. Saved progress, scheduling, further exercises and experiments are planned.

See the [development guide](docs/README.md#development-tools) for validation and browser tests.

## Start here

- [How a practice session works](docs/learning-design.md) covers the learning goals, feedback and review rules.
- [Initial implementation plan](docs/superpowers/plans/2026-12-18-initial-app.md) breaks the first release into testable changes.
- [First 30 exercises](docs/curriculum.md) maps methods, skills and experiments across the three areas.
- [Documentation guide](docs/README.md) includes source lookup, authoring, an original worked example and future features.
- [Agent instructions](AGENTS.md) explain how to contribute.

Private course materials are optional references for authors. Learners need only the included exercise bank.
