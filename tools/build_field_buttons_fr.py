"""Generate localized French small UI buttons in data/menu/bg1/:
- w_talk   (32x32, 2 states): "Talk"    -> "Parler"
- w_abi    (32x48, 3 states): "Ability" -> "Comp."
- w_tmenu2 (32x32, 2 states): "Top"     -> "Haut"
- irekae   (48x16, 1 state):  "SWITCH"  -> "ÉCHANGE"
"""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/menu_bg1_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"

# Ultra-crisp 3x5 bitmap font so labels fit cleanly inside 24-36px wide DS buttons.
FONT_3X5: dict[str, list[str]] = {
    " ": ["0", "0", "0", "0", "0"],
    ".": ["0", "0", "0", "0", "1"],
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "N": ["101", "111", "111", "111", "101"],
    "P": ["110", "101", "110", "100", "100"],
    "a": ["000", "011", "101", "101", "011"],
    "e": ["000", "010", "111", "100", "011"],
    "l": ["10", "10", "10", "10", "01"],
    "m": ["00000", "11010", "10101", "10101", "10001"],
    "o": ["000", "010", "101", "101", "010"],
    "p": ["000", "110", "101", "110", "100"],
    "r": ["000", "110", "100", "100", "100"],
    "t": ["010", "111", "010", "010", "011"],
    "u": ["000", "101", "101", "101", "011"],
}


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


