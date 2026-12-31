# Development Workflow

## 1. Refresh and establish the baseline

At the start of every session:

1. Read `AGENTS.md`, `PROJECT_SCOPE.md`, `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, `DEVELOPMENT_WORKFLOW.md`, and `IMPLEMENTATION_ROADMAP.md`.
2. Read the relevant README, changelog, research notes, source files, tests, and recent development-log entries.
3. Refresh GitHub: default branch and HEAD, recent commits, open issues/PRs, latest workflow runs for the exact HEAD, job results, and relevant artifacts.
4. Compare live facts with the status document; reconcile stale information before relying on it.
5. State the active task, acceptance criteria, known risks, and next safe action.

## 2. Capture and approve requirements

For new ideas or changes:
- Record the proposal in `IMPLEMENTATION_ROADMAP.md`.
- Define the user problem, expected experience, source data required, and whether the feature belongs in the integration, dashboard card, or both.
- Identify compatibility and privacy impacts.
- Separate confirmed API support from assumptions.
- Write acceptance criteria and tests before implementation.
- Ask for user approval when scope, behavior, or compatibility trade-offs are material.

## 3. Implement in a focused branch

- Use a descriptive branch for a coherent task.
- Keep each change set focused and reviewable.
- Preserve stable integration identifiers and existing behavior.
- Add/update tests alongside code.
- Avoid logging full API responses or sensitive information.
- Update documentation and checklist entries in the same work cycle.

## 4. Validate

For integration code changes:
1. Run `python -m compileall -q custom_components/linq_shelley`.
2. Run `python -m pytest -q`.
3. Inspect failures and fix regressions before moving on.

For metadata, packaging, or release changes:
- Run HACS validation.
- Inspect the resulting repository layout and release contents.

For all changes:
- Check exact-commit GitHub Actions jobs.
- Distinguish automated results from physical Home Assistant verification.
- Do not use a passing result from another commit as evidence for the current one.

## 5. Reconcile documentation

Before ending a work cycle:
- Update `CURRENT_STATUS.md` with exact branch/commit and verified state.
- Append a dated `DEVELOPMENT_LOG.md` entry.
- Update `TASK_CHECKLIST.md` and the roadmap.
- Update README/changelog when user-facing behavior changes.
- Record blockers, unverified assumptions, and required user-side checks.

## 6. Release and handoff

- Release only after agreed acceptance criteria and CI gates pass.
- Preserve compatibility or document/test migrations.
- Provide a concise summary of changes, tests, exact commit/CI result, limitations, and next acceptance criterion.
- End every user-facing work response with a suggested chat title and a complete standalone copy-ready `Refresh memory — ...` handoff prompt.
