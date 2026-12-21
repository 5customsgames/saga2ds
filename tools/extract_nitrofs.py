"""Extract NitroFS, executables, overlays, and metadata from JP and EN NDS ROMs."""
from __future__ import annotations

import hashlib
import json
import os
import struct
import sys
from pathlib import Path

import ndspy.rom


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def parse_header_info(rom_path: Path, rom: ndspy.rom.NintendoDSRom) -> dict:
    raw = rom_path.read_bytes()
    header = raw[:0x200]
    unit_code = header[0x12]
    device_cap = header[0x14]
    rom_ver = header[0x1E]
    secure_crc = struct.unpack_from("<H", header, 0x6C)[0]
    header_crc = struct.unpack_from("<H", header, 0x15E)[0]
    used_size = struct.unpack_from("<I", header, 0x80)[0]
    return {
        "file_name": rom_path.name,
        "file_size": len(raw),
        "file_sha256": sha256_bytes(raw),
        "title": rom.name.decode("ascii", errors="replace").rstrip("\x00"),
        "game_code": rom.idCode.decode("ascii", errors="replace"),
        "maker_code": rom.developerCode.decode("ascii", errors="replace"),
        "unit_code": unit_code,
        "device_capacity": device_cap,
        "cart_capacity_bytes": 128 * 1024 * (1 << device_cap),
        "rom_version": rom_ver,
        "used_rom_size_header": used_size,
        "secure_area_crc": f"0x{secure_crc:04X}",
        "header_crc": f"0x{header_crc:04X}",
        "arm9_ram_address": f"0x{rom.arm9RamAddress:08X}",
        "arm9_entry_address": f"0x{rom.arm9EntryAddress:08X}",
        "arm9_size": len(rom.arm9),
        "arm9_sha256": sha256_bytes(rom.arm9),
        "arm9_post_data_size": len(rom.arm9PostData),
        "arm7_ram_address": f"0x{rom.arm7RamAddress:08X}",
        "arm7_entry_address": f"0x{rom.arm7EntryAddress:08X}",
        "arm7_size": len(rom.arm7),
        "arm7_sha256": sha256_bytes(rom.arm7),
        "arm9_overlay_count": len(rom.arm9OverlayTable) // 32,
        "arm7_overlay_count": len(rom.arm7OverlayTable) // 32,
        "icon_banner_size": len(rom.iconBanner),
        "icon_banner_sha256": sha256_bytes(rom.iconBanner),
    }


def extract_folder(folder, out_root: Path, rel: str = "", records: list | None = None):
    if records is None:
        records = []
    for sub_name, sub_folder in sorted(folder.folders):
        sub_rel = f"{rel}{sub_name}/"
        (out_root / sub_rel).mkdir(parents=True, exist_ok=True)
        extract_folder(sub_folder, out_root, sub_rel, records)
    for fname in sorted(folder.files):
        fpath = f"{rel}{fname}"
        fid = rom_global.filenames.idOf(fpath)
        data = rom_global.files[fid]
        target = out_root / fpath
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        magic = data[:8].hex(" ").upper() if data else ""
        ascii_head = "".join(chr(b) if 32 <= b < 127 else "." for b in data[:8])
        records.append({
            "path": fpath,
            "file_id": fid,
            "size": len(data),
            "sha256": sha256_bytes(data),
            "magic_hex": magic,
            "magic_ascii": ascii_head,
        })
    return records


def extract_overlays(rom: ndspy.rom.NintendoDSRom, table: bytes, out_dir: Path, kind: str) -> list[dict]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ov_list = []
    count = len(table) // 32
    for i in range(count):
        ov_id, ram_addr, ram_size, bss_size, static_init_start, static_init_end, file_id, reserved = (
            struct.unpack_from("<8I", table, i * 32)
        )
        data = rom.files[file_id] if file_id < len(rom.files) else b""
        fname = f"overlay_{ov_id:04d}.bin"
        (out_dir / fname).write_bytes(data)
        ov_list.append({
            "kind": kind,
            "overlay_id": ov_id,
            "file_id": file_id,
            "ram_address": f"0x{ram_addr:08X}",
            "ram_size": ram_size,
            "bss_size": bss_size,
            "static_init_start": f"0x{static_init_start:08X}",
            "static_init_end": f"0x{static_init_end:08X}",
            "reserved": f"0x{reserved:08X}",
            "compressed_flag": bool((reserved >> 24) & 1),
            "compressed_size_field": reserved & 0x00FFFFFF,
            "file_size": len(data),
            "sha256": sha256_bytes(data),
        })
    return ov_list


