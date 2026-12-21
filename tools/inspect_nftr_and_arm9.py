"""Inspect NFTR pixel layout, EN edits, and ARM9 code diffs."""
from __future__ import annotations

import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data/data"
FS_EN = ROOT / "work/fs_en/data/data"


def parse_nftr_blocks(data: bytes):
    magic, bom, ver, fsize, hsize, nblocks = struct.unpack_from("<4sHHIHH", data, 0)
    pos = hsize
    blocks = []
    for _ in range(nblocks):
        bmagic, bsize = struct.unpack_from("<4sI", data, pos)
        blocks.append((bmagic.decode("ascii"), pos, bsize, data[pos + 8 : pos + bsize]))
        pos += bsize
    return (magic, bom, ver, fsize, hsize, nblocks), blocks


def inspect_nftr(name: str):
    jp = (FS_JP / "font" / name).read_bytes()
    en = (FS_EN / "font" / name).read_bytes()
    hdr, blks = parse_nftr_blocks(jp)
    hdr_e, blks_e = parse_nftr_blocks(en)
    print(f"\n=== NFTR: {name} ===")
    print(f"  JP hdr: ver=0x{hdr[2]:04X} fsize={hdr[3]} hsize={hdr[4]} nblocks={hdr[5]}")
    for (bname, bpos, bsize, body), (ebname, _, ebsize, ebody) in zip(blks, blks_e):
        same = body == ebody
        print(f"  {bname} @0x{bpos:05X} size={bsize:6d} (same={same})")
        if bname == "FNIF":
            print(f"    raw={body.hex(' ')}")
        elif bname == "PLGC":
            cw, ch, clen, baseline, maxw, bpp, rot = struct.unpack_from("<BBHHBBB", body, 0)
            # Check actual bits per pixel from clen and cw*ch
            nglyphs = (len(body) - 8) // clen
            print(f"    cw={cw} ch={ch} clen={clen} baseline={baseline} maxw={maxw} bpp_field={bpp} rot={rot} nglyphs={nglyphs} rem={(len(body)-8)%clen}")
            print(f"    raw[0:8]={body[:8].hex(' ')}")
            # Print which byte indices differ inside PLGC
            if not same:
                dg = set()
                for g in range(nglyphs):
                    gs = 8 + g * clen
                    if body[gs : gs + clen] != ebody[gs : gs + clen]:
                        dg.add(g)
                print(f"    EN changed glyphs in PLGC: {len(dg)} -> first 20: {sorted(dg)[:20]}")
        elif bname == "HDWC":
            first, last, unk = struct.unpack_from("<HHI", body, 0)
            print(f"    first={first} last={last} unk=0x{unk:X} entries={last-first+1}")
            if not same:
                dw = []
                for g in range(first, last + 1):
                    o = 8 + (g - first) * 3
                    if body[o : o + 3] != ebody[o : o + 3]:
                        dw.append((g, tuple(struct.unpack_from("<bBB", body, o)), tuple(struct.unpack_from("<bBB", ebody, o))))
                print(f"    EN changed widths in HDWC: {len(dw)} -> first 10: {dw[:10]}")
        elif bname == "PAMC":
            c0, c1, mtype, nxt = struct.unpack_from("<HHII", body, 0)
            print(f"    range=0x{c0:04X}..0x{c1:04X} type={mtype} next=0x{nxt:X} body_len={len(body)}")


def inspect_arm9_code_diffs():
    print("\n=== ARM9 DIFFS < 0x0F5398 (CHECK IF CODE OR DATA) ===")
    a9_jp = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
    a9_en = (ROOT / "work/fs_en/_sys/arm9.bin").read_bytes()
    print(f"  JP len={len(a9_jp)} EN len={len(a9_en)}")
    print(f"  arm9_post JP: {(ROOT / 'work/fs_jp/_sys/arm9_post.bin').read_bytes().hex(' ')}")
    print(f"  arm9_post EN: {(ROOT / 'work/fs_en/_sys/arm9_post.bin').read_bytes().hex(' ')}")
    # Print hex around early diff regions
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
        if s < 0x0F5398:
            st = (s // 4) * 4
            ed = min(len(a9_jp), ((e + 4) // 4) * 4)
            print(f"  0x{s:06X}..0x{e:06X} (RAM ~0x{0x02000000+s:08X}):")
            print(f"    JP: {a9_jp[st:ed].hex(' ')}")
            print(f"    EN: {a9_en[st:ed].hex(' ')}")


def inspect_nftr_unused_sjis_check():
    """Print glyph indices for ASCII 'A' and check all 0x81xx..0x84xx mapped chars in iwa_min and system."""
    for name in ("system.NFTR", "iwa_min.NFTR", "btl88.NFTR"):
        jp = (FS_JP / "font" / name).read_bytes()
        _, blks = parse_nftr_blocks(jp)
        cmap = {}
        for bname, _, _, body in blks:
            if bname == "PAMC":
                c0, c1, mtype, _ = struct.unpack_from("<HHII", body, 0)
                if mtype == 0:
                    g0 = struct.unpack_from("<H", body, 12)[0]
                    for c in range(c0, c1 + 1):
                        cmap[c] = g0 + (c - c0)
                elif mtype == 1:
                    for i, c in enumerate(range(c0, c1 + 1)):
                        gid = struct.unpack_from("<H", body, 12 + i * 2)[0]
                        if gid != 0xFFFF:
                            cmap[c] = gid
                elif mtype == 2:
                    cnt = struct.unpack_from("<H", body, 12)[0]
                    for i in range(cnt):
                        cc, gid = struct.unpack_from("<HH", body, 14 + i * 4)
                        cmap[cc] = gid
        # Check free space in SJIS range 0x8540..0x85FC or 0x84A0..0x84FC or 0x8040..0x80FC
        used_85 = [c for c in cmap if 0x8540 <= c <= 0x85FC]
        used_86 = [c for c in cmap if 0x8640 <= c <= 0x86FC]
        used_87 = [c for c in cmap if 0x8740 <= c <= 0x87FC]
        used_f0 = [c for c in cmap if 0xF040 <= c <= 0xF0FC]
        print(f"\n  {name}: mapped={len(cmap)} | used 0x85xx={len(used_85)}, 0x86xx={len(used_86)}, 0x87xx={len(used_87)}, 0xF0xx={len(used_f0)}")
        # Check ASCII 'A' (0x41) and fullwidth 'Ａ' (0x8260) and 'é' if any
        for code, lbl in ((0x41, "'A'"), (0x61, "'a'"), (0x8260, "'Ａ'"), (0x8281, "'ａ'"), (0x8140, "FW space"), (0x8168, "”"), (0x8163, "…")):
            print(f"    {lbl} (0x{code:X}) -> glyph {cmap.get(code)}")


if __name__ == "__main__":
    inspect_nftr("iwa_min.NFTR")
    inspect_nftr("system.NFTR")
    inspect_nftr("btl88.NFTR")
    inspect_nftr_unused_sjis_check()
    inspect_arm9_code_diffs()
