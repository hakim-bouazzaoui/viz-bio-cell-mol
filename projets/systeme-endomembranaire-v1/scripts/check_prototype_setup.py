#!/usr/bin/env python3
"""Check that the endomembrane prototype has its required pre-production files."""

from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "systeme-endomembranaire-v1.md",
    "storyboard/module-02-equivalence-topologique.md",
    "storyboard/module-03-cycle-transport-vesiculaire.md",
    "blender/prototype-architecture.md",
    "catalog/asset-catalog.yaml",
    "catalog/reuse-matrix.tsv",
    "manifests/prototype-modules-02-03.yaml",
    "manifests/source-manifest.tsv",
    "scientific-notes/simplifications-prototype.md",
    "review/prototype-visual-overload-audit.md",
    "scripts/build_sem_prototype.py",
    "scripts/launch-astra.md",
)

REQUIRED_TERMS = (
    "MODEL",
    "ILLUSTRATION",
    "cytosolique",
    "luminal",
    "extracellulaire",
)


def main() -> int:
    """Report missing files and missing topological vocabulary."""
    missing_files = [path for path in REQUIRED_FILES if not (PROJECT_ROOT / path).is_file()]
    if missing_files:
        print("Missing required files:")
        for path in missing_files:
            print(f"- {path}")
        return 1

    text = "\n".join(
        (PROJECT_ROOT / path).read_text(encoding="utf-8")
        for path in REQUIRED_FILES
        if path.endswith((".md", ".yaml", ".tsv"))
    )
    missing_terms = [term for term in REQUIRED_TERMS if term not in text]
    if missing_terms:
        print("Missing required terminology:")
        for term in missing_terms:
            print(f"- {term}")
        return 1

    print("Endomembrane v1 prototype setup: READY_FOR_ASTRA")
    return 0


if __name__ == "__main__":
    sys.exit(main())
