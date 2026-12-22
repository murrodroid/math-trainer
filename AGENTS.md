# Working on Math Trainer

Start with the [documentation guide](docs/README.md) and [learning design](docs/learning-design.md). Read the relevant files below before changing behaviour or content. Inspect the checkout and preserve existing work. Check the plan checkboxes and existing files before assuming a feature is available.

| Task | Read next | Keep in sync |
| --- | --- | --- |
| Implement the app | [Initial plan](docs/superpowers/plans/2026-12-18-initial-app.md) and [exercise format](docs/exercise-format.md) | Tests, launch instructions, completed plan steps |
| Write or revise practice | [Curriculum](docs/curriculum.md), [sources](docs/sources.md), [authoring](docs/authoring.md) and [example](docs/examples/filter-fit.md) | Exercise format, bank checks and coverage |
| Change a learning rule | [Learning design](docs/learning-design.md) and [roadmap](docs/roadmap.md) | Affected plan steps, examples and tests |
| Plan a feature | [Roadmap](docs/roadmap.md) | Give an accepted change a linked plan and acceptance test |

## Preserve the learning experience

- Let the learner identify the goal, choose a method and justify the first step before revealing reference work. Hide answer-bearing titles, labels, source links and controls in these tasks.
- Paper is a complete way to practise. A blank digital draft says nothing about understanding. Retain the optional scratchpad.
- Check numerical answers deterministically. Let the learner compare reasoning against explicit criteria and valid alternatives. Distinguish choosing a method from carrying it out.
- Treat Machine Learning as a full application area. Tag the underlying maths separately so the same skill can recur in other settings.

## Sources and validation

Use the [source guide](docs/sources.md) for read-only access. Keep course files, copied questions, solution text, personal notes, account identifiers, credentials and practice histories out of this public repository. Commit original work and minimal academic references. Do not guess missing sources.

For docs, check relative links, examples and `git diff --cached --check`. For implementation, run the focused checks in the plan and the available full suite. Report what actually ran. Never mark a future task complete just because its design is documented.

## Parallel work and Git

Follow [parallel tasks in one checkout](docs/parallel-work.md). Assign disjoint files and one integrator. Have independent reviewers check the teaching decisions, calculations and combined behaviour. Use change-based branch prefixes such as `feat/`, `fix/`, `docs/` or `test/`. Finish on local main using [the tested fast-forward script](scripts/finish-task).

Keep each implementation focused. Use a short imperative subject that names the change and the method used, such as `feat: schedule practice by missed step` or `docs: plan practice through method selection`. Use concise branch names such as `feat/step-review` when a branch is needed.

Verify locally first. Make **one Git push per implementation** when publishing is authorised. Group its commits into that push, including related tests and documentation. Do not push individual files or intermediate steps. Check the destination and remote revision, preserve others’ changes and verify the published commit afterwards.
