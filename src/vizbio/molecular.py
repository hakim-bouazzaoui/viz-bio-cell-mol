"""Safe, small adapter to the upstream mol-blender CLI.

No renderer or Molecular Nodes implementation is copied into viz-bio-cell-mol.
The symbolic Blender/Manimble workflows remain independent of this adapter.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

STRUCTURE_EXTENSIONS = frozenset({".pdb", ".cif", ".mmcif", ".pse", ".json"})
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _execute(command: list[str], timeout: int) -> subprocess.CompletedProcess[str]:
    if not 1 <= timeout <= 3600:
        raise ValueError("Le délai doit être compris entre 1 et 3600 secondes.")
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, check=False, timeout=timeout
        )
    except FileNotFoundError as exc:
        raise RuntimeError(
            "mol-blender est absent : installer/configurer l'outil officiel "
            "dans un environnement séparé et fournir --mol-blender-bin."
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("mol-blender a dépassé le délai sans succès vérifié.") from exc
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()[-1800:]
        raise RuntimeError(
            f"mol-blender a échoué (code {result.returncode}). {detail}"
        )
    return result


def doctor(*, executable: str = "mol-blender", timeout: int = 60) -> dict:
    """Call the upstream read-only diagnosis; never install an environment."""
    result = _execute([executable, "doctor"], timeout=timeout)
    return {"provider": "mol-blender", "doctor": "passed", "details": result.stdout.strip()}


def render_structure(
    source: str | Path,
    output: str | Path,
    *,
    executable: str = "mol-blender",
    preset: str | None = None,
    style_json: str | Path | None = None,
    rough: bool = False,
    save_blend: bool = False,
    trusted_pse: bool = False,
    animation: str | None = None,
    duration: float | None = None,
    fps: int | None = None,
    gif: bool = False,
    rock_angle: float | None = None,
    timeout: int = 900,
) -> dict:
    """Render a local trusted molecular structure with upstream provenance.

    The source and output remain local; no silent fallback to invented geometry.
    The upstream renderer owns the output manifest, logs and Blender scene.
    """
    input_path = Path(source).expanduser().resolve(strict=True)
    if not input_path.is_file() or input_path.suffix.lower() not in STRUCTURE_EXTENSIONS:
        raise ValueError("La source doit être un fichier local PDB, CIF, mmCIF, PSE ou JSON.")
    if input_path.suffix.lower() == ".pse" and not trusted_pse:
        raise ValueError(
            "Une session PyMOL .pse peut exécuter du code. "
            "Accepter uniquement vos propres sessions avec --trusted-pse."
        )
    output_path = Path(output).expanduser().absolute()
    if output_path.suffix.lower() != ".png":
        raise ValueError("La sortie principale de mol-blender doit être un PNG.")
    if not output_path.parent.is_dir():
        raise ValueError("Créer explicitement le répertoire de sortie avant le rendu.")
    render_dir = output_path.with_suffix(".render")
    if output_path.exists() or render_dir.exists():
        raise FileExistsError("Sortie existante : choisir un nom neuf, sans écrasement.")
    if preset and style_json:
        raise ValueError("Choisir soit --preset, soit --style-json.")
    if preset and preset.startswith("-"):
        raise ValueError("Nom de preset invalide.")
    if style_json is not None:
        style_path = Path(style_json).expanduser().resolve(strict=True)
        if not style_path.is_file() or style_path.suffix.lower() != ".json":
            raise ValueError("--style-json doit pointer vers un JSON local.")
        try:
            if not isinstance(json.loads(style_path.read_text(encoding="utf-8")), dict):
                raise ValueError("Un style JSON doit être un objet.")
        except json.JSONDecodeError as exc:
            raise ValueError("Fichier de style JSON invalide.") from exc
    if animation not in (None, "360", "rock"):
        raise ValueError("Animation admise : 360 ou rock.")
    if animation is None and (duration is not None or fps is not None or gif or rock_angle is not None):
        raise ValueError("Les options d'animation exigent --animation.")
    if rock_angle is not None and animation != "rock":
        raise ValueError("--rock-angle exige --animation rock.")
    if timeout < 1 or timeout > 3600:
        raise ValueError("Délai hors limites.")

    source_hash = _sha256(input_path)
    command = [executable, "render", str(input_path), "-o", str(output_path)]
    if preset:
        command.extend(["--preset", preset])
    if style_json is not None:
        command.extend(["--style-json", str(style_path)])
    if rough:
        command.append("--rough")
    if save_blend:
        command.append("--save-blend")
    if animation:
        command.extend(["--animation", animation])
    if duration is not None:
        command.extend(["--duration", str(duration)])
    if fps is not None:
        command.extend(["--fps", str(fps)])
    if gif:
        command.append("--gif")
    if rock_angle is not None:
        command.extend(["--rock-angle", str(rock_angle)])
    command.extend(["--timeout", str(timeout)])
    _execute(command, timeout=timeout + 15)

    if _sha256(input_path) != source_hash:
        raise RuntimeError("Le fichier source a changé pendant le rendu : vérifier la provenance.")
    if not output_path.is_file() or output_path.stat().st_size < len(PNG_SIGNATURE):
        raise RuntimeError("Aucun PNG de sortie confirmé ; consulter les logs mol-blender.")
    with output_path.open("rb") as stream:
        if stream.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise RuntimeError("Sortie non PNG ; consulter les logs mol-blender.")
    manifest_path = render_dir / "manifest.json"
    if not manifest_path.is_file():
        raise RuntimeError("Manifeste amont absent ; rendu non validé.")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError("Manifeste amont illisible ; rendu non validé.") from exc
    if not isinstance(manifest, dict):
        raise RuntimeError("Manifeste amont invalide ; rendu non validé.")

    return {
        "provider": "mol-blender",
        "source_path": str(input_path),
        "source_sha256": source_hash,
        "output_png": str(output_path),
        "output_sha256": _sha256(output_path),
        "upstream_manifest": str(manifest_path),
        "render_directory": str(render_dir),
        "scientific_review": "required",
        "geometry": "structure-derived; do not infer biological dynamics from camera motion",
    }
