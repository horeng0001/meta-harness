# Code Review Harness Example

This example shows a small Codex-friendly Harness package for structured code review. It uses Fan-out/Fan-in with explicit review lanes and deterministic `_workspace/` handoffs.

## Artifact Set

```text
docs/harness/code-review/team-spec.md
docs/harness/code-review/roles/security-reviewer.md
docs/harness/code-review/roles/performance-reviewer.md
docs/harness/code-review/roles/test-reviewer.md
_workspace/01_security_findings.md
_workspace/01_performance_findings.md
_workspace/01_test_findings.md
_workspace/02_integrated_review.md
```

## Good Prompt

```text
Build a reusable code review harness for this repository. Use Fan-out/Fan-in lanes for security, performance, and tests, then synthesize findings by severity.
```

## Run Prompt

```text
Use the code review harness to review this repository for architecture, security, performance, and test gaps. Preserve findings under _workspace and produce a final prioritized report.
```

