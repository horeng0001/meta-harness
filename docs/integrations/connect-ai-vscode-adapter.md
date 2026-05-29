# Connect AI VS Code Adapter Plan

This plan describes how a future VS Code/Cursor extension can combine Connect AI-style UI ideas with Meta Harness without taking over Codex's coding role.

## Goal

Create a lightweight Harness dashboard that observes and triggers repository-local workflows:

- show `AGENTS.md`, `docs/SETUP.md`, and `docs/harness/` status
- show `_workspace/` handoff artifacts by phase
- run validation commands on demand
- export handoff files to a Second Brain folder on demand
- open generated role or team specs quickly

Codex remains the primary implementation agent. The adapter is a control panel and memory bridge.

## Non-Goals

- Do not auto-edit source files in the background.
- Do not auto-run arbitrary model-generated terminal commands.
- Do not force-push, reset, or resolve git conflicts automatically.
- Do not vendor Connect AI's monolithic extension runtime into this repository.

## Proposed Commands

| Command | Purpose |
| --- | --- |
| `Harness: Open Dashboard` | Open a webview summary of harness state. |
| `Harness: Export to Second Brain` | Run `scripts/export_harness_brain.py` with a selected brain directory. |
| `Harness: Run Validation` | Run repository validation commands and show results. |
| `Harness: Open Setup Notes` | Open `docs/SETUP.md`. |
| `Harness: Open Handoff Workspace` | Reveal `_workspace/` if present. |
| `Harness: Open Team Specs` | List `docs/harness/**/team-spec.md` files. |

## Data Contract

The adapter should read these files and directories:

```text
AGENTS.md
README.md
docs/SETUP.md
docs/harness/
_workspace/
scripts/export_harness_brain.py
```

The adapter may write only through explicit commands:

- Second Brain export files under the selected brain directory
- validation logs under `_workspace/validation/` if the user asks for persistent logs

## Dashboard Sections

1. **Repository Guidance**
   - `AGENTS.md`
   - `README.md`
   - `docs/SETUP.md`

2. **Harness Packages**
   - list `docs/harness/*/README.md`
   - list team specs and role briefs

3. **Handoffs**
   - list `_workspace/` artifacts
   - show last modified time and file size

4. **Validation**
   - `python scripts\validate_codex_port.py`
   - `python scripts\test_install_harness.py`
   - `python scripts\test_export_harness_brain.py`

5. **Second Brain**
   - selected brain path
   - last export manifest
   - export button

## Safety Rules

- Every command must show the exact script or git operation before running.
- Git push must be a separate explicit action.
- If a merge conflict or rejected push occurs, stop and show the exact git output.
- The adapter should use argv-style process execution, not shell string interpolation.
- The adapter should never delete repository files.

## Implementation Phases

### Phase 1: External Script Integration

- Run `scripts/export_harness_brain.py`.
- Show copied file count and manifest path.
- No automatic git operations.

### Phase 2: Read-Only Dashboard

- Render harness docs and `_workspace` artifact lists.
- Add links to open files in VS Code.

### Phase 3: Validation Runner

- Add buttons for known validation commands.
- Capture stdout and stderr into the UI.

### Phase 4: Optional Git Sync

- Add separate buttons for `git status`, `git commit`, and `git push` in the Second Brain folder.
- Do not combine commit and push unless the user explicitly chooses that combined action.

## Why This Shape

Connect AI's strongest idea is a local memory and agent dashboard. Meta Harness's strongest idea is a deterministic repo-local artifact contract. The adapter should connect those two strengths without weakening either one.