def extract_one(tag: str, rom_path: Path, out_dir: Path) -> dict:
    global rom_global
    rom = ndspy.rom.NintendoDSRom.fromFile(str(rom_path))
    rom_global = rom
    out_dir.mkdir(parents=True, exist_ok=True)

    info = parse_header_info(rom_path, rom)

    # Save ARM9 / ARM7 / tables / banner
    sys_dir = out_dir / "_sys"
    sys_dir.mkdir(parents=True, exist_ok=True)
    (sys_dir / "arm9.bin").write_bytes(rom.arm9)
    (sys_dir / "arm9_post.bin").write_bytes(rom.arm9PostData)
    (sys_dir / "arm7.bin").write_bytes(rom.arm7)
    (sys_dir / "arm9_overlay_table.bin").write_bytes(rom.arm9OverlayTable)
    (sys_dir / "arm7_overlay_table.bin").write_bytes(rom.arm7OverlayTable)
    (sys_dir / "icon_banner.bin").write_bytes(rom.iconBanner)

    # Parse banner titles (UTF-16LE, 6 languages starting at 0x240, 0x100 bytes each)
    banner_titles = {}
    lang_names = ["ja", "en", "fr", "de", "it", "es"]
    if len(rom.iconBanner) >= 0x840:
        for idx, lname in enumerate(lang_names):
            raw_t = rom.iconBanner[0x240 + idx * 0x100 : 0x340 + idx * 0x100]
            banner_titles[lname] = raw_t.decode("utf-16le", errors="replace").split("\x00")[0]
    info["banner_titles"] = banner_titles

    ov9 = extract_overlays(rom, rom.arm9OverlayTable, out_dir / "_overlays_arm9", "arm9")
    ov7 = extract_overlays(rom, rom.arm7OverlayTable, out_dir / "_overlays_arm7", "arm7")

    fs_dir = out_dir / "data"
    records = extract_folder(rom.filenames, fs_dir)

    # Detect any unreferenced file_ids (not in overlays and not in filename table)
    referenced_ids = {r["file_id"] for r in records}
    referenced_ids.update(o["file_id"] for o in ov9)
    referenced_ids.update(o["file_id"] for o in ov7)
    unreferenced = []
    for fid in range(len(rom.files)):
        if fid not in referenced_ids:
            data = rom.files[fid]
            unreferenced.append({
                "file_id": fid,
                "size": len(data),
                "sha256": sha256_bytes(data),
            })

    return {
        "tag": tag,
        "header": info,
        "total_fat_entries": len(rom.files),
        "nitrofs_file_count": len(records),
        "unreferenced_file_ids": unreferenced,
        "overlays_arm9": ov9,
        "overlays_arm7": ov7,
        "files": records,
    }


