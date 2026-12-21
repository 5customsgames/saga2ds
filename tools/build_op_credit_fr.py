"""Add centered credit line "Traduction française : 5CUSTOMS" above copyright in data/op/op_logo_down."""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom
from PIL import Image

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/op_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"

# Crisp 5px-tall pixel font matching the exact square/pixel aesthetic of © 1990,2009 SQUARE ENIX.
FONT_5PX: dict[str, list[str]] = {
    " ": ["00", "00", "00", "00", "00"],
    ":": ["0", "1", "0", "1", "0"],
    "5": ["1111", "1000", "1110", "0001", "1110"],
    "C": ["0111", "1000", "1000", "1000", "0111"],
    "M": ["10001", "11011", "10101", "10001", "10001"],
    "O": ["0110", "1001", "1001", "1001", "0110"],
    "S": ["0111", "1000", "0110", "0001", "1110"],
    "T": ["11111", "00100", "00100", "00100", "00100"],
    "U": ["1001", "1001", "1001", "1001", "0110"],
    "a": ["0000", "0110", "1010", "1010", "0111"],
    "c": ["000", "011", "100", "100", "011"],
    "d": ["001", "011", "101", "101", "011"],
    "e": ["0000", "0110", "1111", "1000", "0111"],
    "f": ["011", "010", "111", "010", "010"],
    "i": ["1", "0", "1", "1", "1"],
    "n": ["000", "110", "101", "101", "101"],
    "o": ["000", "010", "101", "101", "010"],
    "r": ["000", "101", "110", "100", "100"],
    "s": ["000", "011", "110", "011", "110"],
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
    tile_w = 32
    tile_h = (ntiles + tile_w - 1) // tile_w
    target = tile_w * tile_h
    if target > ntiles:
        tile_bytes += b"\x00" * ((target - ntiles) * 32)
    rahc_body = struct.pack("<HHIIIII", tile_h, tile_w, 3, 0, 0, len(tile_bytes), 0x18) + tile_bytes
    rahc = b"RAHC" + struct.pack("<I", 8 + len(rahc_body)) + rahc_body
    sopc = b"SOPC" + struct.pack("<IIHH", 0x10, 0, tile_w, tile_h)
    ncgr = b"RGCN" + struct.pack("<HHIHH", 0xFEFF, 0x0101, 16 + len(rahc) + len(sopc), 0x10, 2) + rahc + sopc
    raw = struct.pack(f"<{len(entries)}H", *entries)
    nrcs_body = struct.pack("<HHII", sw, sh, 0, len(raw)) + raw
    nrcs = b"NRCS" + struct.pack("<I", 8 + len(nrcs_body)) + nrcs_body
    nscr = b"RCSN" + struct.pack("<HHIHH", 0xFEFF, 0x0100, 16 + len(nrcs), 0x10, 1) + nrcs
    return ncgr, nscr


def render_credit(text: str) -> list[tuple[int, int]]:
    pts: list[tuple[int, int]] = []
    cx = 0
    for ch in text:
        base = "c" if ch == "ç" else ch
        g = FONT_5PX[base]
        gw = len(g[0])
        for ry, row in enumerate(g):
            for rx, bit in enumerate(row):
                if bit == "1":
                    pts.append((cx + rx, ry))
        if ch == "ç":
            # Crisp 1px cedilla under 'c'
            pts.append((cx + 1, 5))
        cx += gw + 1
    return pts


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    pal = read_nclr(rom.getFileByName("data/op/op_logo_down.NCLR"))
    img, sw, sh = decode_indices(
        rom.getFileByName("data/op/op_logo_down.NCGR"),
        rom.getFileByName("data/op/op_logo_down.NSCR"),
    )
    # Shift original copyright line down 1px? Keep it at rows 8..15 (already sits at y=7..14).
    # Clear top band y=0..6 and render centered "Traduction française : 5CUSTOMS"
    pts = render_credit("Traduction française : 5CUSTOMS")
    tw = max(x for x, _ in pts) + 1
    ox = (sw - tw) // 2
    oy = 0
    fg = {(ox + x, oy + y) for x, y in pts if 0 <= oy + y < 7}
    # Subtle blue-tinted AA outline on neighbors matching © 1990,2009 SQUARE ENIX style
    for x, y in fg:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < sw and 0 <= ny < 7 and (nx, ny) not in fg:
                img[ny][nx] = 3
    for x, y in fg:
        img[y][x] = 7

    ncgr, nscr = pack_4bpp_dedup(img, sw, sh)
    (OUT_DIR / "op_logo_down.NCGR").write_bytes(ncgr)
    (OUT_DIR / "op_logo_down.NSCR").write_bytes(nscr)

    # Save preview
    prev = Image.new("RGB", (sw, sh))
    ppx = prev.load()
    for y in range(sh):
        for x in range(sw):
            ci = img[y][x]
            ppx[x, y] = pal[ci] if ci < len(pal) else (0, 0, 0)
    prev.save(PREVIEW_DIR / "op_logo_down_fr.png")
    print(f"op_logo_down FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B (tw={tw}px)")


if __name__ == "__main__":
    main()
