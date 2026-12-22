# Parallel tasks in one checkout

Use one task branch per implementation and one integrator. Everyone shares the checkout, index and current branch. Only the integrator switches branches, stages files, commits, integrates or publishes. Authors can work and run focused tests concurrently.

## Start together

1. Inspect `git status --short --branch`, `git branch -vv` and `git remote -v`. Preserve existing edits. Fetch the intended main branch when connected and check for local or remote divergence. Start with a current local main that includes any unpublished work.
2. Name the branch after the change, such as `feat/study-hub`, `fix/quiz-score` or `docs/curriculum`. Run `git switch -c feat/study-hub main` once for a feature of that name. Record the base commit and assign exclusive paths before writing. Give shared files such as the validator, lesson registry, app routes, plan and curriculum to the integrator. Agree on interfaces and sample inputs.
3. Each author writes a failing test, implements their part and reports files, checks, assumptions and unresolved issues. If two people need the same file, hand it over explicitly or send the integrator a proposed change. Use distinct temporary databases and browser ports. Keep scratch work in ignored paths.
4. Ask a reviewer who did not author each topic to check the teaching approach and calculations. Have an independent reviewer check the joined workflow. Resolve material issues and retain any limitations in the handoff.

## Finish locally

After the authors stop editing, inspect all changes. Run the focused checks, validate content, exercise the browser paths and update the documentation. Stage agreed files explicitly. Inspect `git diff --cached` and run `git diff --cached --check` before committing. Keep related commits on the task branch.

Run [the integration script](../scripts/finish-task) from the task branch.

```sh
./scripts/finish-task
```

It requires a clean checkout, checks ancestry and whitespace, validates release coverage and runs the full local test suite. It rechecks the branch, both revisions and the checkout, then fast-forwards local main to the exact tested commit. A failed check leaves main unchanged. If main advanced, incorporate those changes on the task branch, review the result and run the script again. Preserve the task branch for reference.

## Publish when authorised

Confirm the remote URL and run `git ls-remote origin refs/heads/main`. Verify that the observed remote commit is an ancestor of the tested main. If it moved unexpectedly, fetch and inspect before continuing. Use one ordinary `git push origin main:main` for the whole implementation. Compare `git rev-parse main` to a fresh `git ls-remote origin refs/heads/main`. A rejection needs investigation. Never force-push over new work.