def decode_indices(ncgr_d: bytes, nscr_d: bytes) -> tuple[list[list[int]], int, int]:
    h, w, fmt, mapm, flag, dlen, doff = struct.unpack("<HHIIIII", ncgr_d[24:48])
    tiles = ncgr_d[24 + doff : 24 + doff + dlen]
    sw, sh, mode, sdlen = struct.unpack("<HHII", nscr_d[24:36])
    entries = struct.unpack(f"<{sdlen // 2}H", nscr_d[36 : 36 + sdlen])
    tw, th = sw // 8, sh // 8
    img = [[0] * sw for _ in range(sh)]
    for ty in range(th):
        for tx in range(tw):
            e = entries[ty * tw + tx]
            tidx = e & 0x3FF
            hflip = (e >> 10) & 1
            vflip = (e >> 11) & 1
            tb = tiles[tidx * 32 : (tidx + 1) * 32]
            for y in range(8):
                for x in range(8):
                    sx = 7 - x if hflip else x
                    sy = 7 - y if vflip else y
                    b = tb[sy * 4 + sx // 2]
                    img[ty * 8 + y][tx * 8 + x] = (b & 0xF) if (sx % 2 == 0) else (b >> 4)
    return img, sw, sh


def pack_4bpp_dedup(img: list[list[int]], sw: int, sh: int) -> tuple[bytes, bytes]:
    tw, th = sw // 8, sh // 8
    tile_map: dict[bytes, int] = {}
    tiles: list[bytes] = []
    entries: list[int] = []
    for ty in range(th):
        for tx in range(tw):
            tb = bytearray(32)
            for y in range(8):
                for x in range(0, 8, 2):
                    c0 = img[ty * 8 + y][tx * 8 + x] & 0xF
                    c1 = img[ty * 8 + y][tx * 8 + x + 1] & 0xF
                    tb[y * 4 + x // 2] = c0 | (c1 << 4)
            key = bytes(tb)
            if key not in tile_map:
                tile_map[key] = len(tiles)
                tiles.append(key)
            entries.append(tile_map[key])

    tile_bytes = b"".join(tiles)
    ntiles = len(tiles)
    rahc_body = struct.pack("<HHIIIII", 1, ntiles, 3, 0, 0, len(tile_bytes), 0x18) + tile_bytes
    rahc = b"RAHC" + struct.pack("<I", 8 + len(rahc_body)) + rahc_body
    sopc = b"SOPC" + struct.pack("<IIHH", 0x10, 0, ntiles, 1)
    ncgr = b"RGCN" + struct.pack("<HHIHH", 0xFEFF, 0x0101, 16 + len(rahc) + len(sopc), 0x10, 2) + rahc + sopc
    raw = struct.pack(f"<{len(entries)}H", *entries)
    nrcs_body = struct.pack("<HHII", sw, sh, 0, len(raw)) + raw
    nrcs = b"NRCS" + struct.pack("<I", 8 + len(nrcs_body)) + nrcs_body
    nscr = b"RCSN" + struct.pack("<HHIHH", 0xFEFF, 0x0100, 16 + len(nrcs), 0x10, 1) + nrcs
    return ncgr, nscr


def draw_micro_text(
    img: list[list[int]],
    text: str,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    fg_idx: int,
    bg_idx: int,
    out_idx: int,
) -> None:
    # Clear box
    for y in range(y0, y1):
        for x in range(x0, x1):
            img[y][x] = bg_idx
    # Compute pixel coords
    pts: set[tuple[int, int]] = set()
    cx = 0
    for ch in text:
        g = FONT_3X5[ch]
        for ry, row in enumerate(g):
            for rx, bit in enumerate(row):
                if bit == "1":
                    pts.add((cx + rx, ry))
        cx += len(g[0]) + 1
    tw = max((x for x, _ in pts), default=0) + 1
    ox = x0 + max(0, (x1 - x0 - tw) // 2)
    oy = y0 + max(0, (y1 - y0 - 5) // 2)
    fg = {(ox + x, oy + y) for x, y in pts}
    for x, y in fg:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                nx, ny = x + dx, y + dy
                if x0 <= nx < x1 and y0 <= ny < y1 and (nx, ny) not in fg:
                    img[ny][nx] = out_idx
    for x, y in fg:
        if x0 <= x < x1 and y0 <= y < y1:
            img[y][x] = fg_idx


def render_preview(img: list[list[int]], pal: list[tuple[int, int, int]]) -> Image.Image:
    h, w = len(img), len(img[0])
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            ci = img[y][x]
            px[x, y] = pal[ci] if ci < len(pal) else (255, 0, 255)
    return im


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    pal = read_nclr(rom.getFileByName("data/menu/bg1/w_ttl00.NCLR"))

    # 1. w_talk (32x32, 2 states): "Parler"
    img, sw, sh = decode_indices(
        rom.getFileByName("data/menu/bg1/w_talk.NCGR"),
        rom.getFileByName("data/menu/bg1/w_talk.NSCR"),
    )
    # State 0 (top, y=5..12): light text on dark slate bg with red outline
    draw_micro_text(img, "Parler", 3, 5, 29, 12, fg_idx=12, bg_idx=3, out_idx=13)
    # State 1 (bottom, y=21..28): dark text on light cream bg (highlighted button!)
    draw_micro_text(img, "Parler", 3, 21, 29, 28, fg_idx=1, bg_idx=12, out_idx=12)
    ncgr, nscr = pack_4bpp_dedup(img, sw, sh)
    (OUT_DIR / "w_talk.NCGR").write_bytes(ncgr)
    (OUT_DIR / "w_talk.NSCR").write_bytes(nscr)
    render_preview(img, pal).save(PREVIEW_DIR / "w_talk_fr.png")
    print(f"w_talk FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B")

    # 2. w_tmenu2 (32x32, 2 states): keep list icon (x=3..11), replace "Top" (x=12..29) -> "Haut"
    img, sw, sh = decode_indices(
        rom.getFileByName("data/menu/bg1/w_tmenu2.NCGR"),
        rom.getFileByName("data/menu/bg1/w_tmenu2.NSCR"),
    )
    draw_micro_text(img, "Haut", 11, 5, 29, 12, fg_idx=12, bg_idx=3, out_idx=13)
    draw_micro_text(img, "Haut", 11, 21, 29, 28, fg_idx=1, bg_idx=12, out_idx=12)
    ncgr, nscr = pack_4bpp_dedup(img, sw, sh)
    (OUT_DIR / "w_tmenu2.NCGR").write_bytes(ncgr)
    (OUT_DIR / "w_tmenu2.NSCR").write_bytes(nscr)
    render_preview(img, pal).save(PREVIEW_DIR / "w_tmenu2_fr.png")
    print(f"w_tmenu2 FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B")


if __name__ == "__main__":
    main()
