#!/usr/bin/env python3

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT_EXTENSIONS = {
  ".md",
  ".txt",
  ".json",
  ".yaml",
  ".yml",
  ".toml",
}


@dataclass(frozen=True)
class ExportItem:
  source: Path
  relative: Path
  category: str


def parse_args() -> argparse.Namespace:
  parser = argparse.ArgumentParser(
    description="Export Meta Harness handoff artifacts into a local Second Brain folder."
  )
  parser.add_argument(
    "--repo-root",
    default=str(ROOT),
    help="Repository root to export from. Defaults to this repository.",
  )
  parser.add_argument(
    "--brain-dir",
    default=os.environ.get(
      "HARNESS_BRAIN_DIR", str(Path.home() / ".connect-ai-brain")
    ),
    help="Second Brain destination folder. Defaults to ~/.connect-ai-brain.",
  )
  parser.add_argument(
    "--project-name",
    default="",
    help="Project name under 10_Wiki/Projects. Defaults to the repo folder name.",
  )
  parser.add_argument(
    "--dry-run",
    action="store_true",
    help="Print what would be exported without writing files.",
  )
  parser.add_argument(
    "--no-workspace",
    action="store_true",
    help="Skip _workspace even when it exists.",
  )
  parser.add_argument(
    "--git-commit",
    action="store_true",
    help="Commit exported changes in the Second Brain git repository.",
  )
  parser.add_argument(
    "--git-push",
    action="store_true",
    help="Push the Second Brain repository after committing. Never force-pushes.",
  )
  parser.add_argument(
    "--commit-message",
    default="Export Meta Harness handoff",
    help="Commit message for --git-commit.",
  )
  return parser.parse_args()


def slugify(value: str) -> str:
  chars: list[str] = []
  for char in value.lower():
    if char.isalnum():
      chars.append(char)
    elif char in {"-", "_", " ", "."}:
      chars.append("-")
  slug = "".join(chars).strip("-")
  while "--" in slug:
    slug = slug.replace("--", "-")
  return slug or "project"


def is_probably_text(path: Path) -> bool:
  if path.suffix.lower() not in TEXT_EXTENSIONS:
    return False
  try:
    chunk = path.read_bytes()[:1024]
  except OSError:
    return False
  return b"\0" not in chunk


def iter_files(root: Path, include_workspace: bool) -> list[ExportItem]:
  items: list[ExportItem] = []

  for relative in [Path("AGENTS.md"), Path("README.md"), Path("docs/SETUP.md")]:
    source = root / relative
    if source.is_file() and is_probably_text(source):
      items.append(ExportItem(source=source, relative=relative, category="handoff"))

  harness_root = root / "docs" / "harness"
  if harness_root.is_dir():
    for source in sorted(harness_root.rglob("*")):
      if source.is_file() and is_probably_text(source):
        items.append(
          ExportItem(
            source=source,
            relative=source.relative_to(root),
            category="harness",
          )
        )

  workspace_root = root / "_workspace"
  if include_workspace and workspace_root.is_dir():
    for source in sorted(workspace_root.rglob("*")):
      if source.is_file() and is_probably_text(source):
        items.append(
          ExportItem(
            source=source,
            relative=source.relative_to(root),
            category="workspace",
          )
        )

  return items


def destination_for(project_root: Path, item: ExportItem) -> Path:
  if item.category == "harness":
    return project_root / "harness" / item.relative
  if item.category == "workspace":
    return project_root / "workspace" / item.relative
  return project_root / "handoff" / item.relative


def sha256_file(path: Path) -> str:
  digest = hashlib.sha256()
  with path.open("rb") as handle:
    for chunk in iter(lambda: handle.read(1024 * 1024), b""):
      digest.update(chunk)
  return digest.hexdigest()


def copy_items(
  items: list[ExportItem],
  project_root: Path,
  repo_root: Path,
  dry_run: bool,
) -> list[dict[str, object]]:
  manifest_files: list[dict[str, object]] = []
  for item in items:
    destination = destination_for(project_root, item)
    manifest_files.append(
      {
        "source": item.relative.as_posix(),
        "destination": destination.relative_to(project_root).as_posix(),
        "category": item.category,
        "bytes": item.source.stat().st_size,
        "sha256": sha256_file(item.source),
      }
    )
    if dry_run:
      print(f"Would export {item.relative.as_posix()} -> {destination}")
      continue
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(item.source, destination)

  if not items:
    print(f"No exportable files found under {repo_root}")
  return manifest_files


def write_index(
  project_root: Path,
  project_name: str,
  repo_root: Path,
  manifest_files: list[dict[str, object]],
  generated_at: str,
  dry_run: bool,
) -> None:
  categories: dict[str, list[dict[str, object]]] = {}
  for file_entry in manifest_files:
    categories.setdefault(str(file_entry["category"]), []).append(file_entry)

  lines = [
    f"# {project_name} Harness Export",
    "",
    f"- Generated: `{generated_at}`",
    f"- Source repository: `{repo_root}`",
    f"- Exported files: `{len(manifest_files)}`",
    "",
    "## Files",
    "",
  ]
  for category in ["handoff", "harness", "workspace"]:
    entries = categories.get(category, [])
    lines.append(f"### {category.title()}")
    lines.append("")
    if not entries:
      lines.append("- No files exported.")
    else:
      for entry in entries:
        lines.append(f"- `{entry['source']}` -> `{entry['destination']}`")
    lines.append("")

  if dry_run:
    print(f"Would write {project_root / 'index.md'}")
    return
  project_root.mkdir(parents=True, exist_ok=True)
  (project_root / "index.md").write_text("\n".join(lines), encoding="utf-8")


