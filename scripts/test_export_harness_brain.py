#!/usr/bin/env python3

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "export_harness_brain.py"


def assert_true(condition: bool, message: str) -> None:
  if not condition:
    raise AssertionError(message)


def write(path: Path, text: str) -> None:
  path.parent.mkdir(parents=True, exist_ok=True)
  path.write_text(text, encoding="utf-8")


def main() -> int:
  with tempfile.TemporaryDirectory(prefix="harness-brain-export-") as tmp:
    tmp_root = Path(tmp)
    repo = tmp_root / "repo"
    brain = tmp_root / "brain"
    repo.mkdir()

    write(repo / "AGENTS.md", "# Agents\n")
    write(repo / "README.md", "# Demo\n")
    write(repo / "docs" / "SETUP.md", "# Setup\n")
    write(repo / "docs" / "harness" / "README.md", "# Harness\n")
    write(repo / "docs" / "harness" / "review" / "team-spec.md", "# Team\n")
    write(repo / "_workspace" / "01_findings.md", "# Findings\n")
    binary = repo / "_workspace" / "binary.bin"
    binary.parent.mkdir(parents=True, exist_ok=True)
    binary.write_bytes(b"\x00\x01\x02")

    dry_run = subprocess.run(
      [
        sys.executable,
        str(SCRIPT),
        "--repo-root",
        str(repo),
        "--brain-dir",
        str(brain),
        "--dry-run",
      ],
      text=True,
      encoding="utf-8",
      capture_output=True,
      check=False,
    )
    assert_true(dry_run.returncode == 0, dry_run.stderr)
    assert_true("Dry run complete" in dry_run.stdout, dry_run.stdout)
    assert_true(not brain.exists(), "Dry run should not create the brain folder")

    result = subprocess.run(
      [
        sys.executable,
        str(SCRIPT),
        "--repo-root",
        str(repo),
        "--brain-dir",
        str(brain),
      ],
      text=True,
      encoding="utf-8",
      capture_output=True,
      check=False,
    )
    assert_true(result.returncode == 0, result.stderr)

    project = brain / "10_Wiki" / "Projects" / "repo"
    assert_true((project / "index.md").exists(), "Missing index.md")
    assert_true((project / "manifest.json").exists(), "Missing manifest.json")
    assert_true((project / "handoff" / "docs" / "SETUP.md").exists(), "Missing setup export")
    assert_true(
      (project / "harness" / "docs" / "harness" / "review" / "team-spec.md").exists(),
      "Missing harness export",
    )
    assert_true(
      (project / "workspace" / "_workspace" / "01_findings.md").exists(),
      "Missing workspace export",
    )
    assert_true(
      not (project / "workspace" / "_workspace" / "binary.bin").exists(),
      "Binary file should be skipped",
    )

    raw_dir = brain / "00_Raw"
    receipts = list(raw_dir.glob("*/*-harness-export.md"))
    assert_true(len(receipts) == 1, "Missing raw export receipt")

    manifest = json.loads((project / "manifest.json").read_text(encoding="utf-8"))
    exported_sources = {entry["source"] for entry in manifest["files"]}
    assert_true(manifest["file_count"] == 6, f"Unexpected file count: {manifest['file_count']}")
    assert_true("docs/SETUP.md" in exported_sources, "SETUP missing from manifest")
    assert_true("_workspace/01_findings.md" in exported_sources, "Workspace missing from manifest")
    assert_true("_workspace/binary.bin" not in exported_sources, "Binary included in manifest")

  print("OK: Harness Second Brain export tests passed.")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
