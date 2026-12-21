"""Build Beta 04: Beta 03 + fixed NSCR v0x0100 + padded op_logo.NCGR (10304B) + French title menu buttons."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import ndspy.rom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import exec_strings
import make_patch
import patch_ov4_keyboard
import rebuild_rom

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"
TITLE_FR_DIR = ROOT / "fonts/title_fr"

TITLE_FILES = (
    "op_logo.NCGR",
    "op_logo.NSCR",
    "op_txt.NCGR",
    "op_txt.NSCR",
    "op_newgame.NCGR",
    "op_newgame.NSCR",
    "op_newgame2.NCGR",
    "op_newgame2.NSCR",
    "op_loadgame.NCGR",
    "op_loadgame.NSCR",
    "op_dictionary.NCGR",
    "op_dictionary.NSCR",
)


def main() -> None:
    de = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    out_rom = ROOT / "work/build/saga2_fr_beta04.nds"
    rep = rebuild_rom.build_rom(
        tr_dir=TR_DIR, out_rom=out_rom, inject_fonts=True, update_banner=True, verify_reopen=True
    )
    rom = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))

    # Patch overlay_0001.bin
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

    # Patch arm9.bin
    a9_data = bytearray(rom.arm9)
    a9_reps = [e for e in de["entries"] if e["source_file"] == "arm9.bin" and e.get("fr")]
    pool_a9 = [
        (0x100F78, 0x100FB8), (0x101BF8, 0x101C34), (0x101C58, 0x101CE8), (0x103B08, 0x103C7E),
    ]
    n_a9 = exec_strings.patch_binary_strings(a9_data, exec_strings.A9_BASE, a9_reps, pool_a9)
    rom.arm9 = bytes(a9_data)

    # Patch overlay_0004.bin Latin keyboard
    rom.files[4] = patch_ov4_keyboard.patch_ov4_keyboard(rom.files[4])

    # Inject French title graphics (logo, intro text, and 4 menu buttons)
    gfx_replaced = []
    for name in TITLE_FILES:
        rel = f"data/0_title/{name}"
        fid = rom.filenames.idOf(rel)
        if fid is None:
            raise RuntimeError(f"NitroFS path not found: {rel}")
        new_data = (TITLE_FR_DIR / name).read_bytes()
        rom.files[fid] = new_data
        gfx_replaced.append({"file": rel, "fid": fid, "size": len(new_data)})

    rom.saveToFile(str(out_rom))

    rep["ov1_patched_strings"] = n_ov1
    rep["arm9_patched_strings"] = n_a9
    rep["ov4_latin_keyboard"] = True
    rep["title_gfx_replaced"] = gfx_replaced
    rep["output_size"] = out_rom.stat().st_size
    rep["output_sha256"] = rebuild_rom.sha256_file(out_rom)
    (ROOT / "reports/build_beta04.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds",
        out_rom,
        ROOT / "patches/saga2_fr_beta04.xdelta",
        make_patch.find_xdelta(),
    )
    (ROOT / "reports/patch_saga2_fr_beta04.json").write_text(
        json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Title GFX replaced: {len(gfx_replaced)} files")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
