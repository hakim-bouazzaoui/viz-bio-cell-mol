"""Minimal, agent-neutral project command line (no custom icon search)."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from .biocartoon_acquire import acquire_biocartoon_asset
from .molecular import doctor as molecular_doctor, render_structure


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="scifig",
        description="viz-bio-cell-mol utilities (independent from scientific-figures)",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    assets = sub.add_parser("assets", help="acquire scientific visual assets")
    asset_sub = assets.add_subparsers(dest="asset_command", required=True)
    cmd = asset_sub.add_parser(
        "biocartoon-acquire",
        help="acquire a selected BioCartoon ID via the official CLI with provenance",
    )
    cmd.add_argument("asset_id", help="exact asset ID selected with 'biocartoon search'")
    cmd.add_argument("--format", choices=("auto", "svg", "png"), default="auto")
    cmd.add_argument("--out-dir", default=".vizbio/assets/biocartoon/items")
    cmd.add_argument("--manifest", default=".vizbio/assets/biocartoon/manifest.json")
    cmd.add_argument("--biocartoon-bin", default="biocartoon")
    cmd.add_argument("--force", action="store_true", help="allow replacement if upstream bytes changed")
    molecules = sub.add_parser("molecules", help="structure-derived mol-blender rendering (optional)")
    molecular_sub = molecules.add_subparsers(dest="molecular_command", required=True)
    diagnose = molecular_sub.add_parser("doctor", help="run upstream mol-blender doctor")
    diagnose.add_argument("--mol-blender-bin", default="mol-blender")
    render = molecular_sub.add_parser("render", help="delegate PDB/mmCIF/PSE/JSON render to mol-blender")
    render.add_argument("source", help="local trusted structure file (never a bare sequence)")
    render.add_argument("-o", "--output", required=True, help="new local PNG filename")
    render.add_argument("--preset", default=None)
    render.add_argument("--style-json", default=None, help="local upstream style file")
    render.add_argument("--rough", action="store_true")
    render.add_argument("--save-blend", action="store_true")
    render.add_argument("--trusted-pse", action="store_true", help="opt in to executing a trusted PyMOL PSE")
    render.add_argument("--animation", choices=("360", "rock"))
    render.add_argument("--duration", type=float)
    render.add_argument("--fps", type=int)
    render.add_argument("--gif", action="store_true")
    render.add_argument("--rock-angle", type=float)
    render.add_argument("--timeout", type=int, default=900)
    render.add_argument("--mol-blender-bin", default="mol-blender")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "assets" and args.asset_command == "biocartoon-acquire":
        try:
            record = acquire_biocartoon_asset(
                args.asset_id,
                out_dir=args.out_dir,
                manifest_path=args.manifest,
                preferred_format=args.format,
                biocartoon_bin=args.biocartoon_bin,
                force=args.force,
            )
        except (ValueError, OSError, RuntimeError, TimeoutError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
        print(json.dumps({"ok": True, "asset": record}, indent=2, ensure_ascii=False))
        return 0
    if args.command == "molecules":
        try:
            if args.molecular_command == "doctor":
                report = molecular_doctor(executable=args.mol_blender_bin)
            else:
                report = render_structure(
                    args.source, args.output, executable=args.mol_blender_bin,
                    preset=args.preset, style_json=args.style_json,
                    rough=args.rough, save_blend=args.save_blend,
                    trusted_pse=args.trusted_pse, animation=args.animation,
                    duration=args.duration, fps=args.fps, gif=args.gif,
                    rock_angle=args.rock_angle, timeout=args.timeout,
                )
        except (ValueError, OSError, RuntimeError, TimeoutError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
        print(json.dumps({"ok": True, "molecular": report}, indent=2, ensure_ascii=False))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
