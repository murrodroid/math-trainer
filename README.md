# Math Trainer

Pick a mathematical modelling topic, decide how you want to practise and check your reasoning one step at a time. Try [backpropagation](http://127.0.0.1:8080/?topic=backpropagation), [counting paths](http://127.0.0.1:8080/?topic=counting) or [conditional probability](http://127.0.0.1:8080/?topic=conditioning) after starting the app.

## Run locally

From the checkout, use uv with Python 3.11 or newer.

```sh
uv sync --locked
uv run --offline --locked app --no-browser
```

Open [Home](http://127.0.0.1:8080/). Omit `--no-browser` to open it automatically. After setup the app uses local files, binds to loopback and renders equations locally. No account or course archive is needed.

**Press Ctrl+C once in the terminal to close the app.** Wait for “Progress saved.” Run the same command with the same database to continue. Closing the browser alone leaves the local server running.

## Choose a way to practise

| Start from | What to do |
| --- | --- |
| [Learn](http://127.0.0.1:8080/learn) | Work through a short example. Answer a question and try changing a parameter where a demonstration is available. |
| [Concepts](http://127.0.0.1:8080/concepts) | Predict what happens in a scenario. Think it through, use paper or type in the scratchpad, then compare the argument. |
| [Paper trainer](http://127.0.0.1:8080/trainer) | Calculate an update, projection or probability by hand. Check a number or compare on paper. |
| [Quizzes](http://127.0.0.1:8080/quizzes) | Find a skill and try three questions with targeted hints. Retry or follow a related skill. |
| [Mixed session](http://127.0.0.1:8080/session) | Pick 5, 10 or 20 minutes. Choose a goal and method before seeing the reference. Revisit decisions after a delay. |

There are 15 topic lessons, 48 staged exercises, eight interactive activities and 80 quizzes with 240 questions. Six topic families support delayed review. The [curriculum](docs/curriculum.md) lists the available practice. The [knowledge map](docs/knowledge-map.md) covers a larger set of skills and teaching ideas. Its author notes include solutions.

## Progress and privacy

One local learner uses each SQLite file. The default is `~/.math-trainer/practice.sqlite3`. Use `--db PATH` for a separate learner or a disposable session. Stop the app before copying or restoring the file. Keep backups outside the checkout.

The app saves each accepted practice action immediately. Resume unfinished exercises and quizzes from Home. Recorded help, stage results, lesson checks, quiz outcomes and review timing survive a restart. An open explanation stays available. A wrong answer still counts after resuming. Raw answers and scratchpad text are temporary and clear when leaving or reloading. Numerical checks use stated tolerances. The learner assesses proofs and reasoning against explicit criteria.

See [how practice works](docs/learning-design.md), [development and tests](docs/README.md), [parallel tasks and integration](docs/parallel-work.md) and [contributor instructions](AGENTS.md).
