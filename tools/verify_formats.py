"""Verify DMST, MSB, all 26 DNGC internal schemas, and inspect ARM9/OV1/OV4 strings."""
from __future__ import annotations

import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data/data"
FS_EN = ROOT / "work/fs_en/data/data"


def verify_dmst_and_msb():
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
    print(f"DMST: {len(mst_files)} files, {total_blocks} blocks, {total_strings} strings, {bad} errors")

    msb_files = sorted((FS_JP / "msg").glob("*.msb"))
    bad = 0
    total_strings = 0
    for p in msb_files:
        data = p.read_bytes()
        count = struct.unpack_from("<I", data, 0)[0]
        if 4 + count * 8 > len(data):
            bad += 1
            continue
        for i in range(count):
            rel_off, ln = struct.unpack_from("<II", data, 4 + i * 8)
            if 4 + rel_off + ln > len(data):
                bad += 1
            else:
                total_strings += 1
    print(f"MSB : {len(msb_files)} files, {total_strings} strings, {bad} errors")


def parse_dngc_entry_strings(raw: bytes) -> tuple[list[bytes], bytes]:
    """Try parsing consecutive (uint16 len, bytes[len], pad_to_even_with_nul) strings."""
    pos = 0
    strs = []
    while pos + 2 <= len(raw):
        ln = struct.unpack_from("<H", raw, pos)[0]
        if ln == 0 or pos + 2 + ln > len(raw):
            break
        s = raw[pos + 2 : pos + 2 + ln]
        # Must end in NUL or be valid SJIS/ASCII? Check trailing NUL(s)
        # Look at earlier sample: 05 00 96 b3 82 b5 00 00 (ln=5 includes 1 NUL, padded to even -> +1 NUL!)
        # 09 00 90 6c 8a d4 81 40 92 6a 00 00 (ln=9 includes 1 NUL, +1 pad NUL)
        # 08 00 4e 6f 74 68 69 6e 67 00 (ln=8 includes 1 NUL, already even!)
        if s[-1:] != b"\x00":
            break
        step = 2 + ln + (ln % 2)
        if pos + step > len(raw):
            break
        if (ln % 2) == 1 and raw[pos + 2 + ln] != 0:
            break
        strs.append(s[:-1])
        pos += step
    return strs, raw[pos:]


def inspect_all_dngc_schemas():
    print("\n=== DNGC ENTRY SCHEMAS ===")
    for p in sorted(FS_JP.rglob("*.bin")):
        data = p.read_bytes()
        if data[:4] != b"DNGC":
            continue
        rel = p.relative_to(FS_JP).as_posix()
        count = struct.unpack_from("<I", data, 4)[0]
        offs = list(struct.unpack_from(f"<{count}I", data, 8))
        nstr_set = set()
        tail_lens = set()
        tail_sample = b""
        str_sample = ""
        for i in range(count):
            s = offs[i]
            e = offs[i + 1] if i + 1 < count else len(data)
            raw = data[s:e]
            strs, tail = parse_dngc_entry_strings(raw)
            nstr_set.add(len(strs))
            tail_lens.add(len(tail))
            if i == 1:
                str_sample = " | ".join(x.decode("cp932", "replace") for x in strs)[:60]
                tail_sample = tail.hex(" ")
        print(f"  {rel:42s} cnt={count:3d} nstrs={sorted(nstr_set)} tail_lens={sorted(tail_lens)} tail={tail_sample[:24]!r} smp={str_sample!r}")


def inspect_arm9_full_diff_strings():
    print("\n=== ARM9 DIFF REGIONS (FULL TEXT CHECK) ===")
    a9_jp = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
    a9_en = (ROOT / "work/fs_en/_sys/arm9.bin").read_bytes()
    m = min(len(a9_jp), len(a9_en))
    diffs = [i for i in range(m) if a9_jp[i] != a9_en[i]]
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
        if s >= 0x0F0000:
            cj = a9_jp[s : e + 1]
            ce = a9_en[s : e + 1]
            print(f"  0x{s:06X}..0x{e:06X} ({e-s+1:3d}B)")
            print(f"    JP: {cj[:120]!r}")
            print(f"    EN: {ce[:120]!r}")


def inspect_ov1_strings():
    print("\n=== OVERLAY 1 DIFF REGION 0x037FE0..0x038110 ===")
    ov1_jp = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0001.bin").read_bytes()
    ov1_en = (ROOT / "work/fs_en/_overlays_arm9/overlay_0001.bin").read_bytes()
    for name, buf in (("JP", ov1_jp), ("EN", ov1_en)):
        print(f"  -- {name} --")
        parts = buf[0x037FE4:0x038108].split(b"\x00")
        for p in parts:
            if p:
                print(f"    {p.decode('cp932', 'replace')!r}")


if __name__ == "__main__":
    verify_dmst_and_msb()
    inspect_all_dngc_schemas()
    inspect_arm9_full_diff_strings()
    inspect_ov1_strings()
