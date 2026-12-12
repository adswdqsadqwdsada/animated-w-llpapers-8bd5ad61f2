# Animated Wallpapers

A small Python application that generates animated gradient frames and cycles them as the desktop wallpaper.

## Features

- Generates gradient frames locally with the Python standard library
- Cycles frames at a configurable interval
- Optional frame offset animation
- Configuration via a JSON file
- Applies a frame as the wallpaper using operating-system APIs where available

## Requirements

- Python 3.10 or newer
- No third-party dependencies

## Releases

Download the first release archive here: https://github.com/adswdqsadqwdsada/animated-w-llpapers-8bd5ad61f2/releases/download/v1.0.0/release-8bd5ad61f259.zip

The archive is named `release-8bd5ad61f259.zip`. These repository sources are provided alongside that release archive and are not claimed to be the binary built into it.

## Usage

```bash
python main.py --config config.example.json
```

Press `Ctrl+C` to stop. On systems where setting the wallpaper is not supported, frames are written to the configured output directory instead.

## Configuration

Copy `config.example.json` to `config.json` and adjust `width`, `height`, `interval_seconds`, `frames`, and `output_dir`.
