"""Encode the four verified Blender states as a 24-second teaching animatic."""

import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run_id")
    args = parser.parse_args()
    if not args.run_id or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in args.run_id):
        raise ValueError("Run ID must contain only letters, numbers, hyphens, and underscores.")
    directory = Path(__file__).resolve().parents[1] / "renders" / "module-02" / args.run_id
    for stage in (1, 2, 3, 0):
        if not (directory / f"stage-{stage}.png").is_file():
            raise FileNotFoundError(f"Missing rendered stage {stage}.")
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n", "-f", "concat", "-safe", "1",
        "-i", str(directory / "sequence.txt"), "-t", "24", "-vf", "fps=30,format=yuv420p",
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-movflags", "+faststart",
        str(directory / "module-02-animatique.mp4")
    ], check=True)


if __name__ == "__main__":
    main()
