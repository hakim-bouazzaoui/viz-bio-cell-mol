#!/usr/bin/env python3
"""Validate the published asset registry and component manifests."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml


SCRIPT_PATH = Path(__file__).resolve()
REPOSITORY_ROOT = SCRIPT_PATH.parents[3]
PROJECT_ROOT = SCRIPT_PATH.parents[1]
REGISTRY_PATH = PROJECT_ROOT / "catalog" / "PUBLICATION.yaml"
COMPONENT_DIRECTORY = PROJECT_ROOT / "catalog" / "components"
MAX_GITHUB_FILE_SIZE = 100 * 1024 * 1024


def load_yaml(path: Path) -> dict:
    """Load one YAML mapping."""
    with path.open("r", encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"YAML root MUST be a mapping: {path}")
    return value


def repository_path(relative_path: str) -> Path:
    """Resolve one repository-relative path."""
    return REPOSITORY_ROOT / relative_path


def collect_registered_paths(registry: dict, field: str) -> set[str]:
    """Collect paths from published registry sections."""
    paths: set[str] = set()
    for section_name in ("validated", "review_ready"):
        for entry in registry.get(section_name, {}).values():
            paths.update(entry.get(field, []))
    return paths


def check_publication_entry(
    asset_id: str,
    entry: dict,
    expected_status: str,
    errors: list[str],
) -> None:
    """Check one published asset entry."""
    manifest_relative_path = entry.get("manifest")
    if not manifest_relative_path:
        errors.append(f"{asset_id}: manifest is missing")
        return

    manifest_path = repository_path(manifest_relative_path)
    if not manifest_path.is_file():
        errors.append(f"{asset_id}: manifest does not exist: {manifest_relative_path}")
        return

    manifest = load_yaml(manifest_path)
    if manifest.get("asset_id") != asset_id:
        errors.append(f"{asset_id}: manifest asset_id does not match")
    if manifest.get("review_status") != expected_status:
        errors.append(
            f"{asset_id}: expected {expected_status}, found "
            f"{manifest.get('review_status')}"
        )
    if str(manifest.get("version")) != str(entry.get("version")):
        errors.append(f"{asset_id}: registry and manifest versions do not match")

    for field in ("blend", "previews_2d", "previews_3d"):
        for relative_path in entry.get(field, []):
            path = repository_path(relative_path)
            if not path.is_file():
                errors.append(f"{asset_id}: missing {field} file: {relative_path}")
                continue
            if path.stat().st_size >= MAX_GITHUB_FILE_SIZE:
                errors.append(f"{asset_id}: file is too large for GitHub: {relative_path}")


def find_asset_files(directory: Path, suffix: str) -> set[str]:
    """Return repository-relative files below one directory."""
    return {
        str(path.relative_to(REPOSITORY_ROOT))
        for path in directory.rglob(f"*{suffix}")
        if path.is_file()
    }


def check_not_ignored(paths: set[str], errors: list[str]) -> None:
    """Check that published files are not ignored by Git."""
    for relative_path in sorted(paths):
        result = subprocess.run(
            ["git", "check-ignore", "-q", relative_path],
            cwd=REPOSITORY_ROOT,
            check=False,
        )
        if result.returncode == 0:
            errors.append(f"Published file is ignored by Git: {relative_path}")


def main() -> int:
    """Validate all YAML files and published artifacts."""
    errors: list[str] = []
    registry = load_yaml(REGISTRY_PATH)

    component_manifests = list(COMPONENT_DIRECTORY.glob("*.yaml"))
    for manifest_path in component_manifests:
        try:
            load_yaml(manifest_path)
        except (OSError, ValueError, yaml.YAMLError) as error:
            errors.append(str(error))

    for asset_id, entry in registry.get("validated", {}).items():
        check_publication_entry(asset_id, entry, "VALIDATED", errors)
    for asset_id, entry in registry.get("review_ready", {}).items():
        check_publication_entry(asset_id, entry, "REVIEW_READY", errors)

    registered_blend = collect_registered_paths(registry, "blend")
    local_only_blend = {
        path
        for entry in registry.get("local_only", {}).values()
        for path in entry.get("files", [])
        if path.endswith(".blend")
    }
    library_blend = set()
    for relative_directory in (
        "assets/cell_components",
        "assets/geometry_nodes",
        "assets/review_ready",
    ):
        library_blend.update(
            find_asset_files(repository_path(relative_directory), ".blend")
        )
    unregistered_blend = library_blend - registered_blend - local_only_blend
    if unregistered_blend:
        errors.append(
            "Unregistered Blender files: " + ", ".join(sorted(unregistered_blend))
        )

    registered_png = collect_registered_paths(registry, "previews_2d")
    registered_png_3d = collect_registered_paths(registry, "previews_3d")
    library_png = find_asset_files(repository_path("assets/previews/2d"), ".png")
    unregistered_png = library_png - registered_png
    if unregistered_png:
        errors.append("Unregistered PNG files: " + ", ".join(sorted(unregistered_png)))

    check_not_ignored(registered_blend | registered_png | registered_png_3d, errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(f"YAML manifests: {len(component_manifests)}")
    print(f"Published Blender files: {len(registered_blend)}")
    print(f"Published 2D PNG files: {len(registered_png)}")
    print(f"Registered 3D PNG files: {len(registered_png_3d)}")
    print(f"Local-only Blender files: {len(local_only_blend)}")
    print("Publication registry is valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
