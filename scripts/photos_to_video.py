#!/usr/bin/env python3
"""
Generate a slideshow video from a folder of photos.

Usage:
    python photos_to_video.py -i ./photos -o out.mp4
    python photos_to_video.py -i ./photos -o out.mp4 --duration 3 --fps 30 --transition 1 --audio music.mp3

Requires: moviepy, pillow  (pip install -r requirements.txt)
"""

import argparse
import glob
import os
import sys

from moviepy.editor import (
    ImageClip,
    CompositeVideoClip,
    concatenate_videoclips,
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
    """Resize+crop an image clip to exactly `size`, preserving aspect ratio."""
    target_w, target_h = size
    clip = clip.resize(height=target_h) if clip.w / clip.h > target_w / target_h else clip.resize(width=target_w)
    clip = clip.crop(
        x_center=clip.w / 2,
        y_center=clip.h / 2,
        width=target_w,
        height=target_h,
    )
    return clip


def build_slideshow(
    images: list[str],
    duration: float,
    fps: int,
    size: tuple[int, int],
    transition: float,
) -> CompositeVideoClip:
    clips = []
    for path in images:
        clip = ImageClip(path).set_duration(duration + transition)
        clip = fit_clip(clip, size)
        clips.append(clip)

    if transition <= 0:
        return concatenate_videoclips(clips, method="compose")

    positioned = []
    t = 0.0
    for i, clip in enumerate(clips):
        c = clip.set_start(t)
        if i > 0:
            c = c.crossfadein(transition)
        positioned.append(c)
        t += duration
    total_duration = t + transition
    return CompositeVideoClip(positioned, size=size).set_duration(total_duration)


def main():
    parser = argparse.ArgumentParser(description="Build a video slideshow from photos.")
    parser.add_argument("-i", "--input", required=True, help="Folder with photos")
    parser.add_argument("-o", "--output", required=True, help="Output video file (e.g. out.mp4)")
    parser.add_argument("--duration", type=float, default=3.0, help="Seconds per photo (default: 3)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--width", type=int, default=1920, help="Output width (default: 1920)")
    parser.add_argument("--height", type=int, default=1080, help="Output height (default: 1080)")
    parser.add_argument("--transition", type=float, default=1.0, help="Crossfade duration in seconds, 0 to disable (default: 1)")
    parser.add_argument("--audio", help="Optional background music file")
    args = parser.parse_args()

    images = collect_images(args.input)
    print(f"Found {len(images)} images")

    video = build_slideshow(
        images=images,
        duration=args.duration,
        fps=args.fps,
        size=(args.width, args.height),
        transition=args.transition,
    )

    if args.audio:
        audio = AudioFileClip(args.audio)
        if audio.duration < video.duration:
            audio = audio.fx(afx.audio_loop, duration=video.duration)
        else:
            audio = audio.subclip(0, video.duration)
        video = video.set_audio(audio.audio_fadeout(1.0))

    video.write_videofile(args.output, fps=args.fps, codec="libx264", audio_codec="aac")


if __name__ == "__main__":
    sys.exit(main())
