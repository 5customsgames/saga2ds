"""Deep inspection of SaGa 2 DS formats: NFTR fonts, DNGC, DMST, MSB, DCPB, BIN, and ARM9."""
from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data"
FS_EN = ROOT / "work/fs_en/data"


def parse_nftr_summary(path: Path) -> dict:
    data = path.read_bytes()
    magic, bom, ver, fsize, hsize, nblocks = struct.unpack_from("<4sHHIHH", data, 0)
    info = {
        "file": path.name,
        "size": len(data),
        "magic": magic.decode("ascii", "replace"),
        "version": f"0x{ver:04X}",
        "nblocks": nblocks,
        "blocks": [],
        "cmap_ranges": [],
        "glyph_count": 0,
        "glyph_w": 0,
        "glyph_h": 0,
        "bpp": 0,
        "encoding": None,
        "all_chars": [],
    }
    pos = hsize
    chars = {}
    for _ in range(nblocks):
        if pos + 8 > len(data):
            break
        bmagic, bsize = struct.unpack_from("<4sI", data, pos)
        bname = bmagic.decode("ascii", "replace")
        info["blocks"].append((bname, pos, bsize))
        body = data[pos + 8 : pos + bsize]
        if bname == "FNIF":
            ftype, height, null_char, def_l, def_s, def_r, enc = struct.unpack_from("<BBHBBBB", body, 0)
            info["encoding"] = enc  # 0=UTF8, 1=UTF16, 2=SJIS, 3=CP1252
            info["height"] = height
            info["default_widths"] = (def_l, def_s, def_r)
        elif bname == "PLGC":
            cw, ch, clen, baseline, maxw, bpp, rot = struct.unpack_from("<BBHHBBB", body, 0)
            info["glyph_w"] = cw
            info["glyph_h"] = ch
            info["cell_len"] = clen
            info["bpp"] = bpp
            info["glyph_count"] = (len(body) - 8) // clen if clen else 0
        elif bname == "PAMC":
            c_first, c_last, mtype, next_off = struct.unpack_from("<HHII", body, 0)
            info["cmap_ranges"].append((f"0x{c_first:04X}", f"0x{c_last:04X}", mtype))
            if mtype == 0:  # direct
                g0 = struct.unpack_from("<H", body, 12)[0]
                for c in range(c_first, c_last + 1):
                    chars[c] = g0 + (c - c_first)
            elif mtype == 1:  # table
                for i, c in enumerate(range(c_first, c_last + 1)):
                    off = 12 + i * 2
                    if off + 2 <= len(body):
                        gid = struct.unpack_from("<H", body, off)[0]
                        if gid != 0xFFFF:
                            chars[c] = gid
            elif mtype == 2:  # scan
                cnt = struct.unpack_from("<H", body, 12)[0]
                for i in range(cnt):
                    off = 14 + i * 4
                    if off + 4 <= len(body):
                        cc, gid = struct.unpack_from("<HH", body, off)
                        chars[cc] = gid
        pos += bsize
    info["mapped_char_count"] = len(chars)
    info["mapped_chars_map"] = chars
    return info


def check_fr_chars_in_nftr(info: dict) -> dict:
    fr = "àâäæçéèêëîïôöœùûüÿÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸ«»’…–—"
    enc = info["encoding"]
    cmap = info["mapped_chars_map"]
    present = []
    missing = []
    for ch in fr:
        found = False
        code = None
        if enc == 3:  # CP1252
            try:
                b = ch.encode("cp1252")
                if len(b) == 1 and b[0] in cmap:
                    found = True
                    code = f"0x{b[0]:02X}"
            except UnicodeEncodeError:
                pass
        elif enc == 2:  # Shift-JIS
            try:
                b = ch.encode("cp932")
                val = int.from_bytes(b, "big")
                if val in cmap:
                    found = True
                    code = f"0x{val:X}"
            except UnicodeEncodeError:
                pass
        else:
            if ord(ch) in cmap:
                found = True
                code = f"0x{ord(ch):04X}"
        if found:
            present.append((ch, code, cmap.get(int(code, 16))))
        else:
            missing.append(ch)
    # Also check high byte / Latin-1 codes 0x80..0xFF
    high_codes = sorted(c for c in cmap if 0x80 <= c <= 0xFF)
    return {
        "present_count": len(present),
        "missing": "".join(missing),
        "present": present,
        "high_byte_0x80_0xFF_count": len(high_codes),
    }


