#!/usr/bin/env python3
"""Quick repo scanner for reproducibility/debug setup hints."""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Iterable

try:
    import tomllib  # py311+
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
    "target",
    ".next",
    ".turbo",
    ".idea",
    ".vscode",
    "coverage",
    "__pycache__",
}

SIGNAL_FILES = [
    "README.md",
    "README",
    "README.rst",
    "pyproject.toml",
    "requirements.txt",
    "requirements-dev.txt",
    "package.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "package-lock.json",
    "go.mod",
    "Cargo.toml",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "Makefile",
    "justfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    "Dockerfile",
    ".python-version",
    ".nvmrc",
    ".node-version",
    ".tool-versions",
    ".env.example",
    ".env.sample",
]

ENTRYPOINT_PATTERNS = [
    "main.py",
    "app.py",
    "server.py",
    "manage.py",
    "src/main.rs",
    "cmd",
    "src/main/java",
    "src/main/kotlin",
    "main.ts",
    "main.js",
    "index.ts",
    "index.js",
]


def walk(root: Path, max_depth: int) -> Iterable[Path]:
    root = root.resolve()
    base_depth = len(root.parts)
    for current_root, dirs, files in os.walk(root):
        path = Path(current_root)
        depth = len(path.parts) - base_depth
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        if depth > max_depth:
            dirs[:] = []
            continue
        for file in files:
            yield path / file


def relpaths(paths: Iterable[Path], root: Path) -> list[str]:
    return sorted(str(p.relative_to(root)) for p in paths)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="replace")


def parse_package_json(path: Path) -> dict:
    data = json.loads(read_text(path))
    scripts = data.get("scripts", {})
    interesting = {k: v for k, v in scripts.items() if k in {"dev", "start", "serve", "test", "build"}}
    return {
        "name": data.get("name"),
        "packageManager": data.get("packageManager"),
        "engines": data.get("engines"),
        "scripts": interesting,
    }


def parse_pyproject(path: Path) -> dict:
    if tomllib is None:
        return {}
    data = tomllib.loads(read_text(path))
    project = data.get("project", {})
    poetry = data.get("tool", {}).get("poetry", {})
    return {
        "name": project.get("name") or poetry.get("name"),
        "requires-python": project.get("requires-python") or poetry.get("dependencies", {}).get("python"),
        "entrypoints": project.get("scripts") or {},
    }


def parse_go_mod(path: Path) -> dict:
    module = None
    toolchain = None
    for line in read_text(path).splitlines():
        if line.startswith("module "):
            module = line.split(None, 1)[1].strip()
        elif line.startswith("toolchain "):
            toolchain = line.split(None, 1)[1].strip()
    return {"module": module, "toolchain": toolchain}


def parse_cargo(path: Path) -> dict:
    if tomllib is None:
        return {}
    data = tomllib.loads(read_text(path))
    package = data.get("package", {})
    bins = [b.get("name") for b in data.get("bin", []) if isinstance(b, dict) and b.get("name")]
    return {"name": package.get("name"), "edition": package.get("edition"), "bins": bins}


def parse_makefile(path: Path) -> list[str]:
    targets = []
    pattern = re.compile(r"^([A-Za-z0-9_.-]+):(?:\s|$)")
    for line in read_text(path).splitlines():
        match = pattern.match(line)
        if not match:
            continue
        name = match.group(1)
        if name.startswith("."):
            continue
        targets.append(name)
    common = [t for t in targets if t in {"run", "start", "dev", "serve", "test", "setup", "install"}]
    return common[:10]


def detect_entrypoints(root: Path) -> list[str]:
    hits = []
    for pattern in ENTRYPOINT_PATTERNS:
        candidate = root / pattern
        if candidate.exists():
            hits.append(str(candidate.relative_to(root)))
    cmd_dir = root / "cmd"
    if cmd_dir.exists():
        for main in sorted(cmd_dir.glob("*/main.go")):
            hits.append(str(main.relative_to(root)))
    return sorted(dict.fromkeys(hits))


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a repo for setup/debug hints.")
    parser.add_argument("repo", nargs="?", default=".", help="Path to the repository")
    parser.add_argument("--max-depth", type=int, default=4, help="Traversal depth for signal-file discovery")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Repository path not found: {root}")

    files = list(walk(root, args.max_depth))
    signal_hits = [p for p in files if p.name in SIGNAL_FILES]
    readmes = [p for p in files if p.name.lower().startswith("readme")]

    report: dict[str, object] = {
        "root": str(root),
        "readmes": relpaths(readmes, root),
        "signal_files": relpaths(signal_hits, root),
        "entrypoints": detect_entrypoints(root),
        "versions": {},
        "package_json": None,
        "pyproject": None,
        "go_mod": None,
        "cargo": None,
        "make_targets": [],
    }

    for version_file in [".python-version", ".nvmrc", ".node-version", ".tool-versions"]:
        path = root / version_file
        if path.exists():
            report["versions"][version_file] = read_text(path).strip()

    package_json = root / "package.json"
    if package_json.exists():
        report["package_json"] = parse_package_json(package_json)

    pyproject = root / "pyproject.toml"
    if pyproject.exists():
        report["pyproject"] = parse_pyproject(pyproject)

    go_mod = root / "go.mod"
    if go_mod.exists():
        report["go_mod"] = parse_go_mod(go_mod)

    cargo = root / "Cargo.toml"
    if cargo.exists():
        report["cargo"] = parse_cargo(cargo)

    makefile = root / "Makefile"
    if makefile.exists():
        report["make_targets"] = parse_makefile(makefile)

    print("# Repo scan")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
