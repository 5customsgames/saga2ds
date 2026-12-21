"""Scan all NitroFS files, ARM9, and overlays for text formats and verify parsers."""
from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data"
FS_EN = ROOT / "work/fs_en/data"


def verify_all_dngc():
    dngc_files = []
    for p in sorted(FS_JP.rglob("*")):
        if not p.is_file():
            continue
        with p.open("rb") as f:
            head = f.read(4)
        if head == b"DNGC":
            rel = p.relative_to(FS_JP).as_posix()
            data = p.read_bytes()
            count = struct.unpack_from("<I", data, 4)[0]
            offs = list(struct.unpack_from(f"<{count}I", data, 8))
            en_exists = (FS_EN / rel).exists()
            same = en_exists and (FS_EN / rel).read_bytes() == data
            # Analyze entry layout of first 2 entries
            sample = data[offs[0] : (offs[1] if count > 1 else len(data))] if count else b""
            dngc_files.append((rel, count, len(data), same, sample.hex(" ")))
    print(f"=== ALL DNGC FILES ({len(dngc_files)}) ===")
    for rel, cnt, sz, same, smp in dngc_files:
        tag = "SAME" if same else "CHG "
        print(f"  [{tag}] {cnt:4d} entries  {sz:6d}B  {rel}")


def verify_all_dmst():
    mst_files = sorted((FS_JP / "msg").glob("*.mst"))
    bad = 0
    total_blocks = 0
    total_strings = 0
    for p in mst_files:
        data = p.read_bytes()
        magic, count = struct.unpack_from("<4sI", data, 0)
        assert magic == b"DMST", p
        offs = list(struct.unpack_from(f"<{count}I", data, 8))
        total_blocks += count
        for i in range(count):
            s = offs[i]
            e = offs[i + 1] if i + 1 < count else len(data)
            blk = data[s:e]
            sub_cnt = struct.unpack_from("<I", blk, 0)[0]
            if 4 + sub_cnt * 8 > len(blk):
                bad += 1
                print(f"  DMST WARN {p.name} block {i}: sub_cnt={sub_cnt} len={len(blk)}")
                continue
            for j in range(sub_cnt):
                rel_off, ln = struct.unpack_from("<II", blk, 4 + j * 8)
                if 4 + rel_off + ln > len(blk):
                    bad += 1
                    print(f"  DMST WARN {p.name} block {i} sub {j}: off={rel_off} len={ln} blk={len(blk)}")
                else:
                    total_strings += 1
    print(f"\n=== DMST VERIFICATION: {len(mst_files)} files, {total_blocks} blocks, {total_strings} strings, {bad} errors ===")


def verify_all_msb():
    msb_files = sorted((FS_JP / "msg").glob("*.msb"))
    bad = 0
    total_strings = 0
    for p in msb_files:
        data = p.read_bytes()
        count = struct.unpack_from("<I", data, 0)[0]
        if 4 + count * 8 > len(data):
            bad += 1
            print(f"  MSB WARN {p.name}: count={count} len={len(data)}")
            continue
        for i in range(count):
            rel_off, ln = struct.unpack_from("<II", data, 4 + i * 8)
            if 4 + rel_off + ln > len(data):
                bad += 1
                print(f"  MSB WARN {p.name} [{i}]: off={rel_off} len={ln} size={len(data)}")
            else:
                total_strings += 1
    print(f"=== MSB VERIFICATION: {len(msb_files)} files, {total_strings} strings, {bad} errors ===")


