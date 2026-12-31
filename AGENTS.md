# Repository Working Rules

These instructions apply to the entire Shelley SD60 School Lunches repository.

## Before starting work

1. Refresh the project context from `PROJECT_SCOPE.md`, `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, `DEVELOPMENT_WORKFLOW.md`, `IMPLEMENTATION_ROADMAP.md`, and `LINQ_API_RESEARCH.md`.
2. Read the relevant portions of `README.md`, `CHANGELOG.md`, implementation files, tests, and recent `DEVELOPMENT_LOG.md` entries.
3. Inspect the live GitHub state: default branch and HEAD, recent commits, open issues and pull requests, latest workflow runs for the current HEAD, job-level results, and artifacts when relevant.
4. Treat repository files and live GitHub results as authoritative over old chat summaries. Record discrepancies instead of silently reconciling them.
5. Identify the active task, its acceptance criteria, outstanding risks, and the next safe step before changing code.

## During work

- Keep changes scoped to the agreed task. Do not introduce unrelated refactors.
- Do not invent LINQ API behavior, menu labels, school data, or Home Assistant behavior. Separate observed facts, test fixtures, and hypotheses.
- Preserve the integration domain `linq_shelley` and existing entity/configuration compatibility unless an explicitly approved migration is designed and tested.
- Add or update regression tests for behavior changes, parser changes, API handling, entity behavior, and compatibility fixes.
- Update affected documentation and checklists in the same work cycle as the implementation or discovery.
- Record meaningful implementation decisions, limitations, test results, and user validation needs in `DEVELOPMENT_LOG.md` and `CURRENT_STATUS.md`.
- Do not expose credentials, personal data, or unnecessary raw API payloads in logs, fixtures, documentation, or diagnostics.

## Validation and evidence

- Run Python compilation and the full pytest suite for code changes; run HACS validation when repository structure, metadata, or release packaging changes.
- Use the GitHub Actions result for the exact commit being evaluated. A passing older run does not validate a newer commit.
- Distinguish automated tests, static checks, live LINQ observations, and physical Home Assistant tests.
- Never describe a feature as verified on a real Home Assistant installation unless that test actually occurred.
- Do not claim a CI run, release, deployment, or user-side test succeeded without evidence.

## Continuity and handoff

Every work session must leave the repository resumable:
- update current status and the task checklist;
- append a dated development-log entry;
- record the exact branch, commit, workflow run, and result when applicable;
- state the active task, remaining blockers, next action, and next acceptance criterion;
- provide a suggested next chat title and a complete copy-ready `Refresh memory — ...` handoff prompt in the user-facing response.

## Release discipline

- Keep version metadata, changelog, README, and release notes consistent.
- Do not publish or tag a release until the agreed acceptance criteria and required CI gates pass.
- Avoid breaking existing entity IDs, config entries, or dashboards; document any unavoidable migration before implementation.
