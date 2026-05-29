# Second Brain Sync Team Spec

## Goal

Export repository handoff knowledge into a local Second Brain folder while keeping source repository edits explicit, reviewable, and safe.

## Pattern

Pipeline.

## Roles

| Role | Responsibility | Writes |
| --- | --- | --- |
| `source-selector` | selects stable repo guidance and handoff files | export manifest entries |
| `exporter` | copies text files into the destination layout | `10_Wiki/Projects/{project}/` |
| `receipt-writer` | writes a raw export receipt and index | `00_Raw/YYYY-MM-DD/{project}-harness-export.md`, `index.md` |
| `sync-operator` | optionally commits and pushes the Second Brain repository | git history in the brain folder |

## Workflow

### Phase 1: Select

- Include `AGENTS.md`, `README.md`, `docs/SETUP.md`, and all text files under `docs/harness/`.
- Include `_workspace/` only if it exists.
- Skip binary files and unsupported file types.

### Phase 2: Export

- Preserve source-relative paths under the destination project folder.
- Write `manifest.json` with source path, destination path, size, and SHA-256 hash.
- Write `index.md` with a human-readable summary.

### Phase 3: Optional Git Sync

- If `--git-commit` is provided, commit changes in the Second Brain folder.
- If `--git-push` is provided, push the current branch without force.
- If git rejects the push, stop and report the git output.

## Validation

- `scripts/test_export_harness_brain.py` creates a temporary repository and verifies exported docs, workspace artifacts, manifest, and raw receipt.
- The exporter must pass without requiring a real Second Brain repository.
