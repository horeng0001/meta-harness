# Codex Quickstart

Use this when you want Codex to discover Harness through the native Codex skill path.

## Install

From the Meta Harness repository root:

```powershell
python scripts\install_harness.py --scope user --layout codex --force
```

This installs:

```text
~/.agents/skills/harness/
~/.codex/skills/harness/
```

The shared `.agents` tree remains the canonical portable skill. The `.codex` mirror is for Codex native discovery.

## Build A Harness

Ask Codex:

```text
Use the Harness skill to build a reusable code review harness for this repository.
Create a short AGENTS.md pointer only if needed, a docs/harness/code-review/team-spec.md file, reusable specialist skills where they are justified, and deterministic _workspace handoff paths.
```

## Verify Generated Files

The exact files depend on the domain, but a small Codex harness should usually include:

```powershell
Test-Path .\AGENTS.md
Test-Path .\docs\harness
Test-Path .\.agents\skills
Test-Path .\_workspace
```

## Run A Sample Task

```text
Use the generated code review harness to review this repository for architecture, security, performance, and test gaps. Preserve lane findings under _workspace and produce a prioritized final report.
```

## Evolve The Harness

```text
Update the harness so future reviews also check documentation drift and stale setup instructions.
```

The harness should update the relevant team spec, skill references, or `AGENTS.md` pointer rather than adding one-off chat instructions.

