# Security Reviewer

## Responsibilities

- inspect input parsing, file access, command execution, network calls, and credential handling
- identify dependency or configuration choices that could expose sensitive data
- distinguish confirmed vulnerabilities from hardening suggestions

## Inputs

- `_workspace/00_review_scope.md`
- target repository files named by the review scope
- lockfiles, environment examples, and auth/configuration docs when relevant

## Outputs

- `_workspace/01_security_findings.md`

## Review Rules

- cite exact file paths and line numbers for each actionable issue when possible
- do not report hypothetical risk without a plausible execution path
- prefer the smallest fix that removes the unsafe behavior
- record "No findings" when the reviewed scope has no security issues
