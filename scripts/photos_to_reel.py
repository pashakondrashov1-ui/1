#!/usr/bin/env python3
"""
Generate a vertical Instagram Reel (9:16) of a fixed total length from a folder of photos.

Usage:
    python photos_to_reel.py -i ./photos -o reel.mp4
    python photos_to_reel.py -i ./photos -o reel.mp4 --duration 20 --audio music.mp3 --no-zoom

Requires: moviepy, pillow  (pip install -r requirements.txt)
"""

import argparse
import glob
import os
import sys

from moviepy.editor import (
    ImageClip,
    CompositeVideoClip,
    AudioFileClip,
    afx,
)

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff")


def collect_images(input_dir: str) -> list[str]:
    files = []
    for ext in IMAGE_EXTS:
        files.extend(glob.glob(os.path.join(input_dir, f"*{ext}")))
        files.extend(glob.glob(os.path.join(input_dir, f"*{ext.upper()}")))
    files = sorted(set(files))
    if not files:
        raise SystemExit(f"No images found in {input_dir!r}")
    return files


def fit_clip(clip: ImageClip, size: tuple[int, int]) -> ImageClip:
    """Resize+crop an image clip to exactly `size`, preserving aspect ratio (cover, not letterbox)."""
    target_w, target_h = size
    clip = clip.resize(height=target_h) if clip.w / clip.h > target_w / target_h else clip.resize(width=target_w)
    clip = clip.crop(
        x_center=clip.w / 2,
        y_center=clip.h / 2,
        width=target_w,
        height=target_h,
    )
    return clip


def with_ken_burns(clip: ImageClip, zoom_ratio: float = 0.08) -> ImageClip:
    """Slow, subtle zoom-in over the clip's duration for a less static look."""
    duration = clip.duration
    return clip.resize(lambda t: 1 + zoom_ratio * (t / duration))


def build_reel(
    images: list[str],
    total_duration: float,
    fps: int,
    size: tuple[int, int],
    transition: float,
    zoom: bool,
) -> CompositeVideoClip:
    n = len(images)
    # total = n * per_image_duration + transition  (see photos_to_video.py for derivation)
    per_image = (total_duration - transition) / n
    if per_image <= 0:
        raise SystemExit(
            f"--duration {total_duration}s is too short for {n} photos with a {transition}s transition. "
            f"Use fewer photos, a shorter transition, or a longer duration."
        )

    clips = []
    for path in images:
        clip = ImageClip(path).set_duration(per_image + transition)
        clip = fit_clip(clip, size)
        if zoom:
            clip = with_ken_burns(clip)
        clips.append(clip)

    positioned = []
    t = 0.0
    for i, clip in enumerate(clips):
        c = clip.set_start(t)
        if i > 0:
            c = c.crossfadein(transition)
        positioned.append(c)
        t += per_image

    final_duration = t + transition
    return CompositeVideoClip(positioned, size=size).set_duration(final_duration)


def main():
    parser = argparse.ArgumentParser(description="Build a vertical Instagram Reel from photos.")
    parser.add_argument("-i", "--input", required=True, help="Folder with photos")
    parser.add_argument("-o", "--output", default="reel.mp4", help="Output video file (default: reel.mp4)")
    parser.add_argument("--duration", type=float, default=20.0, help="Total reel length in seconds (default: 20)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--width", type=int, default=1080, help="Output width (default: 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Output height (default: 1920, i.e. 9:16)")
    parser.add_argument("--transition", type=float, default=0.5, help="Crossfade duration in seconds (default: 0.5)")
    parser.add_argument("--no-zoom", action="store_true", help="Disable the Ken Burns zoom effect")
    parser.add_argument("--audio", help="Background music file (trimmed/looped to fit and faded out)")
    args = parser.parse_args()

    images = collect_images(args.input)
    print(f"Found {len(images)} images")

    reel = build_reel(
        images=images,
        total_duration=args.duration,
        fps=args.fps,
        size=(args.width, args.height),
        transition=args.transition,
        zoom=not args.no_zoom,
    )

    if args.audio:
        audio = AudioFileClip(args.audio)
        if audio.duration < reel.duration:
            audio = audio.fx(afx.audio_loop, duration=reel.duration)
        else:
            audio = audio.subclip(0, reel.duration)
        reel = reel.set_audio(audio.audio_fadeout(1.0))

    reel.write_videofile(args.output, fps=args.fps, codec="libx264", audio_codec="aac", bitrate="8M")


if __name__ == "__main__":
    sys.exit(main())
