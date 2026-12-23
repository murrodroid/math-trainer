# Math Trainer

Explore [nine fields, 34 subjects and 144 mathematical skills](docs/skill-index.md). Start with **Linear algebra → Matrix decompositions → [Singular value decomposition](http://127.0.0.1:8080/reference/svd)**. Predict how a transformation stretches a circle, check the derivation and try it on paper. Or practise a whole subject without knowing which method comes next.

## Run locally

From the checkout, use uv with Python 3.11 or newer.

```sh
uv sync --locked
uv run app
```

**For a fresh test run**, use `uv run app --guest`. Guest progress lasts through page reloads. Ctrl+C removes the temporary database and leaves your regular practice history untouched. Use either `--guest` or `--db PATH`.

[Home](http://127.0.0.1:8080/) opens automatically. Add `--no-browser` to open it yourself. After setup you can also run `uv run --offline --locked app`. The app uses local files, binds to loopback and renders equations locally. No account or course archive is needed.

The theme follows your system setting until you choose one. Click or slide the sun and moon switch, or focus it and use Space, Enter or the arrow keys. This preference stays in your browser across normal and guest sessions.

**Press Ctrl+C once in the terminal to close the app.** In normal mode, wait for “Progress saved.” Run the same command with the same database to continue. Closing the browser alone leaves the local server running.

## Choose a way to practise

| Start from | What to do |
| --- | --- |
| [Learn](http://127.0.0.1:8080/learn) | Start from intuition, then read the rule, derivation, worked example and a common mistake. Follow connections between skills. |
| [Concepts](http://127.0.0.1:8080/concepts) | Predict what happens in a scenario. Think it through, use paper or type in the scratchpad, then compare the argument. |
| [Paper trainer](http://127.0.0.1:8080/trainer) | Calculate an update, projection or probability by hand. Check a number or compare on paper. |
| [Quizzes](http://127.0.0.1:8080/quizzes) | Try a question from memory. Reveal the principle, example or choices when you want them. Retry or follow a related skill. |
| [Mixed session](http://127.0.0.1:8080/session) | Mix skills across fields, return for a delayed check or spend 5, 10 or 20 minutes on staged applications. |

Use **Learn** inside a question to read the relevant explanation while you work. It opens beside the problem on wide screens and below the prompt on smaller screens. Open the full lesson in a new tab or close the panel with **Esc**. Your working stays in place. Opening Learn during a scored question [records help](docs/learning-design.md#reading-while-solving).

**Practise another** rotates through four problem types per skill with changing data. **Redo this problem** repeats the exact task without adding evidence. **Challenge me** asks for a harder argument or comparison. Every skill has a fifth problem reserved for a delayed check. The [practice plan](docs/superpowers/plans/2026-12-22-skill-practice.md) lists acceptance checks.

The [guided curriculum](docs/curriculum.md) also offers 16 lessons, 53 staged exercises, eight activities and 126 three-question quizzes. Retrying a quiz changes the position of the choices and keeps the questions for revision. Choose **Practise another** for fresh problems. Five additional interactive experiments appear across 20 linear algebra skills. Try [backpropagation](http://127.0.0.1:8080/?topic=backpropagation) to see how linear maps and the chain rule work together.

## Progress and privacy

One local learner uses each SQLite file. The default is `~/.math-trainer/practice.sqlite3`. Use `--db PATH` for a separate saved profile. Stop the app before copying or restoring the file. Keep backups outside the checkout.

The app saves each accepted practice action immediately. Resume unfinished exercises and quizzes from Home. Recorded help, stage results, lesson checks, quiz outcomes and review timing survive a restart. An open explanation stays available. A wrong answer still counts after resuming. Raw answers and scratchpad text are temporary and clear when leaving or reloading. Numerical checks use stated tolerances. The learner assesses proofs and reasoning against explicit criteria.

See [how practice works](docs/learning-design.md), [development and tests](docs/README.md), [parallel tasks and integration](docs/parallel-work.md) and [contributor instructions](AGENTS.md).
