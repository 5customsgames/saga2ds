"""Inspect binary formats of SaGa 2 DS text, script, font, and executable files."""
from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")


def hexdump(data: bytes, offset: int = 0, length: int = 128, base: int = 0) -> str:
    lines = []
    chunk = data[offset : offset + length]
    for i in range(0, len(chunk), 16):
        row = chunk[i : i + 16]
        hexpart = " ".join(f"{b:02X}" for b in row)
        ascpart = "".join(chr(b) if 32 <= b < 127 else "." for b in row)
        lines.append(f"  {base + offset + i:06X}: {hexpart:<47s}  {ascpart}")
    return "\n".join(lines)


def list_folder_files(jp_meta: dict, diff_set: set[str], prefixes: tuple[str, ...]):
    print("\n=== TEXT/DATA/FONT FOLDERS INVENTORY ===")
    for f in jp_meta["files"]:
        if any(f["path"].startswith(p) for p in prefixes):
            # skip deep subdirs of field except .bin
            if f["path"].startswith("data/field/") and not f["path"].endswith(".bin"):
                continue
            if f["path"].startswith("data/script/") and "/" in f["path"][len("data/script/"):]:
                continue
            chg = "CHG" if f["path"] in diff_set else "   "
            print(f"  [{chg}] {f['size']:8d}  {f['magic_ascii']!r:10s}  {f['path']}")


def main():
    jp_meta = json.loads((ROOT / "reports/nitrofs_jp.json").read_text(encoding="utf-8"))
    diff = json.loads((ROOT / "reports/jp_en_diff.json").read_text(encoding="utf-8"))
    diff_set = {c["path"] for c in diff["changed_files"]}

    list_folder_files(
        jp_meta,
        diff_set,
        (
            "data/font/",
            "data/msg/",
            "data/event/",
            "data/chara/",
            "data/field/",
            "data/item/",
            "data/party/",
            "data/script/",
            "data/sound/",
            "test/script/",
        ),
    )

    samples = [
        ("DNGC", "data/chara/chara_help.bin"),
        ("DMST", "data/msg/Apollon.mst"),
        ("MSB", None),
        ("DCPB", "data/script/treasure/appear.scripb"),
        ("MUSICBOX", "data/sound/sound_musicbox.bin"),
    ]
    # Find first changed .msb
    for c in diff["changed_files"]:
        if c["path"].endswith(".msb"):
            samples[2] = ("MSB", c["path"])
            break

    for label, rel in samples:
        if not rel:
            continue
        b_jp = (ROOT / "work/fs_jp/data" / rel).read_bytes()
        b_en = (ROOT / "work/fs_en/data" / rel).read_bytes()
        print(f"\n=== SAMPLE {label}: {rel} (JP={len(b_jp)}, EN={len(b_en)}) ===")
        print("-- JP --")
        print(hexdump(b_jp, 0, 160))
        print("-- EN --")
        print(hexdump(b_en, 0, 160))

    # Inspect ARM9 differing regions (printable/SJIS/UTF16 preview)
    print("\n=== ARM9 DIFF REGIONS PREVIEW ===")
    a9_jp = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
    a9_en = (ROOT / "work/fs_en/_sys/arm9.bin").read_bytes()
    min_len = min(len(a9_jp), len(a9_en))
    diffs = [i for i in range(min_len) if a9_jp[i] != a9_en[i]]
    regions = []
    s = e = diffs[0]
    for idx in diffs[1:]:
        if idx <= e + 16:
            e = idx
        else:
            regions.append((s, e))
            s = e = idx
    regions.append((s, e))
    for s, e in regions:
        chunk_jp = a9_jp[s : min(e + 1, s + 64)]
        chunk_en = a9_en[s : min(e + 1, s + 64)]
        asc_jp = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk_jp)
        asc_en = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk_en)
        print(f"  0x{s:06X}..0x{e:06X} ({e-s+1:3d}B) | JP={asc_jp!r} | EN={asc_en!r}")

    # Inspect overlay 4 diff regions
    print("\n=== OVERLAY 4 DIFF SAMPLE ===")
    ov4_jp = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0004.bin").read_bytes()
    ov4_en = (ROOT / "work/fs_en/_overlays_arm9/overlay_0004.bin").read_bytes()
    print("-- JP 0x0202E0 --")
    print(hexdump(ov4_jp, 0x0202E0, 128))
    print("-- EN 0x0202E0 --")
    print(hexdump(ov4_en, 0x0202E0, 128))
    print("-- JP 0x021750 --")
    print(hexdump(ov4_jp, 0x021750, 128))
    print("-- EN 0x021750 --")
    print(hexdump(ov4_en, 0x021750, 128))

    # Inspect overlay 1 diff sample
    print("\n=== OVERLAY 1 DIFF 0x038030 ===")
    ov1_jp = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0001.bin").read_bytes()
    ov1_en = (ROOT / "work/fs_en/_overlays_arm9/overlay_0001.bin").read_bytes()
    print("-- JP --")
    print(hexdump(ov1_jp, 0x038030, 128))
    print("-- EN --")
    print(hexdump(ov1_en, 0x038030, 128))


if __name__ == "__main__":
    main()