def write_manifest(
  project_root: Path,
  project_name: str,
  repo_root: Path,
  brain_dir: Path,
  manifest_files: list[dict[str, object]],
  generated_at: str,
  dry_run: bool,
) -> None:
  manifest = {
    "project": project_name,
    "source_repository": str(repo_root),
    "brain_dir": str(brain_dir),
    "generated_at": generated_at,
    "file_count": len(manifest_files),
    "files": manifest_files,
  }
  if dry_run:
    print(f"Would write {project_root / 'manifest.json'}")
    return
  project_root.mkdir(parents=True, exist_ok=True)
  (project_root / "manifest.json").write_text(
    json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
  )


def write_raw_receipt(
  brain_dir: Path,
  project_slug: str,
  project_name: str,
  manifest_files: list[dict[str, object]],
  generated_at: str,
  dry_run: bool,
) -> Path:
  today = datetime.now().strftime("%Y-%m-%d")
  receipt = brain_dir / "00_Raw" / today / f"{project_slug}-harness-export.md"
  lines = [
    f"# {project_name} Harness Export Receipt",
    "",
    f"- Generated: `{generated_at}`",
    f"- Exported files: `{len(manifest_files)}`",
    "",
    "## Sources",
    "",
  ]
  if manifest_files:
    for entry in manifest_files:
      lines.append(f"- `{entry['source']}`")
  else:
    lines.append("- No files exported.")

  if dry_run:
    print(f"Would write {receipt}")
    return receipt
  receipt.parent.mkdir(parents=True, exist_ok=True)
  receipt.write_text("\n".join(lines) + "\n", encoding="utf-8")
  return receipt


def run_git(args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
  return subprocess.run(
    ["git", *args],
    cwd=str(cwd),
    text=True,
    encoding="utf-8",
    capture_output=True,
    check=False,
  )


def git_commit_and_push(brain_dir: Path, message: str, push: bool) -> None:
  if not (brain_dir / ".git").exists():
    raise SystemExit(
      f"Second Brain folder is not a git repository: {brain_dir}\n"
      "Run git init and configure a remote first, or omit --git-commit."
    )

  status = run_git(["status", "--porcelain"], brain_dir)
  if status.returncode != 0:
    raise SystemExit(status.stderr.strip() or "git status failed")
  if not status.stdout.strip():
    print("No Second Brain git changes to commit.")
    return

  add = run_git(["add", "."], brain_dir)
  if add.returncode != 0:
    raise SystemExit(add.stderr.strip() or "git add failed")

  commit = run_git(["commit", "-m", message], brain_dir)
  if commit.returncode != 0:
    raise SystemExit(commit.stderr.strip() or "git commit failed")
  print(commit.stdout.strip())

  if not push:
    return

  branch = run_git(["rev-parse", "--abbrev-ref", "HEAD"], brain_dir)
  if branch.returncode != 0:
    raise SystemExit(branch.stderr.strip() or "git branch detection failed")
  branch_name = branch.stdout.strip() or "main"
  push_result = run_git(["push", "-u", "origin", branch_name], brain_dir)
  if push_result.returncode != 0:
    raise SystemExit(push_result.stderr.strip() or "git push failed")
  print(push_result.stdout.strip())


def main() -> int:
  args = parse_args()
  repo_root = Path(args.repo_root).expanduser().resolve()
  brain_dir = Path(args.brain_dir).expanduser().resolve()
  if not repo_root.exists():
    raise SystemExit(f"Repository root does not exist: {repo_root}")

  project_name = args.project_name.strip() or repo_root.name
  project_slug = slugify(project_name)
  project_root = brain_dir / "10_Wiki" / "Projects" / project_slug
  generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

  items = iter_files(repo_root, include_workspace=not args.no_workspace)
  manifest_files = copy_items(items, project_root, repo_root, args.dry_run)
  write_index(
    project_root,
    project_name,
    repo_root,
    manifest_files,
    generated_at,
    args.dry_run,
  )
  write_manifest(
    project_root,
    project_name,
    repo_root,
    brain_dir,
    manifest_files,
    generated_at,
    args.dry_run,
  )
  receipt = write_raw_receipt(
    brain_dir,
    project_slug,
    project_name,
    manifest_files,
    generated_at,
    args.dry_run,
  )

  if args.dry_run:
    print(f"Dry run complete. {len(manifest_files)} files would be exported.")
    return 0

  if args.git_push and not args.git_commit:
    raise SystemExit("--git-push requires --git-commit")
  if args.git_commit:
    git_commit_and_push(brain_dir, args.commit_message, push=args.git_push)

  print(f"Exported {len(manifest_files)} files to {project_root}")
  print(f"Wrote raw receipt to {receipt}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
