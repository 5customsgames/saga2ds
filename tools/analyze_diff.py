"""Analyze NitroFS file categories and JP/EN differences."""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")


def main():
    jp = json.loads((ROOT / "reports/nitrofs_jp.json").read_text(encoding="utf-8"))
    en = json.loads((ROOT / "reports/nitrofs_en.json").read_text(encoding="utf-8"))
    diff = json.loads((ROOT / "reports/jp_en_diff.json").read_text(encoding="utf-8"))

    print("=== HEADER DIFF ===")
    for k, v in diff["header_diff"].items():
        print(f"  {k}: JP={v['jp']} | EN={v['en']}")

    print("\n=== ALL OVERLAYS (JP) ===")
    for o in jp["overlays_arm9"]:
        print(" ", o)

    print("\n=== ALL FILES BY DIRECTORY (JP) ===")
    dir_counts = Counter()
    dir_ext = defaultdict(Counter)
    for f in jp["files"]:
        parts = f["path"].split("/")
        d = "/".join(parts[:2]) if len(parts) > 2 else parts[0]
        ext = Path(f["path"]).suffix.lower() or "<noext>"
        dir_counts[d] += 1
        dir_ext[d][ext] += 1
    for d, c in sorted(dir_counts.items()):
        print(f"  {d:30s} : {c:5d} files  {dict(dir_ext[d])}")

    print("\n=== CHANGED FILES BY DIRECTORY ===")
    chg_by_dir = defaultdict(list)
    for c in diff["changed_files"]:
        parts = c["path"].split("/")
        d = "/".join(parts[:3]) if len(parts) > 3 else "/".join(parts[:-1])
        chg_by_dir[d].append(c)
    for d, items in sorted(chg_by_dir.items()):
        exts = Counter(Path(x["path"]).suffix.lower() or "<noext>" for x in items)
        sample = items[0]
        print(
            f"  {d:42s} : {len(items):4d}  exts={dict(exts)}  "
            f"sample={Path(sample['path']).name} (JP={sample['jp_size']} EN={sample['en_size']} magic={sample['jp_magic']!r})"
        )

    # Check ARM9 & overlay binary diffs
    print("\n=== ARM9 DIFF SUMMARY ===")
    a9_jp = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
    a9_en = (ROOT / "work/fs_en/_sys/arm9.bin").read_bytes()
    print(f"  arm9 JP={len(a9_jp)} EN={len(a9_en)} delta={len(a9_en) - len(a9_jp)}")
    min_len = min(len(a9_jp), len(a9_en))
    diffs = [i for i in range(min_len) if a9_jp[i] != a9_en[i]]
    print(f"  differing bytes in overlapping range: {len(diffs)}")
    if diffs:
        # group contiguous diff regions (gap <= 16)
        regions = []
        s = e = diffs[0]
        for idx in diffs[1:]:
            if idx <= e + 16:
                e = idx
            else:
                regions.append((s, e, e - s + 1))
                s = e = idx
        regions.append((s, e, e - s + 1))
        print(f"  contiguous regions (gap<=16): {len(regions)}")
        for s, e, ln in regions[:40]:
            print(f"    0x{s:06X}..0x{e:06X} ({ln} bytes)")
        if len(regions) > 40:
            print(f"    ... ({len(regions) - 40} more)")

    for oid in (1, 4):
        p_jp = ROOT / f"work/fs_jp/_overlays_arm9/overlay_{oid:04d}.bin"
        p_en = ROOT / f"work/fs_en/_overlays_arm9/overlay_{oid:04d}.bin"
        b_jp, b_en = p_jp.read_bytes(), p_en.read_bytes()
        d = [i for i in range(min(len(b_jp), len(b_en))) if b_jp[i] != b_en[i]]
        regions = []
        if d:
            s = e = d[0]
            for idx in d[1:]:
                if idx <= e + 16:
                    e = idx
                else:
                    regions.append((s, e, e - s + 1))
                    s = e = idx
            regions.append((s, e, e - s + 1))
        print(f"\n=== OVERLAY {oid} DIFF: {len(d)} bytes in {len(regions)} regions ===")
        for s, e, ln in regions[:30]:
            print(f"    0x{s:06X}..0x{e:06X} ({ln} bytes)")


if __name__ == "__main__":
    main()
