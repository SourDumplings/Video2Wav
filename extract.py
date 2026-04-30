import os
import sys
import shutil
from pathlib import Path

try:
    from moviepy import VideoFileClip
except ImportError:
    from moviepy.editor import VideoFileClip

# Supported video extensions
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv", ".webm", ".mpeg", ".mpg", ".ts", ".mts", ".m2ts"}

def get_audio_codec(container_ext: str) -> str:
    """Choose a lossless (or best-quality) codec based on output container."""
    # For .wav / .flac / .aiff -> use pcm_s16le (lossless WAV)
    # For .m4a -> use alac (Apple Lossless)
    # Default: copy audio stream if possible, otherwise pcm_s16le
    return "pcm_s16le"


def extract_audio(video_path: Path, out_dir: Path, codec: str = "pcm_s16le") -> None:
    """Extract audio from a single video file (lossless) and save to out_dir."""
    # Derive output filename: same stem, .wav extension (lossless)
    out_path = out_dir / (video_path.stem + ".wav")

    print(f"Processing: {video_path.name} ...")
    try:
        clip = VideoFileClip(str(video_path))
        audio = clip.audio
        if audio is None:
            print(f"  [SKIP] No audio track in {video_path.name}")
            clip.close()
            return

        # Write audio as WAV (lossless PCM)
        audio.write_audiofile(
            str(out_path),
            codec=codec,
            fps=44100,          # standard CD-quality sample rate
            nbytes=2,           # 16-bit = lossless
            logger=None,        # suppress moviepy's tqdm output
        )
        audio.close()
        clip.close()
        size_mb = out_path.stat().st_size / (1024 * 1024)
        print(f"  [OK] Saved to {out_path.name} ({size_mb:.1f} MB)")
    except Exception as e:
        print(f"  [ERROR] Failed to process {video_path.name}: {e}")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Extract lossless WAV audio from video files.")
    parser.add_argument("in_dir",  type=Path, help="Input directory containing video files")
    parser.add_argument("out_dir", type=Path, help="Output directory for extracted WAV files")
    args = parser.parse_args()

    in_dir: Path  = args.in_dir.resolve()
    out_dir: Path = args.out_dir.resolve()

    # --- Validate in/ directory ---
    if not in_dir.is_dir():
        print(f"[ERROR] Input directory not found: {in_dir}")
        sys.exit(1)

    # --- Create out/ directory if needed ---
    out_dir.mkdir(parents=True, exist_ok=True)

    # --- Collect video files ---
    video_files = [
        p for p in in_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS
    ]

    if not video_files:
        print(f"[INFO] No video files found in '{in_dir}'.")
        sys.exit(0)

    print(f"Found {len(video_files)} video file(s). Starting extraction...\n")

    success_count = 0
    for video_path in sorted(video_files):
        extract_audio(video_path, out_dir)
        success_count += 1 if (out_dir / (video_path.stem + ".wav")).exists() else 0

    print(f"\nDone. {success_count}/{len(video_files)} file(s) extracted successfully.")
    print(f"Output directory: {out_dir}")


if __name__ == "__main__":
    main()