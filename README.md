# Math Trainer

Explore [nine fields, 41 subjects and 176 mathematical skills](docs/skill-index.md). Start with **Linear algebra → Matrix decompositions → [Singular value decomposition](http://127.0.0.1:8080/reference/svd)**. Predict how a transformation stretches a circle, check the derivation and try it on paper. Or practise a whole subject without knowing which method comes next.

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
| [Home](http://127.0.0.1:8080/) | Find a topic, pick an activity, resume work or see what is due for review. |
| [Learn](http://127.0.0.1:8080/learn) | Browse the complete reference. Start with the idea, jump to a derivation or follow an example. Choose whether to practise at the end. |
| [Intuition](http://127.0.0.1:8080/intuition) | Predict, explain or challenge a claim in words. Compare your reason with the explanation. |
| [Calculations](http://127.0.0.1:8080/calculations) | Solve a mathematical problem directly. Check a number or compare on paper, then assess setup and calculation separately. |

Open **More in this lesson** to jump to the techniques behind a skill’s practice questions. The same sections are available inside a question through **Learn**. The [coverage audit](docs/learn-audit.md) lists the gaps addressed for each of the original 144 skills. The [signal processing audit](docs/signal-learn-audit.md) covers the other 32 chapters.

In [Signal processing](http://127.0.0.1:8080/learn?field=signals), start with [digital sampling](http://127.0.0.1:8080/learn/signals/sampling), explore a [spectrogram](http://127.0.0.1:8080/learn/signals/stft) or look up a method such as [Kalman filtering](http://127.0.0.1:8080/learn/signals/kalman). The guide remembers the last chapter and your self-checks.

Every signal processing chapter has its own practice. Try [Kalman Intuition](http://127.0.0.1:8080/intuition?skill=signal-kalman) to reason about how much to trust a measurement, or [Kalman Calculations](http://127.0.0.1:8080/calculations?skill=signal-kalman) to work through the numbers. Each chapter rotates through eight calculation types, with eight sets of givens for each type. New numbers alone add no extra credit.

Try [least squares](http://127.0.0.1:8080/reference/orthogonal-fit). Move the prediction until the error is smallest, follow the derivation, then try the two practice tabs. Each tab keeps a separate question per topic. Switch topics with the searchable picker. Earlier bookmarks for Concepts and Paper trainer open the corresponding new tab.

[Calculations](http://127.0.0.1:8080/calculations) rotates through eight mathematical demands per skill and eight sets of givens for each. Across 176 skills that gives 1,408 types and 11,264 numerical examples. The [calculation audit](docs/calculation-audit.md) compares the original 144 skills before and after the expansion.

Try [least-squares regression in Intuition](http://127.0.0.1:8080/intuition?skill=line-fit). Choose **Another intuition question** to alternate between predictions and challenges. Each of the 176 skills has 20 positions in the rotation. The [117-skill audit](docs/intuition-audit.md) shows which generated examples share a reasoning task. Skips advance the rotation and leave your score alone.

Start a [modelling decision](http://127.0.0.1:8080/modelling) from Home or Intuition. Pick a method and stop after feedback, or solve the full case with the same givens. [Guided quizzes](http://127.0.0.1:8080/quizzes) combine choices and a calculation. [Mixed sessions](http://127.0.0.1:8080/session) offer unlabelled challenges, skill history and 5, 10 or 20 minutes of staged practice.

Use **Learn** inside a question to read the relevant explanation while you work. It opens beside the problem on wide screens and below the prompt on smaller screens. Open the full lesson in a new tab or close the panel with **Esc**. Your working stays in place. Opening Learn during a scored question [records help](docs/learning-design.md#reading-while-solving).

**Mix question types** rotates through four problem types per skill. **Redo this problem** repeats the exact task without adding evidence. **Challenge me** asks for a harder argument or comparison. Every skill has a fifth problem reserved for a delayed check. The [section map](docs/section-map.md) explains the learning choices.

The [guided curriculum](docs/curriculum.md) also offers 16 lessons, 53 staged exercises, eight activities and 126 three-question quizzes. Retrying a quiz changes the position of the choices and keeps the questions for revision. Choose **Practise another** for fresh problems. Five additional interactive experiments appear across 20 linear algebra skills. Try [backpropagation](http://127.0.0.1:8080/?topic=backpropagation) to see how linear maps and the chain rule work together.

## Progress and privacy

One local learner uses each SQLite file. The default is `~/.math-trainer/practice.sqlite3`. Use `--db PATH` for a separate saved profile. Stop the app before copying or restoring the file. Keep backups outside the checkout.

The app saves each accepted practice action immediately. Resume unfinished exercises and quizzes from Home. Recorded help, stage results, lesson checks, quiz outcomes and review timing survive a restart. An open explanation stays available. A wrong answer still counts after resuming. Raw answers and scratchpad text are temporary and clear when leaving or reloading. Numerical checks use stated tolerances. The learner assesses proofs and reasoning against explicit criteria.

See [how practice works](docs/learning-design.md), [development and tests](docs/README.md), [parallel tasks and integration](docs/parallel-work.md) and [contributor instructions](AGENTS.md).
