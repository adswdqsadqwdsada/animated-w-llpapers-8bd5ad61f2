"""Helpers for saving frames and applying a wallpaper."""

import sys
from pathlib import Path


def save_ppm_frame(path: Path, width: int, height: int, pixels: bytes) -> None:
    header = f"P6\n{width} {height}\n255\n".encode("ascii")
    path.write_bytes(header + pixels)


def apply_wallpaper(path: Path) -> bool:
    absolute = str(path.resolve())
    try:
        if sys.platform.startswith("win"):
            import ctypes
            return ctypes.windll.user32.SystemParametersInfoW(20, 0, absolute, 3) != 0
        if sys.platform == "darwin":
            import subprocess
            script = f'tell application "Finder" to set desktop picture to POSIX file "{absolute}"'
            return subprocess.run(["osascript", "-e", script], check=False).returncode == 0
        if sys.platform.startswith("linux"):
            import shutil
            import subprocess
            if shutil.which("gsettings"):
                uri = f"file://{absolute}"
                return subprocess.run(
                    ["gsettings", "set", "org.gnome.desktop.background", "picture-uri", uri],
                    check=False,
                ).returncode == 0
    except Exception:
        return False
    return False
