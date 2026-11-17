"""Acquire an explicitly selected BioCartoon icon using ONLY the official biocartoon CLI.

Search stays upstream: this module never searches, ranks or scrapes icons.
A successful acquisition records the exact source metadata, file hashes and attribution.
The SVG is checked for obvious active content but NOT visually compared with its PNG
reference. Manimble performs its own SVG fidelity comparison upon insertion.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

_ID = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,79}(?:/[A-Za-z0-9_-]{1,64})?$")
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_MAX_BYTES = 25 * 1024 * 1024


def _run(cli: str, *arguments: str) -> str:
    # A fixed argument vector, no shell and no arbitrary command string.
    try:
        result = subprocess.run(
            [cli, *arguments], capture_output=True, text=True, timeout=90, check=False
        )
    except FileNotFoundError as exc:
        raise RuntimeError("BioCartoon CLI absent: installer la CLI officielle séparément") from exc
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError("BioCartoon CLI n'a pas répondu sous 90 secondes") from exc
    if result.returncode:
        raise RuntimeError(
            "biocartoon " + arguments[0] + " a échoué: " + (result.stderr or result.stdout)[-500:]
        )
    return result.stdout


def _metadata(cli: str, asset_id: str) -> dict[str, Any]:
    try:
        data = json.loads(_run(cli, "get", asset_id, "--json"))
    except json.JSONDecodeError as exc:
        raise RuntimeError("La CLI BioCartoon a retourné des métadonnées non JSON") from exc
    if not isinstance(data, dict) or data.get("id") != asset_id:
        raise ValueError("L'ID renvoyé par la CLI ne correspond pas à l'ID demandé")
    for field in ("title", "source", "license", "credit"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"Métadonnées BioCartoon incomplètes : {field}")
    return data


def _check_file(path: Path, fmt: str) -> None:
    if path.is_symlink() or not path.is_file():
        raise ValueError("La CLI n'a pas produit un fichier régulier")
    if not (0 < path.stat().st_size <= _MAX_BYTES):
        raise ValueError("L'asset est vide ou dépasse la limite de 25 Mio")
    data = path.read_bytes()
    if fmt == "png":
        if not data.startswith(_PNG_MAGIC) or len(data) < 24:
            raise ValueError("Le fichier téléchargé n'est pas un PNG valide")
        width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        if not (0 < width <= 20000 and 0 < height <= 20000):
            raise ValueError("Dimensions PNG suspectes")
    else:
        lower = data.lower()
        if any(x in lower for x in (b"<!doctype", b"<!entity", b"<script", b"foreignobject")):
            raise ValueError("Contenu SVG actif ou non sûr")
        try:
            root = ET.fromstring(data)
        except ET.ParseError as exc:
            raise ValueError("SVG XML invalide") from exc
        if root.tag.split("}")[-1] != "svg":
            raise ValueError("Racine SVG inattendue")
        for node in root.iter():
            if node.tag.split("}")[-1].lower() in {"script", "foreignobject"}:
                raise ValueError("Élément SVG actif interdit")
            for key, value in node.attrib.items():
                name = key.split("}")[-1].lower()
                if name.startswith("on") or "javascript:" in value.lower():
                    raise ValueError("Attribut SVG actif interdit")
                if name == "href" and not value.startswith("#") and not value.startswith("data:"):
                    raise ValueError("Référence SVG externe interdite")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_manifest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"schema_version": 1, "provider": "BioCartoon", "assets": {}}
    document = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(document, dict) or document.get("schema_version") != 1
            or document.get("provider") != "BioCartoon"
            or not isinstance(document.get("assets"), dict)):
        raise ValueError("Manifeste BioCartoon existant incompatible")
    return document


def _atomic_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", prefix=".tmp-", suffix=".json",
        dir=path.parent, delete=False
    ) as stream:
        staged = Path(stream.name)
        json.dump(data, stream, ensure_ascii=False, indent=2, sort_keys=True)
        stream.write("\n")
    try:
        os.replace(staged, path)
    finally:
        staged.unlink(missing_ok=True)


def acquire_biocartoon_asset(
    asset_id: str, *, out_dir: str | Path = ".vizbio/assets/biocartoon/items",
    manifest_path: str | Path = ".vizbio/assets/biocartoon/manifest.json",
    preferred_format: str = "auto", biocartoon_bin: str = "biocartoon",
    force: bool = False,
) -> dict[str, Any]:
    """Return one provenance record; no icon search, no silent overwrite."""
    if not _ID.fullmatch(asset_id):
        raise ValueError("ID BioCartoon non conforme")
    if preferred_format not in {"auto", "svg", "png"}:
        raise ValueError("Format demandé invalide")

    root = Path(out_dir).expanduser().resolve()
    manifest = Path(manifest_path).expanduser().resolve()
    slug = asset_id.replace("/", "_")
    target_dir = root / slug
    if target_dir.is_symlink() or manifest.is_symlink():
        raise ValueError("Liens symboliques non autorisés pour l'asset ou le manifeste")
    meta = _metadata(biocartoon_bin, asset_id)
    can_svg = bool(meta.get("svg_url"))
    if preferred_format == "svg" and not can_svg:
        raise ValueError("La source ne publie pas de SVG pour cet asset")

    root.mkdir(parents=True, exist_ok=True)
    prior_manifest = _read_manifest(manifest)
    with tempfile.TemporaryDirectory(prefix=".biocartoon-", dir=root) as tmp:
        tempdir = Path(tmp)
        candidates: dict[str, Path] = {}
        # Always retain the official PNG reference to evaluate any SVG in Manimble.
        png = tempdir / (slug + ".png")
        _run(biocartoon_bin, "fetch", asset_id, "--png", "--out", str(png), "--json")
        _check_file(png, "png")
        candidates["png"] = png

        svg_failure: str | None = None
        if can_svg and preferred_format != "png":
            svg = tempdir / (slug + ".svg")
            try:
                _run(biocartoon_bin, "fetch", asset_id, "--svg", "--out", str(svg), "--json")
                _check_file(svg, "svg")
                candidates["svg"] = svg
            except (ValueError, RuntimeError, TimeoutError) as exc:
                svg_failure = str(exc)
                if preferred_format == "svg":
                    raise

        selected = "svg" if "svg" in candidates else "png"
        current = {fmt: _sha256(path) for fmt, path in candidates.items()}
        target_dir.mkdir(parents=True, exist_ok=True)
        for fmt, source in candidates.items():
            dest = target_dir / (slug + "." + fmt)
            if dest.is_symlink():
                raise ValueError("Lien symbolique interdit pour le fichier de destination")
            if dest.exists() and (_sha256(dest) != current[fmt]) and not force:
                raise ValueError(f"Asset déjà présent avec un hash différent : {dest} (utiliser --force après revue)")

        # Do not replace files until all candidates and existing hashes are validated.
        for fmt, source in candidates.items():
            dest = target_dir / (slug + "." + fmt)
            os.replace(source, dest)

    files = {
        fmt: {
            "path": os.path.relpath(target_dir / (slug + "." + fmt), manifest.parent),
            "sha256": current[fmt],
        }
        for fmt in candidates
    }
    record: dict[str, Any] = {
        "id": asset_id,
        "title": meta["title"],
        "source": meta["source"],
        "source_name": meta.get("source_name"),
        "source_url": meta.get("source_url"),
        "author": meta.get("author", ""),
        "license": meta["license"],
        "credit": meta["credit"],
        "category": meta.get("category"),
        "description": meta.get("description"),
        "variants": meta.get("variants", []),
        "retrieved_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "retrieval": {"tool": "biocartoon", "commands": ["get", "fetch"], "format": preferred_format},
        "files": files,
        "selected_format": selected,
        "svg_fidelity": "unverified_in_Manimble" if selected == "svg" else "not_applicable",
        "svg_failure": svg_failure,
        "classification": "ILLUSTRATION",
        "scientific_review": "pending",
    }
    prior_manifest["assets"][asset_id] = record
    _atomic_json(manifest, prior_manifest)
    return record
