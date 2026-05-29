# Connect AI Integration Notes

These notes summarize what is useful from `wonseokjung/connect-ai` and how to adapt it into Meta Harness without turning this repository into a VS Code extension clone.

## Source Reviewed

- Repository: `https://github.com/wonseokjung/connect-ai`
- Local analysis checkout: adjacent workspace folder `connect-ai`
- Reviewed commit: `b99f477`
- Reviewed files: `README.md`, `ARCHITECTURE.md`, `package.json`, `src/paths.ts`, `src/agents.ts`, and selected git/tool sections from `src/extension.ts`

The source repository is large and asset-heavy, so the local checkout was created as a sparse analysis clone. Keep it outside this repository and do not commit it into Meta Harness.

## What Connect AI Is Good At

Connect AI is a VS Code/Cursor extension centered on a local "Second Brain" folder, local model engines, a visual agent workspace, and GitHub-backed knowledge sync.

The useful ideas for Meta Harness are:

- a predictable local knowledge folder such as `~/.connect-ai-brain`
- a split between raw captures and structured wiki knowledge
- a visible agent/team dashboard for status and handoffs
- a project memory loader that reads repo guidance files before answering
- explicit local model configuration for Ollama or LM Studio
- git-backed portability for personal knowledge and handoff files

## Adopt

Adopt these concepts directly:

- **Second Brain export target:** Harness should be able to export `docs/SETUP.md`, `docs/harness/`, and `_workspace/` into a local knowledge folder.
- **Structured knowledge layout:** Preserve both raw receipts and structured project pages.
- **Project memory bootstrap:** Fresh sessions should read `AGENTS.md`, `README.md`, and `docs/SETUP.md` before continuing.
- **Dashboard mindset:** A future UI should show active harness state, task artifacts, validation status, and handoff files.

## Adapt

Adapt these ideas with safer defaults:

- **Git sync:** Connect AI treats git sync as a convenience feature. Meta Harness should make it opt-in, non-forceful, and easy to inspect.
- **Agent roles:** Connect AI presents named specialists in a visual office. Meta Harness should keep roles as docs and skills first, then let a UI render them.
- **Command execution:** Connect AI can execute generated commands. Meta Harness should keep command execution in Codex or an explicitly approved adapter, never as an automatic background behavior.
- **Knowledge injection:** Connect AI imports raw markdown and asks the model to structure it. Meta Harness should export deterministic files first, then allow optional model-assisted summarization later.

## Avoid

Do not copy these behaviors as defaults:

- automatic force-push or overwrite flows
- hidden terminal execution from a UI loop
- storing secrets or API tokens in exported handoff files
- depending on a single monolithic extension file as the primary runtime
- mixing personal memory, repo source code, and generated artifacts without a manifest

## Meta Harness Mapping

| Connect AI concept | Meta Harness counterpart |
| --- | --- |
| `~/.connect-ai-brain` | optional export destination for Harness handoffs |
| `00_Raw/` | raw export receipts and source snapshots |
| `10_Wiki/` | structured project pages and harness indexes |
| agent dashboard | future VS Code adapter over docs and `_workspace` |
| project memory loader | `AGENTS.md`, `README.md`, `docs/SETUP.md` bootstrap |
| auto git sync | explicit `scripts/export_harness_brain.py --git-commit --git-push` |

## Implemented In This Repository

The first safe integration layer is:

- [Second Brain Sync Harness](../harness/second-brain-sync/README.md)
- [Connect AI VS Code Adapter Plan](connect-ai-vscode-adapter.md)
- `scripts/export_harness_brain.py`
- `scripts/test_export_harness_brain.py`

This gives Codex and future UI tools a stable file contract before any extension-level integration is attempted.