def inspect_dngc(path: Path):
    data = path.read_bytes()
    magic, count = struct.unpack_from("<4sI", data, 0)
    offsets = list(struct.unpack_from(f"<{count}I", data, 8))
    end_ok = (offsets[-1] <= len(data))
    print(f"  {path.name}: count={count}, first_off=0x{offsets[0]:X} (expected 0x{8+4*count:X}), last_off=0x{offsets[-1]:X}, file_size=0x{len(data):X}, end_ok={end_ok}")
    # Check diffs between consecutive offsets
    for i in range(min(5, count)):
        s = offsets[i]
        e = offsets[i + 1] if i + 1 < count else len(data)
        raw = data[s:e]
        print(f"    [{i}] @0x{s:X} ({len(raw)}B): {raw.hex(' ')} | sjis={raw.rstrip(b'\\x00').decode('cp932', 'replace')!r}")


def inspect_dmst(path: Path):
    data = path.read_bytes()
    magic, count = struct.unpack_from("<4sI", data, 0)
    offsets = list(struct.unpack_from(f"<{count}I", data, 8))
    # check if header ends right at offsets[0]
    print(f"  {path.name}: count={count}, table_end=0x{8+4*count:X}, first_off=0x{offsets[0]:X}, last_off=0x{offsets[-1]:X}, file_size=0x{len(data):X}")
    for i in range(min(2, count)):
        s = offsets[i]
        e = offsets[i + 1] if i + 1 < count else len(data)
        blk = data[s:e]
        sub_cnt = struct.unpack_from("<I", blk, 0)[0]
        print(f"    Block {i} @0x{s:X} len={len(blk)} sub_cnt={sub_cnt}: head={blk[:min(48,len(blk))].hex(' ')}")
        # Try parsing (offset, len) pairs at blk[4:]
        pairs = []
        for j in range(min(sub_cnt, 10)):
            if 4 + j * 8 + 8 <= len(blk):
                o, l = struct.unpack_from("<II", blk, 4 + j * 8)
                pairs.append((o, l))
        print(f"      pairs: {pairs}")
        for j, (o, l) in enumerate(pairs):
            if o + l <= len(blk):
                chunk = blk[o : o + l]
                print(f"        sub[{j}] @{o}+{l}: {chunk.decode('cp932', 'replace')!r}")
            else:
                print(f"        sub[{j}] @{o}+{l}: OUT OF BOUNDS (blk={len(blk)})")


def inspect_msb(path: Path):
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 0)[0]
    # Header is count + (count pairs of offset,len)? Check first uint32 at offset 4
    first_off, first_len = struct.unpack_from("<II", data, 4)
    print(f"  {path.name}: count={count}, 4+8*count=0x{4+8*count:X}, first_off=0x{first_off:X}, size=0x{len(data):X}")
    for i in range(min(5, count)):
        off, ln = struct.unpack_from("<II", data, 4 + i * 8)
        raw = data[off : off + ln]
        print(f"    [{i}] @0x{off:X} len={ln}: {raw.decode('cp932', 'replace')!r} ({raw.hex(' ')})")


def inspect_dcpb_diff(rel: str):
    jp = (FS_JP / rel).read_bytes()
    en = (FS_EN / rel).read_bytes()
    print(f"\n=== DCPB DIFF: {rel} (JP={len(jp)} EN={len(en)}) ===")
    j_magic, j_sz = struct.unpack_from("<4sI", jp, 0)
    e_magic, e_sz = struct.unpack_from("<4sI", en, 0)
    print(f"  JP magic={j_magic} header_size_field=0x{j_sz:X} actual=0x{len(jp):X}")
    print(f"  EN magic={e_magic} header_size_field=0x{e_sz:X} actual=0x{len(en):X}")
    # find first diff byte
    m = min(len(jp), len(en))
    first_diff = next((i for i in range(m) if jp[i] != en[i]), None)
    if first_diff is not None:
        s = max(0, first_diff - 32)
        print(f"  First diff at 0x{first_diff:X}")
        print(f"    JP[{s:X}:{s+128:X}]: {jp[s:s+128].hex(' ')}")
        print(f"    JP ascii: {jp[s:s+128]!r}")
        print(f"    EN[{s:X}:{s+128:X}]: {en[s:s+128].hex(' ')}")
        print(f"    EN ascii: {en[s:s+128]!r}")


