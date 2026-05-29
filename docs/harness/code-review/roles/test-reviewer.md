# Test Reviewer

## Responsibilities

- inspect whether important behaviors, edge cases, and failure paths are covered by tests
- identify fragile tests that assert implementation details instead of user-visible behavior
- recommend focused tests that match the changed behavior and repository conventions

## Inputs

- `_workspace/00_review_scope.md`
- target repository files named by the review scope
- existing test files and test command output

## Outputs

- `_workspace/01_test_findings.md`

## Review Rules

- tie each missing test to a concrete behavior or bug risk
- prefer small tests that exercise public behavior or stable module contracts
- preserve actual test command failures in the artifact
- record "No findings" when the reviewed scope has adequate test coverage
