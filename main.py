"""Animated Wallpapers: generate and cycle gradient wallpaper frames."""

import argparse
import json
import time
from pathlib import Path

from wallpaper import apply_wallpaper, save_ppm_frame


def load_config(path: Path) -> dict:
    defaults = {
        "width": 640,
        "height": 360,
        "interval_seconds": 1.0,
        "frames": 60,
        "output_dir": "frames",
    }
    if path and path.exists():
        with path.open(encoding="utf-8") as handle:
            defaults.update(json.load(handle))
    return defaults


def frame_bytes(width: int, height: int, index: int, total: int) -> bytes:
    phase = (index / max(total, 1)) * 6.283185307179586
    pixels = bytearray()
    for y in range(height):
        for x in range(width):
            nx = x / max(width - 1, 1)
            ny = y / max(height - 1, 1)
            wave = 0.5 + 0.5 * ((nx - 0.5) * 2.0 + (ny - 0.5) * 2.0 + phase * 0.15)
            red = int(40 + 160 * wave)
            green = int(80 + 120 * (1.0 - ny))
            blue = int(120 + 110 * nx)
            pixels.extend((red, green, blue))
    return bytes(pixels)


def main() -> None:
    parser = argparse.ArgumentParser(description="Animated Wallpapers")
    parser.add_argument("--config", type=Path, default=Path("config.example.json"))
    args = parser.parse_args()
    config = load_config(args.config)
    width = int(config["width"])
    height = int(config["height"])
    total = int(config["frames"])
    interval = float(config["interval_seconds"])
    output_dir = Path(config["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Animating {total} frames at {width}x{height}; Ctrl+C to stop.")
    try:
        index = 0
        while True:
            data = frame_bytes(width, height, index, total)
            path = output_dir / f"frame_{index:04d}.ppm"
            save_ppm_frame(path, width, height, data)
            applied = apply_wallpaper(path)
            status = "applied" if applied else "saved only"
            print(f"Frame {index + 1}/{total}: {path} ({status})")
            index = (index + 1) % total
            time.sleep(interval)
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
