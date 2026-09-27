"""Audit the pinned JCVI-syn3A composition file without changing its source."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


EXPECTED_SHA256 = "172cda86c6fed2bb05a93db7ecc4a4a00e9b4ad6ece5fc0a5fa93004b2f50c40"
SOURCE_BOUNDARY = '    },\n    "Cytosol": {'
AUDIT_BOUNDARY = '    }\n    },\n    "Cytosol": {'


def load_pinned_composition(source_path: Path) -> dict:
    source_bytes = source_path.read_bytes()
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    if source_hash != EXPECTED_SHA256:
        raise ValueError("Source hash differs from the audited upstream revision.")

    source_text = source_bytes.decode("utf-8")
    if source_text.count(SOURCE_BOUNDARY) != 1:
        raise ValueError("Expected envelope boundary is missing or repeated.")

    # The upstream file lacks the envelope closing brace. Repair only in memory.
    audit_text = source_text.replace(SOURCE_BOUNDARY, AUDIT_BOUNDARY, 1)
    composition = json.loads(audit_text)
    if set(composition) != {"Chromosome", "Envlope", "Cytosol", "Solvent"}:
        raise ValueError("Composition sections differ from the audited source.")
    return composition


def sum_copies(items: dict) -> int:
    total = 0
    for item in items.values():
        copies = item["# Copies"]
        if not isinstance(copies, int) or copies < 0:
            raise ValueError("A copy count is missing or invalid.")
        total += copies
    return total


def build_audit(composition: dict) -> dict:
    envelope = composition["Envlope"]
    cytosol = composition["Cytosol"]
    protein_catalog = cytosol["cytosolic proteins"]
    ribosome_count = protein_catalog["Ribosome"]["# Copies"]
    lipid_counts = {
        leaflet: sum_copies(lipids)
        for leaflet, lipids in envelope["lipids"].items()
    }

    return {
        "source_sha256": EXPECTED_SHA256,
        "status": "AUDIT_ONLY",
        "in_memory_repair": "Close the Envlope object before Cytosol.",
        "source_spelling_preserved": "Envlope",
        "counts_from_repository_file": {
            "chromosome_base_pairs": int(composition["Chromosome"]["length (base pairs)"]),
            "lipids_by_leaflet": lipid_counts,
            "lipids_total": sum(lipid_counts.values()),
            "membrane_protein_catalog_copies": sum_copies(envelope["membrane proteins"]),
            "cytosol_catalog_copies_including_ribosomes": sum_copies(protein_catalog),
            "ribosome_copies_within_cytosol_catalog": ribosome_count,
            "metabolite_catalog_copies": sum_copies(cytosol["metabolites"]),
            "water_beads": composition["Solvent"]["Water"]["# Copies"],
            "sodium_ions": composition["Solvent"]["Sodium"]["# Copies"],
            "chloride_ions": composition["Solvent"]["Chloride"]["# Copies"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Pinned upstream composition.json file")
    arguments = parser.parse_args()
    composition = load_pinned_composition(arguments.source)
    print(json.dumps(build_audit(composition), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
