"""Shrink model textures for the Web build only (run in CI before the Web import).

The 2048px model textures make the Web .pck ~260 MB. Browsers need it far smaller, so the Web
workflow halves (or more) every model texture in its own checkout. The repo files are never committed
changed. Usage: python3 tools/web_shrink_textures.py [max_px]
"""
import pathlib
import sys

from PIL import Image

MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
root = pathlib.Path(__file__).resolve().parent.parent / "assets" / "models"
count = 0
for path in list(root.rglob("*.jpg")) + list(root.rglob("*.png")):
    with Image.open(path) as im:
        if max(im.size) <= MAX:
            continue
        im.thumbnail((MAX, MAX), Image.LANCZOS)
        if path.suffix == ".jpg":
            im.convert("RGB").save(path, quality=88)
        else:
            im.save(path, optimize=True)
        count += 1
print(f"shrunk {count} textures to <= {MAX}px")
