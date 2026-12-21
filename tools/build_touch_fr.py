"""Generate localized French intro prompt sprite: data/0_title/touch.NCGR (128x16 x 4 pulse frames, 8bpp)."""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/title_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"


def read_nclr(d: bytes) -> list[tuple[int, int, int]]:
    pos = 16
    pal: list[tuple[int, int, int]] = []
    while pos < len(d):
        m = d[pos : pos + 4]
        sz = struct.unpack("<I", d[pos + 4 : pos + 8])[0]
        if m == b"TTLP":
            ps = struct.unpack("<I", d[pos + 16 : pos + 20])[0]
            if ps == 0 or ps > sz - 24:
                ps = sz - 24
            raw = d[pos + 24 : pos + 24 + ps]
            for i in range(0, len(raw) - 1, 2):
                c = struct.unpack("<H", raw[i : i + 2])[0]
                pal.append(((c & 31) * 8, ((c >> 5) & 31) * 8, ((c >> 10) & 31) * 8))
        pos += sz
    return pal


def nearest_pal(r: int, g: int, b: int, pal: list[tuple[int, int, int]], cache: dict) -> int:
    key = (r >> 2, g >> 2, b >> 2)
    if key not in cache:
        best_i, best_d = 1, 10**9
        for i in range(1, len(pal)):  # index 0 is transparent!
            pr, pg, pb = pal[i]
            d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
            if d < best_d:
                best_d = d
                best_i = i
        cache[key] = best_i
    return cache[key]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    rom = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    jp_ncgr = bytearray(rom.getFileByName("data/0_title/touch.NCGR"))
    pal = read_nclr(rom.getFileByName("data/0_title/touch.NCLR"))
    assert len(jp_ncgr) == 8304

    sw, sh = 128, 16
    text = "Touchez l’écran"
    font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 12)

    # Create fill and outline masks
    fill_mask = Image.new("L", (sw, sh), 0)
    out_mask = Image.new("L", (sw, sh), 0)
    df = ImageDraw.Draw(fill_mask)
    do = ImageDraw.Draw(out_mask)
    bb = df.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x = (sw - tw) // 2 - bb[0]
    y = (sh - th) // 2 - bb[1]
    do.text((x, y), text, font=font, fill=255, stroke_width=1, stroke_fill=255)
    df.text((x, y), text, font=font, fill=255)

    # 4 pulse frames matching the original animation (bright white -> cool dimmed blue)
    frame_styles = [
        ((248, 248, 248), (15, 25, 55)),    # Frame 0: brightest white
        ((210, 224, 240), (15, 30, 65)),    # Frame 1: slight blue tint
        ((148, 184, 220), (15, 35, 78)),    # Frame 2: medium blue-white
        ((96, 140, 192), (12, 28, 72)),     # Frame 3: dimmest blue pulse
    ]

    cache: dict = {}
    out_tiles = bytearray(jp_ncgr[48 : 48 + 8256])  # preserve bank 4 (tile 128)
    preview = Image.new("RGB", (sw, sh * 4), (10, 25, 70))
    ppx = preview.load()
    fmp = fill_mask.load()
    omp = out_mask.load()

    for fi, (fill_rgb, out_rgb) in enumerate(frame_styles):
        idx_img = [[0] * sw for _ in range(sh)]
        for py in range(sh):
            for px in range(sw):
                fv = fmp[px, py]
                ov = omp[px, py]
                if fv >= 40:
                    a = fv / 255.0
                    r = int(out_rgb[0] * (1 - a) + fill_rgb[0] * a)
                    g = int(out_rgb[1] * (1 - a) + fill_rgb[1] * a)
                    b = int(out_rgb[2] * (1 - a) + fill_rgb[2] * a)
                    ci = nearest_pal(r, g, b, pal, cache)
                    idx_img[py][px] = ci
                    ppx[px, fi * sh + py] = pal[ci]
                elif ov >= 40:
                    ci = nearest_pal(out_rgb[0], out_rgb[1], out_rgb[2], pal, cache)
                    idx_img[py][px] = ci
                    ppx[px, fi * sh + py] = pal[ci]

        # Pack into 4 OAMs of 32x16 (each OAM = 4x2 = 8 tiles, 8bpp = 64 bytes/tile)
        base_tile = fi * 32
        for oi in range(4):
            ox = oi * 32
            for ty in range(2):
                for tx in range(4):
                    ti = base_tile + oi * 8 + ty * 4 + tx
                    tbase = ti * 64
                    for y8 in range(8):
                        for x8 in range(8):
                            out_tiles[tbase + y8 * 8 + x8] = idx_img[ty * 8 + y8][ox + tx * 8 + x8]

    jp_ncgr[48 : 48 + 8256] = out_tiles
    (OUT_DIR / "touch.NCGR").write_bytes(jp_ncgr)
    preview.save(PREVIEW_DIR / "touch_fr.png")
    print(f"touch.NCGR FR built: {len(jp_ncgr)}B (exact match to JP)")


if __name__ == "__main__":
    main()
