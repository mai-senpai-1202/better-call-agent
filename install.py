#!/usr/bin/env python3
"""Install better-call-agent into a local agent's skills directory.

Standard library only. No network access, no dependencies, no telemetry.
Clone the repository first, then run this script from the clone:

    python3 install.py --check-only          # detect platforms, write nothing
    python3 install.py                       # install for detected platforms
    python3 install.py --target claude       # install for one platform
    python3 install.py --dest ~/some/skills/better-call-agent
    python3 install.py --uninstall --target claude
    python3 install.py --dry-run             # print what would happen

An existing installation is never silently overwritten: re-running without
--force reports it and leaves it untouched. Uninstall only removes a
directory that carries this installer's marker file.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

SKILL_NAME = "better-call-agent"
MARKER = ".better-call-agent-install.json"
SOURCE_ROOT = Path(__file__).resolve().parent

# Files and directories copied into the installed skill folder.
PAYLOAD_FILES = [
    "SKILL.md",
    "README.md",
    "README.zh-CN.md",
    "README.ja.md",
    "README.fr.md",
    "README.ru.md",
    "README.es.md",
    "README.ar.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "install.py",
]
PAYLOAD_DIRS = ["jurisdictions", "playbooks", "examples", "evals", "assets", "scripts"]
SKIP_NAMES = {".git", "__pycache__", ".DS_Store", MARKER}

CURSOR_RULE = """---
description: Better Call Agent — legal skill, pick jurisdiction first
alwaysApply: false
---
<!-- better-call-agent:managed -->

