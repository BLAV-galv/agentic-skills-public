#!/usr/bin/env python3
"""Repo tooling for agentic-skills-public.

Subcommands:
  validate            Check every plugin and skill against the repo rules.
  validate PATH       Check one skill folder (for example a draft in staging/).
  catalog             Rewrite the skill tables in README.md from the skill files.
  catalog --check     Fail if README.md is out of date (used in CI).
  package NAME        Zip one skill folder into dist/NAME.zip for upload to claude.ai.

Needs Python 3.9+ and PyYAML.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
README = ROOT / "README.md"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED_WORDS = ("claude", "anthropic")
STATUSES = ("beta", "stable")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
CATALOG_START = "<!-- catalog:start -->"
CATALOG_END = "<!-- catalog:end -->"


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: Path | str, msg: str) -> None:
        self.errors.append(f"ERROR   {_rel(where)}: {msg}")

    def warn(self, where: Path | str, msg: str) -> None:
        self.warnings.append(f"WARNING {_rel(where)}: {msg}")

    def print(self) -> int:
        for line in self.warnings + self.errors:
            print(line)
        status = "FAILED" if self.errors else "passed"
        print(f"\nValidation {status}: {len(self.errors)} error(s), {len(self.warnings)} warning(s).")
        return 1 if self.errors else 0


def _rel(p: Path | str) -> str:
    try:
        return str(Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


def read_frontmatter(skill_md: Path) -> tuple[dict | None, str]:
    """Return (frontmatter dict or None, body text)."""
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, text
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        return None, text
    raw = parts[0][3:]
    body = parts[1].split("\n", 1)[1] if "\n" in parts[1] else ""
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError:
        return None, text
    return (data if isinstance(data, dict) else None), body


def check_name(where: Path, name: object, report: Report, label: str = "name") -> bool:
    if not isinstance(name, str) or not name:
        report.error(where, f"`{label}` is missing or not a string")
        return False
    ok = True
    if len(name) > MAX_NAME:
        report.error(where, f"`{label}` is {len(name)} characters; the limit is {MAX_NAME}")
        ok = False
    if not NAME_RE.match(name):
        report.error(where, f"`{label}` '{name}' must be kebab-case: a-z, 0-9 and single hyphens, no leading or trailing hyphen")
        ok = False
    for word in RESERVED_WORDS:
        if word in name:
            report.error(where, f"`{label}` '{name}' must not contain '{word}'")
            ok = False
    return ok


def validate_skill(folder: Path, report: Report) -> dict | None:
    """Validate one skill folder. Returns its frontmatter when readable."""
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        others = [p.name for p in folder.iterdir() if p.name.lower() == "skill.md"]
        if others:
            report.error(folder, f"found {others[0]}; the file name must be uppercase SKILL.md")
        elif (folder / "README.md").is_file():
            # A "coming soon" folder: README only, SKILL.md not published yet.
            check_name(folder, folder.name, report, "folder name")
            for f in sorted(folder.rglob("*")):
                if f.is_file() and f.name != "README.md":
                    report.error(f, "a coming-soon folder should hold only README.md until SKILL.md is added")
        else:
            report.error(folder, "no SKILL.md (or README.md for a coming-soon skill)")
        return None

    fm, _body = read_frontmatter(skill_md)
    if fm is None:
        report.error(skill_md, "frontmatter is missing or is not valid YAML between --- lines")
        return None

    name = fm.get("name")
    if check_name(skill_md, name, report) and name != folder.name:
        report.error(skill_md, f"`name` '{name}' must match its folder name '{folder.name}'")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        report.error(skill_md, "`description` is missing or empty")
    elif len(desc) > MAX_DESCRIPTION:
        report.error(skill_md, f"`description` is {len(desc)} characters; the limit is {MAX_DESCRIPTION}")

    meta = fm.get("metadata")
    version = meta.get("version") if isinstance(meta, dict) else None
    if version is None:
        report.warn(skill_md, "`metadata.version` is not set")
    status = meta.get("status") if isinstance(meta, dict) else None
    if status not in STATUSES:
        report.error(skill_md, f"`metadata.status` must be one of: {', '.join(STATUSES)}")

    if not (folder / "README.md").is_file():
        report.warn(folder, "no README.md introducing the skill")

    # No unresolved review markers anywhere in the skill folder.
    for f in sorted(folder.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".sh"}:
            continue
        for lineno, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "REVIEW:" in line:
                report.error(f, f"line {lineno}: unresolved REVIEW: marker")

    return fm


def load_json(path: Path, report: Report) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        report.error(path, "file is missing")
    except json.JSONDecodeError as exc:
        report.error(path, f"invalid JSON: {exc}")
    return None


def iter_skills():
    """Yield (plugin_dir, skill_dir) for every skill folder in the repo."""
    if not PLUGINS.is_dir():
        return
    for plugin in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        skills = plugin / "skills"
        if skills.is_dir():
            for skill in sorted(s for s in skills.iterdir() if s.is_dir()):
                yield plugin, skill


def validate_repo(report: Report) -> None:
    market = load_json(MARKETPLACE, report)
    listed: dict[str, str] = {}
    if market is not None:
        check_name(MARKETPLACE, market.get("name"), report, "name")
        if not isinstance(market.get("owner"), dict) or not market["owner"].get("name"):
            report.error(MARKETPLACE, "`owner.name` is required")
        for i, entry in enumerate(market.get("plugins") or []):
            pname, source = entry.get("name"), entry.get("source")
            if not isinstance(source, str) or ".." in source:
                report.error(MARKETPLACE, f"plugins[{i}] `source` must be a relative path without '..'")
                continue
            listed[pname] = source
            if not (ROOT / source).is_dir():
                report.error(MARKETPLACE, f"plugins[{i}] source '{source}' does not exist")

    plugin_dirs = sorted(p for p in PLUGINS.iterdir() if p.is_dir()) if PLUGINS.is_dir() else []
    for plugin in plugin_dirs:
        manifest_path = plugin / ".claude-plugin" / "plugin.json"
        if not manifest_path.is_file() and (plugin / "README.md").is_file():
            # A "coming soon" category: README only until its first skill is published.
            check_name(plugin, plugin.name, report, "folder name")
            if plugin.name in listed:
                report.error(MARKETPLACE, f"'{plugin.name}' has no plugin.json yet, so it must not be listed in the marketplace")
            continue
        manifest = load_json(manifest_path, report)
        if manifest is None:
            continue
        mname = manifest.get("name")
        if check_name(manifest_path, mname, report) and mname != plugin.name:
            report.error(manifest_path, f"`name` '{mname}' must match the folder name '{plugin.name}'")
        if plugin.name not in listed:
            report.error(plugin, "plugin is not listed in .claude-plugin/marketplace.json")
        elif listed[plugin.name].rstrip("/") != f"./plugins/{plugin.name}":
            report.error(MARKETPLACE, f"entry '{plugin.name}' should use source './plugins/{plugin.name}'")
        skills_dir = plugin / "skills"
        if not skills_dir.is_dir() or not any((s / "SKILL.md").is_file() for s in skills_dir.iterdir() if s.is_dir()):
            report.warn(plugin, "plugin has no published skills yet")
        if not (plugin / "README.md").is_file():
            report.warn(plugin, "no README.md introducing the category")

    seen: dict[str, Path] = {}
    for _plugin, skill in iter_skills():
        validate_skill(skill, report)
        if skill.name in seen:
            report.error(skill, f"skill name '{skill.name}' is already used in {_rel(seen[skill.name])}; names must be unique across the repo")
        seen[skill.name] = skill


def build_catalog() -> str:
    lines: list[str] = [CATALOG_START, ""]
    plugin_dirs = sorted(p for p in PLUGINS.iterdir() if p.is_dir()) if PLUGINS.is_dir() else []
    for plugin in plugin_dirs:
        skills_dir = plugin / "skills"
        published = [s for s in sorted(skills_dir.iterdir()) if (s / "SKILL.md").is_file()] if skills_dir.is_dir() else []
        if not published:
            continue  # category has nothing published yet; its page lists what's coming
        try:
            manifest = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            manifest = {}
        lines.append(f"### [{plugin.name}]({plugin.relative_to(ROOT).as_posix()}/)")
        lines.append("")
        if manifest.get("description"):
            lines.append(manifest["description"])
            lines.append("")
        rows = []
        if True:
            for skill in published:
                skill_md = skill / "SKILL.md"
                fm = read_frontmatter(skill_md)[0] or {}
                desc = " ".join(str(fm.get("description", "")).split())
                first = re.split(r"(?<=[.!?])\s", desc, maxsplit=1)[0]
                meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
                version = meta.get("version", "—")
                status = str(meta.get("status", "—")).capitalize()
                rel = skill.relative_to(ROOT).as_posix()
                rows.append(f"| [`{skill.name}`]({rel}/) | {status} | {version} | {first.replace('|', '/')} |")
        if rows:
            lines += ["| Skill | Status | Version | What it does |", "|---|---|---|---|", *rows]
        else:
            lines.append("_No skills published yet. See the category page for what's coming._")
        lines.append("")
    lines.append(CATALOG_END)
    return "\n".join(lines)


def cmd_catalog(check: bool) -> int:
    text = README.read_text(encoding="utf-8")
    if CATALOG_START not in text or CATALOG_END not in text:
        print(f"README.md needs the markers {CATALOG_START} and {CATALOG_END}.")
        return 1
    before, rest = text.split(CATALOG_START, 1)
    after = rest.split(CATALOG_END, 1)[1]
    updated = before + build_catalog() + after
    if check:
        if updated != text:
            print("README.md catalog is out of date. Run: python tools/skills.py catalog")
            return 1
        print("README.md catalog is up to date.")
        return 0
    README.write_text(updated, encoding="utf-8")
    print("README.md catalog updated.")
    return 0


def cmd_package(name: str) -> int:
    matches = [s for _p, s in iter_skills() if s.name == name and (s / "SKILL.md").is_file()]
    if not matches:
        print(f"No skill folder named '{name}' under plugins/*/skills/.")
        return 1
    folder = matches[0]
    report = Report()
    validate_skill(folder, report)
    if report.errors:
        return report.print()
    out = ROOT / "dist" / f"{name}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(folder.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                zf.write(f, Path(name) / f.relative_to(folder))
    print(f"Wrote {_rel(out)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate", help="validate the repo or one skill folder")
    v.add_argument("path", nargs="?", help="a single skill folder to check")
    c = sub.add_parser("catalog", help="rewrite the README skill tables")
    c.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    p = sub.add_parser("package", help="zip a skill folder for claude.ai")
    p.add_argument("name")
    args = parser.parse_args(argv)

    if args.cmd == "validate":
        report = Report()
        if args.path:
            folder = Path(args.path)
            if not folder.is_dir():
                print(f"Not a folder: {args.path}")
                return 1
            validate_skill(folder, report)
        else:
            validate_repo(report)
        return report.print()
    if args.cmd == "catalog":
        return cmd_catalog(args.check)
    return cmd_package(args.name)


if __name__ == "__main__":
    sys.exit(main())