def inspect_musicbox_and_meatdic():
    for rel in ("data/sound/sound_musicbox.bin", "data/chara/meatdic_race.bin"):
        jp = (FS_JP / rel).read_bytes()
        en = (FS_EN / rel).read_bytes()
        print(f"\n=== BIN DIFF: {rel} (JP={len(jp)} EN={len(en)}) ===")
        print(f"  JP head: {jp[:32].hex(' ')}")
        magic, fsz, cnt, rec_sz, hdr_off = struct.unpack_from("<4sIIII", jp, 0)
        print(f"  magic={magic} fsz={fsz} cnt={cnt} rec_sz={rec_sz} hdr_off={hdr_off}")
        offs = list(struct.unpack_from(f"<{cnt}I", jp, 20))
        print(f"  first 4 offsets: {[hex(o) for o in offs[:4]]}")
        for i in range(min(4, cnt)):
            o = offs[i]
            j_rec = jp[o : o + rec_sz]
            e_rec = en[o : o + rec_sz]
            print(f"    [{i}] JP={j_rec.hex(' ')} | EN={e_rec.hex(' ')}")


def main():
    print("=== FONT.FTBL ===")
    print((FS_JP / "data/font/font.ftbl").read_text(encoding="cp932", errors="replace"))

    print("=== NFTR FONTS (JP vs EN) ===")
    for p_jp in sorted((FS_JP / "data/font").glob("*.NFTR")):
        p_en = FS_EN / "data/font" / p_jp.name
        info_jp = parse_nftr_summary(p_jp)
        info_en = parse_nftr_summary(p_en)
        same = p_jp.read_bytes() == p_en.read_bytes()
        fr_jp = check_fr_chars_in_nftr(info_jp)
        fr_en = check_fr_chars_in_nftr(info_en)
        enc_map = {0: "UTF-8", 1: "UTF-16", 2: "Shift-JIS", 3: "CP1252"}
        print(f"\n  {p_jp.name} (same={same}, JP={info_jp['size']}B, EN={info_en['size']}B)")
        print(f"    JP: enc={enc_map.get(info_jp['encoding'], info_jp['encoding'])}, h={info_jp.get('height')}, cell={info_jp['glyph_w']}x{info_jp['glyph_h']}@{info_jp['bpp']}bpp, glyphs={info_jp['glyph_count']}, mapped={info_jp['mapped_char_count']}, blocks={info_jp['blocks']}")
        print(f"    JP FR present={fr_jp['present_count']}, high_0x80_FF={fr_jp['high_byte_0x80_0xFF_count']}, missing={fr_jp['missing']}")
        if not same:
            print(f"    EN: enc={enc_map.get(info_en['encoding'], info_en['encoding'])}, h={info_en.get('height')}, cell={info_en['glyph_w']}x{info_en['glyph_h']}@{info_en['bpp']}bpp, glyphs={info_en['glyph_count']}, mapped={info_en['mapped_char_count']}, cmaps={info_en['cmap_ranges'][:10]} (total {len(info_en['cmap_ranges'])})")
            print(f"    EN FR present={fr_en['present_count']}, high_0x80_FF={fr_en['high_byte_0x80_0xFF_count']}, missing={fr_en['missing']}")

    print("\n=== DNGC INSPECTION ===")
    inspect_dngc(FS_JP / "data/chara/chara_help.bin")
    inspect_dngc(FS_EN / "data/chara/chara_help.bin")
    inspect_dngc(FS_JP / "data/item/legend_name.bin")
    inspect_dngc(FS_EN / "data/item/legend_name.bin")

    print("\n=== DMST INSPECTION ===")
    inspect_dmst(FS_JP / "data/msg/Apollon.mst")
    inspect_dmst(FS_EN / "data/msg/Apollon.mst")

    print("\n=== MSB INSPECTION ===")
    inspect_msb(FS_JP / "data/msg/btl_static_msg.msb")
    inspect_msb(FS_EN / "data/msg/btl_static_msg.msb")
    inspect_msb(FS_JP / "data/msg/chara_race_name.msb")
    inspect_msb(FS_EN / "data/msg/chara_race_name.msb")

    inspect_dcpb_diff("data/script/treasure/appear.scripb")
    inspect_dcpb_diff("data/script/scene/chain_free.scripb")
    inspect_musicbox_and_meatdic()


if __name__ == "__main__":
    main()