def verify_all_dcpb():
    scripb_files = sorted(FS_JP.rglob("*.scripb"))
    bad = 0
    with_strings = 0
    total_strings = 0
    changed_bytecode = 0
    for p in scripb_files:
        rel = p.relative_to(FS_JP).as_posix()
        jp = p.read_bytes()
        if len(jp) < 8 or jp[:4] != b"DCPB":
            bad += 1
            print(f"  DCPB BAD MAGIC: {rel}")
            continue
        bc_sz = struct.unpack_from("<I", jp, 4)[0]
        pool = jp[8 + bc_sz :]
        if len(pool) >= 4:
            str_cnt = struct.unpack_from("<I", pool, 0)[0]
            if 4 + str_cnt * 8 <= len(pool):
                valid = True
                for i in range(str_cnt):
                    rel_off, ln = struct.unpack_from("<II", pool, 4 + i * 8)
                    if 4 + rel_off + ln > len(pool):
                        valid = False
                        bad += 1
                        print(f"  DCPB POOL OOB {rel} [{i}]: off={rel_off} len={ln} pool={len(pool)}")
                        break
                if valid and str_cnt > 0:
                    with_strings += 1
                    total_strings += str_cnt
            else:
                bad += 1
                print(f"  DCPB BAD COUNT {rel}: str_cnt={str_cnt} pool={len(pool)}")
        elif len(pool) > 0:
            bad += 1
            print(f"  DCPB SHORT POOL {rel}: {len(pool)}B")

        en_p = FS_EN / rel
        if en_p.exists():
            en = en_p.read_bytes()
            en_bc_sz = struct.unpack_from("<I", en, 4)[0]
            if jp[: 8 + bc_sz] != en[: 8 + en_bc_sz]:
                changed_bytecode += 1
                if changed_bytecode <= 5:
                    print(f"  DCPB BYTECODE DIFF: {rel} (JP bc={bc_sz} EN bc={en_bc_sz})")
    print(
        f"=== DCPB VERIFICATION: {len(scripb_files)} files, {with_strings} with strings, "
        f"{total_strings} strings, {changed_bytecode} with changed bytecode, {bad} errors ==="
    )


def scan_other_bin_for_sjis():
    # Check BIN\x00 files for potential JP strings (sequences of valid SJIS kana/kanji)
    def sjis_jp_chars(b: bytes) -> int:
        cnt = 0
        i = 0
        while i + 1 < len(b):
            c1, c2 = b[i], b[i + 1]
            # hiragana/katakana/common kanji
            if (0x82 <= c1 <= 0x83 and 0x40 <= c2 <= 0xFC) or (0x88 <= c1 <= 0x9F and 0x40 <= c2 <= 0xFC):
                cnt += 1
                i += 2
            else:
                i += 1
        return cnt

    print("\n=== OTHER BIN\\x00 / UNRECOGNIZED FILES WITH POTENTIAL SJIS TEXT ===")
    for p in sorted(FS_JP.rglob("*.bin")):
        rel = p.relative_to(FS_JP).as_posix()
        data = p.read_bytes()
        if data[:4] == b"DNGC":
            continue
        if data[:4] != b"BIN\x00":
            # check magic
            if any(rel.startswith(x) for x in ("data/Arc", "data/Chr", "data/btb")):
                continue
            print(f"  NON-BIN {len(data):7d}B magic={data[:4]!r} {rel}")
            continue
        # Only inspect files with reasonable density of printable/SJIS runs
        # Look for NUL-terminated strings decoding cleanly to CP932 with >=2 JP chars
        hits = []
        i = 0
        while i < len(data):
            if data[i] == 0:
                i += 1
                continue
            j = i
            while j < len(data) and data[j] != 0:
                j += 1
            if 4 <= j - i <= 200:
                chunk = data[i:j]
                if sjis_jp_chars(chunk) >= 3:
                    try:
                        s = chunk.decode("cp932")
                        # filter noise: mostly Japanese or ASCII printable
                        good = sum(1 for ch in s if ("\u3040" <= ch <= "\u30ff") or ("\u4e00" <= ch <= "\u9fff") or (0x20 <= ord(ch) <= 0x7e))
                        if good == len(s) and any(("\u3040" <= ch <= "\u30ff") or ("\u4e00" <= ch <= "\u9fff") for ch in s):
                            hits.append(s)
                    except UnicodeDecodeError:
                        pass
            i = j + 1
        if hits:
            en_same = (FS_EN / rel).exists() and (FS_EN / rel).read_bytes() == data
            print(f"  [{'SAME' if en_same else 'CHG '}] {len(hits):4d} hits  {rel}  sample={hits[:3]}")


def inspect_system_nftr_custom():
    p_jp = FS_JP / "data/font/system.NFTR"
    p_en = FS_EN / "data/font/system.NFTR"
    print(f"\n=== SYSTEM.NFTR JP vs EN BYTE DIFF ===")
    dj, de = p_jp.read_bytes(), p_en.read_bytes()
    diffs = [i for i in range(min(len(dj), len(de))) if dj[i] != de[i]]
    print(f"  diff bytes: {len(diffs)} / {len(dj)}")
    # Check 0x8E58..0x8EC0 in EN system.NFTR PAMC
    print(f"  diff range: 0x{diffs[0]:X}..0x{diffs[-1]:X}" if diffs else "  identical")


def main():
    verify_all_dngc()
    verify_all_dmst()
    verify_all_msb()
    verify_all_dcpb()
    scan_other_bin_for_sjis()
    inspect_system_nftr_custom()


if __name__ == "__main__":
    main()
