"""Apply Alpha 11: finish ALL remaining DNGC files (subevent_message, chara_help, item_chain_word, item_help), rebuild ROM and verified xdelta3 patch."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import ndspy.rom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import data_item_help_1
import data_item_help_2
import exec_strings
import make_patch
import patch_ov4_keyboard
import rebuild_rom

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

ITEM_HELP_FR: dict[str, str] = {}
ITEM_HELP_FR.update(data_item_help_1.PART1)
ITEM_HELP_FR.update(data_item_help_2.PART2)


def main():
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    missing = []
    for e in d["entries"]:
        if e["source_file"] != "data/item/item_help.bin":
            continue
        if e["translation_status"] == "skipped":
            continue
        ja = e["ja"]
        if ja in ITEM_HELP_FR:
            e["fr"] = ITEM_HELP_FR[ja]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
        else:
            missing.append((e["id"], ja))
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"item_help.bin updated: {cnt} entries translated, {len(missing)} missing")
    if missing:
        for eid, ja in missing[:10]:
            print("  MISSING:", eid, repr(ja))
        sys.exit(1)

    de = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    out_rom = ROOT / "work/build/saga2_fr_alpha11.nds"
    rep = rebuild_rom.build_rom(tr_dir=TR_DIR, out_rom=out_rom, inject_fonts=True, update_banner=True, verify_reopen=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))
    ov1_data = bytearray(rom.files[1])
    ov1_reps = [e for e in de["entries"] if e["source_file"] == "overlay_0001.bin" and e.get("fr")]
    pool_ov1 = [
        (0x038084, 0x038097), (0x03809C, 0x0380B7), (0x0380B8, 0x0380C7),
        (0x0380D0, 0x0380E3), (0x0380E4, 0x0380EF), (0x0380F0, 0x0380FF),
    ]
    for e in ov1_reps:
        if e["id"] == "ov1:0x03809C" and len(codec.encode_text(e["fr"])) > 25:
            e["fr"] = "Oubli de « %s » !"
    n_ov1 = exec_strings.patch_binary_strings(ov1_data, exec_strings.OV_BASE, ov1_reps, pool_ov1)
    rom.files[1] = bytes(ov1_data)
    a9_data = bytearray(rom.arm9)
    a9_reps = [e for e in de["entries"] if e["source_file"] == "arm9.bin" and e.get("fr")]
    pool_a9 = [
        (0x100F78, 0x100FB8), (0x101BF8, 0x101C34), (0x101C58, 0x101CE8), (0x103B08, 0x103C7E),
    ]
    n_a9 = exec_strings.patch_binary_strings(a9_data, exec_strings.A9_BASE, a9_reps, pool_a9)
    rom.arm9 = bytes(a9_data)
    rom.files[4] = patch_ov4_keyboard.patch_ov4_keyboard(rom.files[4])
    rom.saveToFile(str(out_rom))

    rep["ov1_patched_strings"] = n_ov1
    rep["arm9_patched_strings"] = n_a9
    rep["ov4_latin_keyboard"] = True
    rep["output_size"] = out_rom.stat().st_size
    rep["output_sha256"] = rebuild_rom.sha256_file(out_rom)
    (ROOT / "reports/build_alpha11.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha11.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha11.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
