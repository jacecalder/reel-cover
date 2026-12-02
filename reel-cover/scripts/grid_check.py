#!/usr/bin/env python3
"""Show each 9:16 cover as Instagram shows it on the profile grid.

The profile grid shows the centre 3:4 crop of a 9:16 reel cover: 12.5% of the
height is cut at the top and 12.5% at the bottom. This script NEVER changes the
cover; it writes one preview sheet: for every cover the full frame with the crop
drawn on it, and next to it the grid view itself.

Usage: python3 grid_check.py out.jpg cover1.png [cover2.png ...]
Pass only if the whole title (kicker included) and the key visual sit inside
the red frame with a visible margin.
"""
import sys
from PIL import Image, ImageDraw

def main():
    out, covers = sys.argv[1], sys.argv[2:]
    H = 800; W = H * 9 // 16; GW = H * 3 // 4 * 3 // 4  # grid tile shown 3:4
    tiles = []
    for p in covers:
        im = Image.open(p).convert("RGB")
        w, h = im.size
        cut = round(h * 0.125)
        full = im.resize((W, H)); d = ImageDraw.Draw(full)
        y0, y1 = round(H * 0.125), round(H * 0.875)
        d.rectangle([0, y0, W - 1, y1], outline=(255, 0, 0), width=4)
        grid = im.crop((0, cut, w, h - cut)).resize((W, round(W * 4 / 3)))
        tiles.append((full, grid))
    sheet = Image.new("RGB", (len(tiles) * (2 * W + 30), H), "white")
    x = 0
    for full, grid in tiles:
        sheet.paste(full, (x, 0)); sheet.paste(grid, (x + W + 10, (H - grid.height) // 2)); x += 2 * W + 30
    sheet.save(out, quality=85)
    print("wrote", out)

if __name__ == "__main__":
    main()
