# Second Brain Sync Harness

This harness package defines how Meta Harness exports repo guidance and handoff artifacts into a local Second Brain folder.

## Purpose

Make a cloned repository understandable on another computer by exporting stable handoff files into a structured knowledge folder.

## Source Files

The default export includes:

```text
AGENTS.md
README.md
docs/SETUP.md
docs/harness/**
_workspace/**
```

`_workspace/` is optional. If it does not exist, the exporter records that no workspace artifacts were found.

## Destination Layout

By default, `scripts/export_harness_brain.py` writes into:

```text
~/.connect-ai-brain/
  00_Raw/YYYY-MM-DD/{project}-harness-export.md
  10_Wiki/Projects/{project}/
    index.md
    manifest.json
    handoff/
    harness/
    workspace/
```

The script can also target another folder with `--brain-dir`.

## Safety Policy

- Export is explicit and local by default.
- Git commit and push are opt-in flags.
- The exporter never force-pushes.
- The exporter never deletes source repository files.
- Binary files are skipped.
- The manifest records copied files and hashes.

## Commands

Dry run:

```shell
python3 scripts/export_harness_brain.py --dry-run
```

Export to the default Second Brain:

```shell
python3 scripts/export_harness_brain.py
```

Export to a specific folder on Windows:

```powershell
python scripts\export_harness_brain.py --brain-dir "$HOME\.connect-ai-brain"
```

Commit and push from the Second Brain folder only when the folder is already a git repository with a configured remote:

```shell
python3 scripts/export_harness_brain.py --git-commit --git-push
```
