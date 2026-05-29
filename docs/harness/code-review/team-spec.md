# Code Review Team Spec

## Goal

Produce a prioritized code review report by splitting evidence collection into narrow review lanes, then synthesizing the findings into one actionable final artifact.

## Pattern

Fan-out/Fan-in.

## Roles

| Role | Responsibility | Writes |
| --- | --- | --- |
| `security-reviewer` | checks input handling, secret exposure, auth boundaries, dependency risk, and unsafe execution paths | `_workspace/01_security_findings.md` |
| `performance-reviewer` | checks hot paths, repeated I/O, unnecessary concurrency limits, memory pressure, and avoidable blocking work | `_workspace/01_performance_findings.md` |
| `test-reviewer` | checks missing behavioral coverage, fragile assertions, untested failure modes, and validation gaps | `_workspace/01_test_findings.md` |
| `review-integrator` | merges lane findings, removes duplicates, orders issues by severity, and names residual risk | `_workspace/02_integrated_review.md` |

## Workflow

### Phase 1: Scope

- Capture the review target, changed files, test command, and user priorities in `_workspace/00_review_scope.md`.
- If the request is broad, limit the first pass to files changed by the current task or branch.

### Phase 2: Fan-out Review

- Run the security lane and write `_workspace/01_security_findings.md`.
- Run the performance lane and write `_workspace/01_performance_findings.md`.
- Run the test lane and write `_workspace/01_test_findings.md`.
- Each lane should cite file paths and line numbers when possible.

### Phase 3: Fan-in Synthesis

- Read the scope and all lane artifacts.
- Remove duplicate findings.
- Write `_workspace/02_integrated_review.md` with findings ordered by severity, followed by open questions and validation notes.

## Finding Format

Each finding should include:

- severity: `P0`, `P1`, `P2`, or `P3`
- file and line reference when available
- observed behavior or risk
- why it matters
- smallest practical fix

## Failure Policy

- If the repository cannot be built or tested, preserve the command and error output in the final review instead of assuming coverage.
- If a lane finds no issues, write a short "No findings" note so the integrator can distinguish clean coverage from skipped work.
- If scope is ambiguous, finish the scope artifact first and ask for the missing decision before reviewing unrelated surfaces.

## Validation

- Every lane writes exactly one named artifact.
- The integrated review references the lane artifacts it used.
- The final finding list starts with concrete bugs or risks, not summary prose.
