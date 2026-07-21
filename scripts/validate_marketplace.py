#!/usr/bin/env python3
"""Validate the local Codex marketplace and skill pack layout."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
SKILL_FRONTMATTER_RE = re.compile(
    r"^---\n(?P<body>.*?)\n---\n",
    re.DOTALL,
)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing file: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
    if not isinstance(value, dict):
        fail(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def validate_marketplace() -> list[dict]:
    marketplace = load_json(MARKETPLACE_PATH)
    require(marketplace.get("name") == "awesome-codex-marketplace-cn", "unexpected marketplace name")
    require(isinstance(marketplace.get("interface"), dict), "marketplace.interface must be an object")
    require(marketplace["interface"].get("displayName"), "marketplace.interface.displayName is required")

    plugins = marketplace.get("plugins")
    require(isinstance(plugins, list) and plugins, "marketplace.plugins must be a non-empty array")
    for index, plugin in enumerate(plugins):
        prefix = f"plugins[{index}]"
        require(isinstance(plugin, dict), f"{prefix} must be an object")
        name = plugin.get("name")
        require(isinstance(name, str) and NAME_RE.match(name), f"{prefix}.name must be kebab-case")
        source = plugin.get("source")
        require(isinstance(source, dict), f"{prefix}.source must be an object")
        require(source.get("source") == "local", f"{prefix}.source.source must be local")
        path = source.get("path")
        require(isinstance(path, str) and path.startswith("./plugins/"), f"{prefix}.source.path is invalid")
        require((ROOT / path).is_dir(), f"{prefix}.source.path does not exist: {path}")
        policy = plugin.get("policy")
        require(isinstance(policy, dict), f"{prefix}.policy must be an object")
        require(policy.get("installation") in {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"}, f"{prefix}.policy.installation is invalid")
        require(policy.get("authentication") in {"ON_INSTALL", "ON_USE"}, f"{prefix}.policy.authentication is invalid")
        require(isinstance(plugin.get("category"), str) and plugin["category"], f"{prefix}.category is required")
    return plugins


def validate_plugin(plugin_entry: dict) -> None:
    plugin_root = ROOT / plugin_entry["source"]["path"]
    manifest_path = plugin_root / ".codex-plugin" / "plugin.json"
    manifest = load_json(manifest_path)
    require(manifest.get("name") == plugin_entry["name"], f"{manifest_path.relative_to(ROOT)} name must match marketplace entry")
    require(manifest.get("skills") == "./skills/", f"{manifest_path.relative_to(ROOT)} must point skills to ./skills/")
    skills_dir = plugin_root / "skills"
    require(skills_dir.is_dir(), f"{skills_dir.relative_to(ROOT)} is missing")
    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    require(skill_files, f"{skills_dir.relative_to(ROOT)} must contain skill directories")
    for skill_file in skill_files:
        validate_skill(skill_file)


def validate_skill(skill_file: Path) -> None:
    text = skill_file.read_text(encoding="utf-8")
    match = SKILL_FRONTMATTER_RE.match(text)
    require(match is not None, f"{skill_file.relative_to(ROOT)} is missing YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group("body").splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    skill_name = fields.get("name")
    require(skill_name == skill_file.parent.name, f"{skill_file.relative_to(ROOT)} name must match directory")
    require(bool(fields.get("description")), f"{skill_file.relative_to(ROOT)} description is required")
    require(bool(text[match.end():].strip()), f"{skill_file.relative_to(ROOT)} body is empty")


def main() -> None:
    plugins = validate_marketplace()
    for plugin in plugins:
        validate_plugin(plugin)
    print(f"Marketplace validation passed: {MARKETPLACE_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
