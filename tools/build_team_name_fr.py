"""Generate localized French TEAM NAME sprite: data/menu/cel/t_name_m.NCGR ("TEAM NAME" -> "ÉQUIPE")."""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/cel_fr"

# Exact 32x7 bitmap (row y=7 preserved untouched from JP).
# 0x31 = dark background, 0x9C = bright white text.
EQUIPE_32X7 = [
    "....#...........................",  # y=0: accent above É
    "...###...##..#..#.###.###..###..",  # y=1
    "...#....#..#.#..#..#..#..#.#....",  # y=2
    "...##...#..#.#..#..#..###..##...",  # y=3
    "...#....#.##.#..#..#..#....#....",  # y=4
    "...###...###..##..###.#....###..",  # y=5
    "................................",  # y=6
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    ncgr = bytearray(rom.getFileByName("data/menu/cel/t_name_m.NCGR"))
    assert len(ncgr) == 304
    h, w, fmt, mapm, flag, dlen, doff = struct.unpack("<HHIIIII", ncgr[24:48])
    tiles = bytearray(ncgr[24 + doff : 24 + doff + dlen])
    assert len(tiles) == 256

    for y, row in enumerate(EQUIPE_32X7):
        assert len(row) == 32
        for x, ch in enumerate(row):
            ti = x // 8
            tx = x % 8
            tiles[ti * 64 + y * 8 + tx] = 0x9C if ch == "#" else 0x31

    ncgr[24 + doff : 24 + doff + dlen] = tiles
    (OUT_DIR / "t_name_m.NCGR").write_bytes(ncgr)
    print(f"t_name_m.NCGR FR built: {len(ncgr)}B (exact match to JP)")


if __name__ == "__main__":
    main()
