"""Build Beta 05: Beta 04 + Confirm->Confirmer in ov4 + French w_help5 (AIDE) + all 44 w_ttl banners."""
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
MENU_BG1_FR_DIR = ROOT / "fonts/menu_bg1_fr"
BGD_FR_DIR = ROOT / "fonts/bgd_fr"

TITLE_FILES = (
    "op_logo.NCGR", "op_logo.NSCR",
    "op_txt.NCGR", "op_txt.NSCR",
    "op_newgame.NCGR", "op_newgame.NSCR",
    "op_newgame2.NCGR", "op_newgame2.NSCR",
    "op_loadgame.NCGR", "op_loadgame.NSCR",
    "op_dictionary.NCGR", "op_dictionary.NSCR",
    "touch.NCGR",
)


def build_case_insensitive_index(rom: ndspy.rom.NintendoDSRom) -> dict[str, int]:
    idx: dict[str, int] = {}

    def walk(folder, prefix: str = "") -> None:
        for f in folder.files:
            rel = prefix + f
            fid = rom.filenames.idOf(rel)
            if fid is not None:
                idx[rel.lower()] = fid
        for name, sub in folder.folders:
            walk(sub, prefix + name + "/")

    walk(rom.filenames)
    return idx


def main() -> None:
    tag = sys.argv[1] if len(sys.argv) > 1 else "beta05"
    de = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    out_rom = ROOT / f"work/build/saga2_fr_{tag}.nds"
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
    # Hardcoded battle start button label (ov1 0x038810, 12-byte buffer: "バトル開始")
    start_btn = b"Combattre !\x00"
    assert len(start_btn) == 12
    ov1_data[0x038810:0x03881C] = start_btn
    rom.files[1] = bytes(ov1_data)

    # Patch arm9.bin
    a9_data = bytearray(rom.arm9)
    a9_reps = [e for e in de["entries"] if e["source_file"] == "arm9.bin" and e.get("fr")]
    pool_a9 = [
        (0x100F78, 0x100FB8), (0x101BF8, 0x101C34), (0x101C58, 0x101CE8), (0x103B08, 0x103C7E),
    ]
    n_a9 = exec_strings.patch_binary_strings(a9_data, exec_strings.A9_BASE, a9_reps, pool_a9)
    # Hardcoded battle command "なにもしない" (arm9 0x104cf8, 28-byte buffer, strict 2-byte full-width SJIS like EN)
    nothing_fw = "Ｎｅ　ｒｉｅｎ　ｆａｉｒｅ".encode("cp932")
    assert len(nothing_fw) == 26
    a9_data[0x104CF8:0x104D14] = nothing_fw + b"\x00\x00"
    rom.arm9 = bytes(a9_data)

    # Patch overlay_0004.bin Latin keyboard + Confirm -> Confirmer
    rom.files[4] = patch_ov4_keyboard.patch_ov4_keyboard(rom.files[4])
    assert b"Confirmer\x00" in rom.files[4][0x022570:0x022584]

    ci = build_case_insensitive_index(rom)

    # Inject French title graphics (12 files)
    gfx_replaced = []
    for name in TITLE_FILES:
        rel = f"data/0_title/{name}"
        fid = ci[rel.lower()]
        new_data = (TITLE_FR_DIR / name).read_bytes()
        rom.files[fid] = new_data
        gfx_replaced.append({"file": rel, "fid": fid, "size": len(new_data)})

    # Inject French menu banners (w_help5 + 44 w_ttlXX = 90 files)
    menu_replaced = []
    for p in sorted(MENU_BG1_FR_DIR.iterdir()):
        if p.suffix.upper() not in (".NCGR", ".NSCR"):
            continue
        rel = f"data/menu/bg1/{p.name}"
        fid = ci.get(rel.lower())
        if fid is None:
            raise RuntimeError(f"NitroFS path not found: {rel}")
        new_data = p.read_bytes()
        rom.files[fid] = new_data
        menu_replaced.append({"file": rel, "fid": fid, "size": len(new_data)})

    # Inject French full-screen title logos (data/bgd/0009 & 0010)
    bgd_replaced = []
    for name in ("0009.NCGR", "0009.NSCR", "0010.NCGR", "0010.NSCR"):
        rel = f"data/bgd/{name}"
        fid = ci[rel.lower()]
        new_data = (BGD_FR_DIR / name).read_bytes()
        rom.files[fid] = new_data
        bgd_replaced.append({"file": rel, "fid": fid, "size": len(new_data)})

    # Inject French cel sprites (TEAM NAME -> ÉQUIPE)
    cel_dir = ROOT / "fonts/cel_fr"
    if (cel_dir / "t_name_m.NCGR").exists():
        fid = ci["data/menu/cel/t_name_m.ncgr"]
        rom.files[fid] = (cel_dir / "t_name_m.NCGR").read_bytes()

    # Inject French credit line above copyright (data/op/op_logo_down)
    op_dir = ROOT / "fonts/op_fr"
    for name in ("op_logo_down.NCGR", "op_logo_down.NSCR"):
        if (op_dir / name).exists():
            fid = ci[f"data/op/{name.lower()}"]
            rom.files[fid] = (op_dir / name).read_bytes()

    rom.saveToFile(str(out_rom))

    rep["ov1_patched_strings"] = n_ov1
    rep["arm9_patched_strings"] = n_a9
    rep["ov4_latin_keyboard"] = True
    rep["ov4_confirm_label"] = "Confirmer"
    rep["title_gfx_replaced"] = len(gfx_replaced)
    rep["menu_bg1_gfx_replaced"] = len(menu_replaced)
    rep["bgd_title_gfx_replaced"] = len(bgd_replaced)
    rep["output_size"] = out_rom.stat().st_size
    rep["output_sha256"] = rebuild_rom.sha256_file(out_rom)
    (ROOT / f"reports/build_{tag}.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds",
        out_rom,
        ROOT / f"patches/saga2_fr_{tag}.xdelta",
        make_patch.find_xdelta(),
    )
    (ROOT / f"reports/patch_saga2_fr_{tag}.json").write_text(
        json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Title GFX: {len(gfx_replaced)} files | Menu BG1 GFX: {len(menu_replaced)} files | ov4: Confirmer")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