def main():
    root = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
    jp_info = extract_one("jp", root / "work/roms/saga2_jp.nds", root / "work/fs_jp")
    en_info = extract_one("en", root / "work/roms/saga2_en.nds", root / "work/fs_en")

    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    (reports_dir / "nitrofs_jp.json").write_text(json.dumps(jp_info, indent=2, ensure_ascii=False), encoding="utf-8")
    (reports_dir / "nitrofs_en.json").write_text(json.dumps(en_info, indent=2, ensure_ascii=False), encoding="utf-8")

    # Compare JP vs EN
    jp_map = {f["path"]: f for f in jp_info["files"]}
    en_map = {f["path"]: f for f in en_info["files"]}
    all_paths = sorted(set(jp_map) | set(en_map))

    diff = {
        "header_diff": {},
        "arm9_changed": jp_info["header"]["arm9_sha256"] != en_info["header"]["arm9_sha256"],
        "arm7_changed": jp_info["header"]["arm7_sha256"] != en_info["header"]["arm7_sha256"],
        "banner_changed": jp_info["header"]["icon_banner_sha256"] != en_info["header"]["icon_banner_sha256"],
        "overlays_arm9_changed": [],
        "only_in_jp": [],
        "only_in_en": [],
        "changed_files": [],
        "identical_file_count": 0,
    }
    for k in jp_info["header"]:
        if jp_info["header"][k] != en_info["header"][k]:
            diff["header_diff"][k] = {"jp": jp_info["header"][k], "en": en_info["header"][k]}

    ov9_jp = {o["overlay_id"]: o for o in jp_info["overlays_arm9"]}
    ov9_en = {o["overlay_id"]: o for o in en_info["overlays_arm9"]}
    for oid in sorted(set(ov9_jp) | set(ov9_en)):
        a, b = ov9_jp.get(oid), ov9_en.get(oid)
        if not a or not b or a["sha256"] != b["sha256"] or a["ram_size"] != b["ram_size"]:
            diff["overlays_arm9_changed"].append({
                "overlay_id": oid,
                "jp_size": a["file_size"] if a else None,
                "en_size": b["file_size"] if b else None,
                "jp_compressed": a["compressed_flag"] if a else None,
                "en_compressed": b["compressed_flag"] if b else None,
                "jp_ram_size": a["ram_size"] if a else None,
                "en_ram_size": b["ram_size"] if b else None,
            })

    for p in all_paths:
        a, b = jp_map.get(p), en_map.get(p)
        if a and not b:
            diff["only_in_jp"].append({"path": p, "size": a["size"]})
        elif b and not a:
            diff["only_in_en"].append({"path": p, "size": b["size"]})
        elif a["sha256"] != b["sha256"]:
            diff["changed_files"].append({
                "path": p,
                "jp_size": a["size"],
                "en_size": b["size"],
                "delta": b["size"] - a["size"],
                "jp_magic": a["magic_ascii"],
                "en_magic": b["magic_ascii"],
            })
        else:
            diff["identical_file_count"] += 1

    (reports_dir / "jp_en_diff.json").write_text(json.dumps(diff, indent=2, ensure_ascii=False), encoding="utf-8")

    print("=== JP HEADER ===")
    for k, v in jp_info["header"].items():
        print(f"  {k}: {v}")
    print(f"JP FAT={jp_info['total_fat_entries']} NitroFS={jp_info['nitrofs_file_count']} Unref={len(jp_info['unreferenced_file_ids'])}")
    print(f"EN FAT={en_info['total_fat_entries']} NitroFS={en_info['nitrofs_file_count']} Unref={len(en_info['unreferenced_file_ids'])}")
    print(f"Identical files: {diff['identical_file_count']} | Changed: {len(diff['changed_files'])} | Only JP: {len(diff['only_in_jp'])} | Only EN: {len(diff['only_in_en'])}")
    print(f"ARM9 changed: {diff['arm9_changed']} | ARM7 changed: {diff['arm7_changed']} | Banner changed: {diff['banner_changed']}")
    print(f"ARM9 overlays changed: {len(diff['overlays_arm9_changed'])} / {len(ov9_jp)}")
    print("\n=== CHANGED OVERLAYS ===")
    for o in diff["overlays_arm9_changed"]:
        print(" ", o)
    print("\n=== ONLY IN EN ===")
    for x in diff["only_in_en"][:30]:
        print(" ", x)
    print("\n=== ONLY IN JP ===")
    for x in diff["only_in_jp"][:30]:
        print(" ", x)
    print("\n=== CHANGED FILES (sample/count) ===")
    by_dir = {}
    for c in diff["changed_files"]:
        d = c["path"].split("/")[0] if "/" in c["path"] else "<root>"
        by_dir[d] = by_dir.get(d, 0) + 1
    print("  By top dir:", by_dir)


if __name__ == "__main__":
    main()
