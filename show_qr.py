#!/usr/bin/env python3
"""Render a PNG QR to a terminal-friendly ASCII art using block characters.

Reads the file `github_qr.png` in the repo root by default.
"""
from pathlib import Path
from PIL import Image


def render_ascii(path: Path, invert: bool = False, scale: int = 1) -> None:
    img = Image.open(path).convert("L")
    # Resize small if extremely large (keep aspect)
    w, h = img.size
    if max(w, h) > 200:
        ratio = 200 / max(w, h)
        img = img.resize((int(w * ratio), int(h * ratio)), Image.NEAREST)

    # Threshold to black/white
    bw = img.point(lambda p: 0 if p < 128 else 255, '1')
    px = bw.load()

    rows = []
    for y in range(bw.height):
        line = []
        for x in range(bw.width):
            v = px[x, y]
            if invert:
                v = 255 - v
            line.append('██' if v == 0 else '  ')
        rows.append(''.join(line))

    # print with a tiny margin
    print('\n'.join(rows))


if __name__ == '__main__':
    p = Path(__file__).parent / 'github_qr.png'
    if not p.exists():
        print(f"File not found: {p}\nRun the generator first to create 'github_qr.png'.")
    else:
        render_ascii(p)
