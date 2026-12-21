"""Inspect exact embedded strings and 32-bit RAM pointers in ARM9, Overlay 1, and Overlay 4."""
from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
A9_JP = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
A9_EN = (ROOT / "work/fs_en/_sys/arm9.bin").read_bytes()
OV1_JP = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0001.bin").read_bytes()
OV1_EN = (ROOT / "work/fs_en/_overlays_arm9/overlay_0001.bin").read_bytes()
OV4_JP = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0004.bin").read_bytes()
OV4_EN = (ROOT / "work/fs_en/_overlays_arm9/overlay_0004.bin").read_bytes()

A9_BASE = 0x02000000
OV_BASE = 0x0213C9C0


def read_cstr(buf: bytes, off: int) -> bytes:
    end = buf.find(b"\x00", off)
    if end == -1:
        end = len(buf)
    return buf[off:end]


def is_readable_sjis(b: bytes) -> bool:
    if not b:
        return False
    try:
        s = b.decode("cp932")
    except UnicodeDecodeError:
        return False
    return all(ord(c) >= 0x20 or c in "\n\r\t" for c in s)


def find_ptr_refs(buf: bytes, ram_addr: int) -> list[int]:
    needle = struct.pack("<I", ram_addr)
    refs = []
    pos = 0
    while (idx := buf.find(needle, pos)) != -1:
        if idx % 4 == 0:
            refs.append(idx)
        pos = idx + 4
    return refs


def dump_arm9_string_refs():
    """Find every 32-bit pointer in ARM9 that changed between JP and EN and targets JP/EN string data."""
    entries = []
    for off in range(0, min(len(A9_JP), len(A9_EN)) - 4, 4):
        if off >= 0x0F5398:
            break
        jp_val = struct.unpack_from("<I", A9_JP, off)[0]
        en_val = struct.unpack_from("<I", A9_EN, off)[0]
        if jp_val == en_val:
            continue
        if not (A9_BASE <= jp_val < A9_BASE + len(A9_JP)):
            continue
        jp_off = jp_val - A9_BASE
        en_off = en_val - A9_BASE if (A9_BASE <= en_val < A9_BASE + len(A9_EN)) else None
        jp_raw = read_cstr(A9_JP, jp_off)
        en_raw = read_cstr(A9_EN, en_off) if en_off is not None else b""
        if is_readable_sjis(jp_raw) and (en_off is None or is_readable_sjis(en_raw)):
            entries.append({
                "ptr_off": f"0x{off:06X}",
                "ptr_ram": f"0x{A9_BASE+off:08X}",
                "jp_str_off": f"0x{jp_off:06X}",
                "ja": jp_raw.decode("cp932", "replace"),
                "en_str_off": f"0x{en_off:06X}" if en_off is not None else None,
                "en": en_raw.decode("cp932", "replace") if en_raw else "",
            })
    print(f"=== ARM9 REPOINTED STRING POINTERS ({len(entries)}) ===")
    for e in entries:
        print(f"  ptr {e['ptr_off']} -> JA@{e['jp_str_off']}={e['ja']!r} | EN@{e['en_str_off']}={e['en']!r}")
    return entries


def dump_ov1_strings():
    """Find strings inside OV1 0x037FE0..0x038108 and their 32-bit RAM pointer references inside OV1."""
    print("\n=== OVERLAY 1 EMBEDDED STRINGS & REFS ===")
    pos = 0x037FE0
    end = 0x038104
    items = []
    while pos < end:
        if OV1_JP[pos] == 0:
            pos += 1
            continue
        raw = read_cstr(OV1_JP, pos)
        ram = OV_BASE + pos
        refs = find_ptr_refs(OV1_JP, ram)
        s = raw.decode("cp932", "replace")
        print(f"  @0x{pos:06X} (RAM 0x{ram:08X}, {len(raw):2d}B) refs={[hex(r) for r in refs]} : {s!r}")
        items.append({
            "offset": f"0x{pos:06X}",
            "ram": f"0x{ram:08X}",
            "len": len(raw),
            "refs": [f"0x{r:06X}" for r in refs],
            "ja": s,
        })
        pos += len(raw) + 1
    return items


def dump_ov4_keyboard_sample():
    print("\n=== OVERLAY 4 KEYBOARD TABLE SAMPLE (JP vs EN) ===")
    jp_chars = []
    en_chars = []
    for off in range(0x0202E0, 0x0206A4, 4):
        jc = OV4_JP[off : off + 4].rstrip(b"\x00")
        ec = OV4_EN[off : off + 4].rstrip(b"\x00")
        if jc:
            jp_chars.append(jc.decode("cp932", "replace"))
        if ec:
            en_chars.append(ec.decode("cp932", "replace"))
    print(f"  JP slots ({len(jp_chars)}): {''.join(jp_chars[:80])}")
    print(f"  EN slots ({len(en_chars)}): {''.join(en_chars[:80])}")


def main():
    a9 = dump_arm9_string_refs()
    ov1 = dump_ov1_strings()
    dump_ov4_keyboard_sample()
    out = {
        "arm9_repointed_strings": a9,
        "overlay1_strings": ov1,
    }
    (ROOT / "reports/exec_strings_map.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\nSaved reports/exec_strings_map.json")


if __name__ == "__main__":
    main()