For any legal question, first read `.better-call-agent/SKILL.md` and follow it:
ask the country/jurisdiction, then load only the matching file from
`.better-call-agent/jurisdictions/`, the relevant matter playbook from
`.better-call-agent/playbooks/`, and always
`.better-call-agent/playbooks/loophole-audit.md` +
`.better-call-agent/playbooks/citation-verification.md`. This is legal information and preparation
help, not a licensed lawyer.
"""

CODEX_BLOCK = """<!-- better-call-agent:begin -->
For legal questions, read `better-call-agent/SKILL.md` first and follow it:
confirm the country/jurisdiction, then load only the matching file from
`better-call-agent/jurisdictions/`, the relevant matter playbook, and always
`playbooks/loophole-audit.md` + `playbooks/citation-verification.md`.
This is legal information and preparation help, not a licensed lawyer.
<!-- better-call-agent:end -->
"""


def target_paths(home: Path, project: Path) -> dict[str, Path]:
    """Where each platform expects the skill folder."""
    return {
        "claude": home / ".claude" / "skills" / SKILL_NAME,
        "cursor": project / ".better-call-agent",
        "codex": project / SKILL_NAME,
        "agents": home / ".agents" / "skills" / SKILL_NAME,
    }


def detect(home: Path, project: Path) -> dict[str, bool]:
    """Local detection only: existing config dirs or binaries on PATH."""
    return {
        "claude": (home / ".claude").is_dir() or shutil.which("claude") is not None,
        "cursor": (project / ".cursor").is_dir() or shutil.which("cursor") is not None,
        "codex": (home / ".codex").is_dir()
        or (project / "AGENTS.md").is_file()
        or shutil.which("codex") is not None,
        "agents": (home / ".agents").is_dir(),
    }


def is_our_install(dest: Path) -> bool:
    marker = dest / MARKER
    if not marker.is_file():
        return False
    try:
        data = json.loads(marker.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return data.get("skill") == SKILL_NAME


def copy_payload(dest: Path) -> list[str]:
    copied: list[str] = []
    dest.mkdir(parents=True, exist_ok=True)
    for name in PAYLOAD_FILES:
        src = SOURCE_ROOT / name
        if src.is_file():
            shutil.copy2(src, dest / name)
            copied.append(name)
    for name in PAYLOAD_DIRS:
        src_dir = SOURCE_ROOT / name
        if not src_dir.is_dir():
            continue
        for src in sorted(src_dir.rglob("*")):
            if src.is_dir() or any(part in SKIP_NAMES for part in src.parts):
                continue
            rel = src.relative_to(SOURCE_ROOT)
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, out)
            copied.append(str(rel))
    return copied


def install_one(name: str, dest: Path, project: Path, force: bool, dry_run: bool) -> int:
    if dest.resolve() == SOURCE_ROOT:
        print(f"[{name}] destination is the source clone itself; nothing to do.")
        return 0
    if dest.is_symlink():
        print(f"[{name}] refusing to install through a symlink: {dest}", file=sys.stderr)
        return 1
    if dest.exists() and any(dest.iterdir()):
        if not force:
            kind = "existing installation" if is_our_install(dest) else "existing directory"
            print(f"[{name}] {kind} at {dest}; leaving it untouched (use --force to replace).")
            return 0
        if not is_our_install(dest):
            print(
                f"[{name}] refusing to overwrite {dest}: no installer marker, "
                "so it may not be ours. Move it aside yourself first.",
                file=sys.stderr,
            )
            return 1
        if dry_run:
            print(f"[{name}] would replace {dest}")
        else:
            shutil.rmtree(dest)
    if dry_run:
        print(f"[{name}] would install skill to {dest}")
        return 0
    copied = copy_payload(dest)
    marker = {"skill": SKILL_NAME, "target": name, "files": copied}
    (dest / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
    print(f"[{name}] installed {len(copied)} files to {dest}")

    if name == "cursor":
        rule = project / ".cursor" / "rules" / "better-call-agent.mdc"
        if rule.is_file() and "better-call-agent:managed" not in rule.read_text(
            encoding="utf-8", errors="replace"
        ) and not force:
            print(f"[cursor] rule file exists and is not ours; leaving it: {rule}")
        else:
            rule.parent.mkdir(parents=True, exist_ok=True)
            rule.write_text(CURSOR_RULE, encoding="utf-8")
            print(f"[cursor] wrote rule {rule}")
    if name == "codex":
        agents_md = project / "AGENTS.md"
        existing = agents_md.read_text(encoding="utf-8") if agents_md.is_file() else ""
        if "better-call-agent:begin" in existing:
            print("[codex] AGENTS.md already references the skill; leaving it.")
        else:
            sep = "" if not existing or existing.endswith("\n\n") else "\n"
            agents_md.write_text(existing + sep + CODEX_BLOCK, encoding="utf-8")
            print(f"[codex] added skill reference to {agents_md}")
    return 0


def uninstall_one(name: str, dest: Path, project: Path, dry_run: bool) -> int:
    if not dest.exists():
        print(f"[{name}] nothing installed at {dest}")
        return 0
    if dest.is_symlink() or not is_our_install(dest):
        print(
            f"[{name}] refusing to remove {dest}: no installer marker, "
            "so it may not be ours.",
            file=sys.stderr,
        )
        return 1
    if dry_run:
        print(f"[{name}] would remove {dest}")
        return 0
    shutil.rmtree(dest)
    print(f"[{name}] removed {dest}")
    if name == "cursor":
        rule = project / ".cursor" / "rules" / "better-call-agent.mdc"
        if rule.is_file() and "better-call-agent:managed" in rule.read_text(
            encoding="utf-8", errors="replace"
        ):
            rule.unlink()
            print(f"[cursor] removed rule {rule}")
    if name == "codex":
        agents_md = project / "AGENTS.md"
        if agents_md.is_file():
            text = agents_md.read_text(encoding="utf-8")
            start = text.find("<!-- better-call-agent:begin -->")
            end = text.find("<!-- better-call-agent:end -->")
            if start != -1 and end != -1:
                end += len("<!-- better-call-agent:end -->")
                cleaned = (text[:start] + text[end:]).rstrip() + "\n"
                agents_md.write_text(cleaned if cleaned.strip() else "", encoding="utf-8")
                print(f"[codex] removed skill reference from {agents_md}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install better-call-agent locally (stdlib only, no network)."
    )
    parser.add_argument("--check-only", action="store_true",
                        help="detect platforms and print install paths; write nothing")
    parser.add_argument("--target", choices=["claude", "cursor", "codex", "agents", "all"],
                        help="install for one platform (default: every detected platform)")
    parser.add_argument("--dest", type=Path,
                        help="install the skill folder to this exact path instead")
    parser.add_argument("--uninstall", action="store_true",
                        help="remove an installation made by this script")
    parser.add_argument("--force", action="store_true",
                        help="replace an existing installation made by this script")
    parser.add_argument("--dry-run", action="store_true",
                        help="print what would happen; write nothing")
    parser.add_argument("--home", type=Path, default=Path.home(),
                        help="home directory used for detection/paths (default: ~)")
    parser.add_argument("--project", type=Path, default=Path.cwd(),
                        help="project directory for Cursor/Codex (default: current dir)")
    args = parser.parse_args(argv)

    if not (SOURCE_ROOT / "SKILL.md").is_file():
        print("SKILL.md not found next to install.py; run it from a clone of the repo.",
              file=sys.stderr)
        return 1

    home, project = args.home.expanduser(), args.project.expanduser()
    paths = target_paths(home, project)
    found = detect(home, project)

    if args.check_only:
        for name in paths:
            state = "detected" if found[name] else "not detected"
            installed = " (installed)" if is_our_install(paths[name]) else ""
            print(f"{name}: {state} -> {paths[name]}{installed}")
        print("Nothing written (--check-only).")
        return 0

    if args.dest is not None:
        jobs = [("custom", args.dest.expanduser())]
    elif args.target == "all":
        jobs = list(paths.items())
    elif args.target:
        jobs = [(args.target, paths[args.target])]
    else:
        jobs = [(n, paths[n]) for n in paths if found[n]]
        if not jobs:
            print("No supported platform detected. Use --target or --dest, "
                  "or see the Install section of README.md.")
            return 1

    status = 0
    for name, dest in jobs:
        if args.uninstall:
            status |= uninstall_one(name, dest, project, args.dry_run)
        else:
            status |= install_one(name, dest, project, args.force, args.dry_run)
    if status == 0 and not args.uninstall and not args.dry_run:
        print("Done. Ask your agent a legal question; it should ask your "
              "country/jurisdiction first.")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
