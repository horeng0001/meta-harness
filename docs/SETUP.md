# Setup and Handoff Notes

Use this file when opening this repository on another computer or in a fresh Codex session. It explains what was done, why this fork exists, and how to continue safely.

## Repository

- Personal GitHub repository: `https://github.com/horeng0001/meta-harness`
- Upstream source repository: `https://github.com/SaehwanPark/meta-harness`
- Local working repository on the original machine: `C:\Users\PC\OneDrive\문서\ai 에이전트\meta-harness`
- Current working branch: `main`
- Latest known local commit: `bf4af00 Add Codex quickstart and review harness example`

This repository is a personal fork/work copy of `SaehwanPark/meta-harness`. It is intended to be editable from multiple computers through the `horeng0001/meta-harness` GitHub repository. Do not open a pull request to `SaehwanPark/meta-harness` unless the goal is to contribute these changes upstream.

## What Happened

1. The original `revfactory/harness` project was reviewed and found to be Claude Code-oriented.
2. A local Codex-native conversion was created first, preserving the broad Harness idea while replacing Claude-specific runtime assumptions with Codex skills, docs, and file-based handoffs.
3. `SaehwanPark/meta-harness` was then identified as a better upstream-style Codex/portable base.
4. `SaehwanPark/meta-harness` was cloned locally, installed, tested, and adapted with useful pieces from the local Codex conversion.
5. A fork was created under `horeng0001/meta-harness` because the local GitHub account did not have write access to `SaehwanPark/meta-harness`.
6. The local changes were committed and pushed to `horeng0001/meta-harness` on `main`.

## Important Decision

The GitHub pull request screen may offer to create a PR from `horeng0001/meta-harness` back to `SaehwanPark/meta-harness`. That is not needed for the current goal.

The current goal is personal portability: keep this working version on the user's GitHub account so any computer can clone, edit, commit, and push it.

## Changes Added In This Fork

- Added a Codex quickstart:
  - `docs/compatibility/codex-quickstart.md`
- Expanded Codex compatibility notes:
  - `docs/compatibility/codex.md`
- Added a docs-first code review harness example:
  - `docs/harness/code-review/README.md`
  - `docs/harness/code-review/team-spec.md`
  - `docs/harness/code-review/roles/security-reviewer.md`
  - `docs/harness/code-review/roles/performance-reviewer.md`
  - `docs/harness/code-review/roles/test-reviewer.md`
- Updated top-level docs links:
  - `README.md`
  - `docs/harness/README.md`
- Improved Windows installer tests:
  - `scripts/test_install_harness.py`
- Avoided self-removal when installer source and destination resolve to the same Harness skill path:
  - `scripts/install_harness.py`

## Clone On Another Computer

Using GitHub Desktop:

1. Install GitHub Desktop.
2. Log in with the `horeng0001` GitHub account.
3. Choose `File -> Clone repository...`.
4. Select `horeng0001/meta-harness`.
5. Choose a local path such as:

```text
C:\Users\<name>\Documents\meta-harness
```

6. Click `Clone`.
7. Open the cloned folder in Codex.

Using the command line:

```powershell
git clone https://github.com/horeng0001/meta-harness.git
cd meta-harness
```

## What To Ask Codex After Cloning

Good first prompt:

```text
AGENTS.md, README.md, and docs/SETUP.md를 읽고 이 저장소 상태를 파악해줘. 이어서 작업할 준비를 해줘.
```

If working specifically on the Harness behavior:

```text
이 저장소의 .agents/skills/harness와 docs/harness를 읽고 Codex용 Harness 작업을 이어가자.
```

## Codex Skill Installation

This repository already tracks the portable shared Harness skill under:

```text
.agents/skills/harness/
```

For Codex native discovery on a machine, install a user-level Codex mirror from the repository root:

```powershell
python scripts\install_harness.py --scope user --layout codex --force
```

That creates or refreshes:

```text
~\.agents\skills\harness\
~\.codex\skills\harness\
```

Important: in this repository, `.codex` is currently a tracked placeholder file, not a directory. Do not assume clone will create `.codex/skills/harness` inside this repository. Use user-level install for Codex native discovery, and use project-level installs for separate target repositories that need their own Harness mirror.

## Normal Multi-Computer Workflow

On the computer where you are about to work:

```powershell
git pull origin main
```

After making changes:

```powershell
git status
git add <changed-files>
git commit -m "Describe the change"
git push origin main
```

When returning to another computer:

```powershell
git pull origin main
```

In GitHub Desktop, the same flow is:

1. `Fetch origin`
2. `Pull origin` if changes exist
3. Edit files
4. Commit
5. Push origin

## Validation

Before pushing meaningful changes, run:

```powershell
python scripts\validate_codex_port.py
python scripts\test_install_harness.py
python scripts\test_export_harness_brain.py
```

All three commands passed after the Codex quickstart, code review harness example, and Second Brain exporter were added.

## Second Brain Export

This fork includes a Connect AI-inspired export script for carrying Harness context into a local Second Brain folder:

```powershell
python scripts\export_harness_brain.py --brain-dir "$HOME\.connect-ai-brain"
```

It exports `AGENTS.md`, `README.md`, `docs/SETUP.md`, `docs/harness/`, and `_workspace/` if present. Git commit and push for the Second Brain are opt-in:

```powershell
python scripts\export_harness_brain.py --git-commit --git-push
```

The script never force-pushes.

## Upstream Notes

The remote setup after the fork is:

```text
origin   -> https://github.com/horeng0001/meta-harness.git
upstream -> https://github.com/SaehwanPark/meta-harness.git
```

Use `origin` for personal work. Use `upstream` only when intentionally syncing or preparing an upstream contribution.
