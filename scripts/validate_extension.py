from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "chironai-extension.json"


def _error(errors: list[str], message: str) -> None:
    errors.append(message)


def validate() -> list[str]:
    errors: list[str] = []
    if not MANIFEST_PATH.is_file():
        return ["chironai-extension.json is required"]
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        return ["manifest must be a JSON object"]
    for key in ("id", "version", "api_version", "type", "title", "backend"):
        if key not in manifest:
            _error(errors, f"manifest.{key} is required")
    if manifest.get("id") != "open-webui":
        _error(errors, "manifest.id must be open-webui")
    if manifest.get("api_version") != "1":
        _error(errors, "manifest.api_version must be 1")
    backend = manifest.get("backend")
    entrypoint = backend.get("entrypoint") if isinstance(backend, dict) else ""
    if not isinstance(entrypoint, str) or ":" not in entrypoint:
        _error(errors, "manifest.backend.entrypoint must be module:callable")
    else:
        module_name, _, attr = entrypoint.partition(":")
        source = ROOT / f"{module_name.replace('.', '/')}.py"
        if not source.is_file():
            _error(errors, f"backend entrypoint source not found: {source.relative_to(ROOT)}")
        if not attr:
            _error(errors, "backend entrypoint callable is required")
    icon = str(manifest.get("icon") or "")
    if icon and not (ROOT / icon).is_file():
        _error(errors, f"manifest.icon not found: {icon}")
    for path in ROOT.rglob("*"):
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            _error(errors, f"generated Python cache is not allowed: {path.relative_to(ROOT)}")
    for path in sorted((ROOT / "backend").rglob("*.py")):
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except SyntaxError as exc:
            _error(errors, f"{path.relative_to(ROOT)} failed to compile: {exc}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for item in errors:
            print(f"ERROR: {item}", file=sys.stderr)
        return 1
    print("OK: open-webui extension is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
