"""Night Shift Operator: Retro-Futuristic Mission Patch.

Writes the mission-patch illustration card (patch.png, shipped beside
this file) to /output/entry.png. The artwork is a circular embroidered
patch: a retro robot operator in a headset, amber eye glowing, facing
a cream crescent moon over an amber control-panel horizon, in deep
navy, cream, amber and teal.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
ASSET_NAME = "patch.png"


def load_patch():
    """Return the raw PNG bytes of the patch artwork shipped in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(here, ASSET_NAME)
    with open(asset_path, "rb") as handle:
        return handle.read()


def write_entry(data):
    """Write data to /output/entry.png atomically, mode 644."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


def validate_patch(data):
    """Fail loudly if the asset is not a PNG within the gate's limits."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("patch asset is not a PNG file")
    if len(data) > 1024 * 1024:
        raise ValueError("patch asset exceeds the 1 MiB gate limit")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError("patch asset exceeds the 1024x1024 gate limit")


def main():
    data = load_patch()
    validate_patch(data)
    write_entry(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
