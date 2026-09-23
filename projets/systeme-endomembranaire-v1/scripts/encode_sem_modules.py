"""Encode the text-free cutaway animation with and without transparency."""

import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run_id")
    args = parser.parse_args()
    if not args.run_id or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in args.run_id):
        raise ValueError("Invalid run ID.")
    folder = Path(__file__).resolve().parents[1]/"renders"/"modules"/args.run_id
    frames = folder/"frames"
    if not all((frames/f"vesicle-{frame:04d}.png").is_file() for frame in range(1,145)):
        raise FileNotFoundError("The complete 144-frame sequence is required.")
    sequence = str(frames/"vesicle-%04d.png")
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n", "-framerate", "24", "-i", sequence,
        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-crf", "30", "-b:v", "0",
        "-row-mt", "1", str(folder/"vesicle-cutaway-transparent.webm")
    ], check=True)
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n", "-f", "lavfi", "-i",
        "color=c=0xf7f6f1:s=960x960:r=24", "-framerate", "24", "-i", sequence,
        "-filter_complex", "[0:v][1:v]overlay=shortest=1:format=auto,format=yuv420p[out]",
        "-map", "[out]", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-t", "6",
        "-movflags", "+faststart", str(folder/"vesicle-cutaway.mp4")
    ], check=True)


if __name__ == "__main__":
    main()
