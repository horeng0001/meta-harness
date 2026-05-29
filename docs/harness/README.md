# Harness Output Specs

Generated harness-specific team specs and role briefs belong under `docs/harness/{domain}/`.

Repo-level version history for the meta-harness project lives in [CHANGELOG.md](../../CHANGELOG.md).

Start from the [orchestrator template](../../.agents/skills/harness/references/orchestrator-template.md) when you need a durable phase-and-handoff spec. Use the [AGENTS Authoring Guide](../../.agents/skills/harness/references/agents-md-guide.md) when the target repository needs short always-loaded repo guidance. See the [starter research example](starter-research/README.md) for a minimal concrete package that includes a team spec, one role brief, and `_workspace/` artifact mapping. See the [code review example](code-review/README.md) for a Codex-friendly Fan-out/Fan-in review package. See the [Second Brain sync example](second-brain-sync/README.md) when Harness artifacts need to travel into a local knowledge folder.

Typical generated files include:

- `docs/harness/{domain}/team-spec.md`
- `docs/harness/{domain}/roles/{role}.md`
- `_workspace/{phase}_{role}_{artifact}.md`

Generated `SKILL.md` files under `.agents/skills/` should start with YAML frontmatter containing at least `name` and `description`, followed by the markdown body.

Autonomous experiment workflows may additionally preserve deterministic run logs such as:

- `_workspace/experiments/{run}/results.tsv`
- `_workspace/experiments/{run}/baseline.md`
- `_workspace/experiments/{run}/final-summary.md`

Keep model-specific retries, shortcuts, and recovery heuristics in removable, rippable sections of the team spec or linked references instead of hard-wiring them into the core artifact contract.

This repository keeps `docs/harness/` as the canonical destination and includes docs-first examples for reference without shipping example skills in the canonical source tree.
