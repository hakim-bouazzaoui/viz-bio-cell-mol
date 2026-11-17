#!/usr/bin/env python3
"""Optional GIF from a finished MP4; never replace the editable Manimble deck."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def convert(src: Path, dest: Path, *, width: int = 720, fps: int = 12, force: bool = False) -> Path:
    src, dest = src.expanduser().resolve(), dest.expanduser().resolve()
    if not src.is_file() or src.suffix.lower() != ".mp4":
        raise ValueError("Le fichier source doit être un MP4 existant")
    if dest.suffix.lower() != ".gif" or src == dest:
        raise ValueError("La sortie doit être un .gif différent de la source")
    if not 1 <= fps <= 30 or not 64 <= width <= 2048 or width % 2:
        raise ValueError("FPS entre 1 et 30 ; largeur paire entre 64 et 2048")
    if dest.exists() and not force:
        raise FileExistsError("Le GIF existe déjà ; utiliser --force après vérification")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg est nécessaire pour convertir un MP4 en GIF")
    dest.parent.mkdir(parents=True, exist_ok=True)
    filters = (
        f"fps={fps},scale={width}:-1:flags=lanczos,split[a][b];"
        "[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer"
    )
    args = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
        "-y" if force else "-n", "-i", str(src),
        "-filter_complex", filters, "-loop", "0", str(dest),
    ]
    subprocess.run(args, check=True, timeout=180)
    if not dest.is_file() or dest.stat().st_size == 0:
        raise RuntimeError("FFmpeg n'a pas produit de GIF valide")
    return dest


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert a Manimble MP4 into a short GIF preview")
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", required=True, type=Path)
    parser.add_argument("--width", type=int, default=720)
    parser.add_argument("--fps", type=int, default=12)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    print(convert(args.input, args.output, width=args.width, fps=args.fps, force=args.force))


if __name__ == "__main__":
    main()
