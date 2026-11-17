"""Minimal, agent-neutral project command line (no custom icon search)."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from .biocartoon_acquire import acquire_biocartoon_asset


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
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
