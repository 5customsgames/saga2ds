"""Validate translations, reinsert modified text files, inject French NFTR fonts, and rebuild NDS ROM."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import ndspy.rom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import formats
import nftr_tool

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
JP_ROM = ROOT / "work/roms/saga2_jp.nds"
TRANSLATIONS_DIR = ROOT / "translations"
FONTS_DIR = ROOT / "fonts"
BUILD_DIR = ROOT / "work/build"

# Dynamic placeholder tags found in game text (e.g. (主人公名))
VAR_TOKEN_RE = re.compile(r"\((?:主人公名|仲間名[１２３]?|[^\)]{1,8}名)\)")

BIN_SPECS = {
    "data/sound/sound_musicbox.bin": (4, 64),
    "data/chara/meatdic_race.bin": (4, 16),
}

# These 3 DNGC tables are rendered by a strict 2-byte Shift-JIS routine that drops
# 1-byte ASCII bytes (< 0x80). EN localized them with 2-byte full-width ASCII too.
FULLWIDTH_DNGC_FILES = {
    "data/item/item_help.bin",
    "data/item/chain_help.bin",
    "data/item/item_chain_word.bin",
}

_ASCII_TO_FW: dict[str, str] = {
    " ": "\u3000",
    ".": "．", ",": "，", ":": "：", ";": "；", "!": "！", "?": "？",
    "(": "（", ")": "）", "[": "［", "]": "］", "{": "｛", "}": "｝",
    "'": "’", '"': "”", "-": "－", "+": "＋", "/": "／", "%": "％",
    "&": "＆", "*": "＊", "=": "＝", "<": "＜", ">": "＞", "_": "＿",
    "#": "＃", "~": "～",
}
for _c in range(ord("0"), ord("9") + 1):
    _ASCII_TO_FW[chr(_c)] = chr(_c - ord("0") + 0xFF10)
for _c in range(ord("A"), ord("Z") + 1):
    _ASCII_TO_FW[chr(_c)] = chr(_c - ord("A") + 0xFF21)
for _c in range(ord("a"), ord("z") + 1):
    _ASCII_TO_FW[chr(_c)] = chr(_c - ord("a") + 0xFF41)


def to_fullwidth_text(text: str) -> str:
    """Convert printable ASCII chars to full-width 2-byte Shift-JIS, keeping \\n/\\p/0x85xx."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "\\" and i + 1 < n and text[i + 1] in ("n", "p", "r", "t"):
            out.append(text[i : i + 2])
            i += 2
            continue
        if text[i] == "%" and i + 1 < n and text[i + 1] in ("s", "d", "c", "u"):
            out.append(text[i : i + 2])
            i += 2
            continue
        out.append(_ASCII_TO_FW.get(text[i], text[i]))
        i += 1
    return "".join(out)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest().upper()


def validate_entry(e: dict, glyph_sets: dict[str, set[int]]) -> list[str]:
    errs: list[str] = []
    fr = e.get("fr", "")
    if not fr:
        return errs
    ja = e.get("ja", "")

    # 1. Encoding check
    try:
        encoded = codec.encode_text(fr)
    except ValueError as exc:
        errs.append(f"[{e['id']}] encoding error: {exc}")
        return errs

    # 2. Check custom 0x85xx glyphs exist in ALL 3 NFTR fonts
    i = 0
    while i + 1 < len(encoded):
        if encoded[i] == 0x85:
            code = (encoded[i] << 8) | encoded[i + 1]
            for fname, cmap in glyph_sets.items():
                if code not in cmap:
                    errs.append(f"[{e['id']}] missing glyph 0x{code:04X} in {fname}")
            i += 2
        else:
            i += 1

    # 3. Preserve critical printf format specifiers & raw <0xXX> bytes
    ja_fmt = [c for c in codec.extract_control_codes(ja) if c.startswith("%") or c.startswith("<0x")]
    fr_fmt = [c for c in codec.extract_control_codes(fr) if c.startswith("%") or c.startswith("<0x")]
    if sorted(ja_fmt) != sorted(fr_fmt):
        errs.append(f"[{e['id']}] format/byte token mismatch: JA={ja_fmt} FR={fr_fmt}")

    # 4. Preserve dynamic Japanese variable placeholders like (主人公名)
    ja_vars = VAR_TOKEN_RE.findall(ja)
    fr_vars = VAR_TOKEN_RE.findall(fr)
    if sorted(ja_vars) != sorted(fr_vars):
        errs.append(f"[{e['id']}] variable token mismatch: JA={ja_vars} FR={fr_vars}")

    # 5. Fixed-width BIN byte limit check
    lim = e.get("display_limit") or {}
    if "max_bytes_excl_nul" in lim and len(encoded) > lim["max_bytes_excl_nul"]:
        errs.append(
            f"[{e['id']}] exceeds fixed byte limit: {len(encoded)} > {lim['max_bytes_excl_nul']}"
        )

    return errs


def load_overrides(tr_dir: Path, glyph_sets: dict[str, set[int]]) -> tuple[dict[str, dict[str, dict]], list[str]]:
    """Return {bucket: {source_file: {entry_id: entry}}} for entries with non-empty 'fr'."""
    overrides: dict[str, dict[str, dict]] = defaultdict(lambda: defaultdict(dict))
    errors: list[str] = []
    for bucket in ("dmst", "msb", "dngc", "dcpb", "bin_tables"):
        p = tr_dir / f"{bucket}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        for e in data["entries"]:
            if e.get("fr"):
                errors.extend(validate_entry(e, glyph_sets))
                overrides[bucket][e["source_file"]][e["id"]] = e
    return overrides, errors


def update_banner_french(rom: ndspy.rom.NintendoDSRom):
    banner = bytearray(rom.iconBanner)
    if len(banner) >= 0x840:
        fr_title = "SaGa 2 : La légende des reliques\nGODDESS OF DESTINY\nSQUARE ENIX — Patch FR"
        raw = fr_title.encode("utf-16le")
        assert len(raw) <= 0x100
        padded = raw + b"\x00" * (0x100 - len(raw))
        # Update all 6 language slots (JP DS ROM shows ja slot by default)
        for idx in range(6):
            banner[0x240 + idx * 0x100 : 0x340 + idx * 0x100] = padded
        rom.iconBanner = bytes(banner)


def build_rom(
    tr_dir: Path = TRANSLATIONS_DIR,
    out_rom: Path = BUILD_DIR / "saga2_fr_poc.nds",
    inject_fonts: bool = True,
    update_banner: bool = True,
    verify_reopen: bool = True,
) -> dict:
    # Load French NFTR glyph coverage
    glyph_sets: dict[str, set[int]] = {}
    font_bytes: dict[str, bytes] = {}
    for fname in ("iwa_min.NFTR", "system.NFTR", "btl88.NFTR"):
        fp = FONTS_DIR / fname
        if inject_fonts and fp.exists():
            b = fp.read_bytes()
            font_bytes[f"data/font/{fname}"] = b
            glyph_sets[fname] = set(nftr_tool.parse_nftr(b).char_map().keys())

    overrides, errors = load_overrides(tr_dir, glyph_sets)
    if errors:
        print("VALIDATION ERRORS:")
        for err in errors[:30]:
            print(" ", err)
        raise RuntimeError(f"{len(errors)} validation errors found; aborting ROM build.")

    rom = ndspy.rom.NintendoDSRom.fromFile(str(JP_ROM))
    replaced_files: list[str] = []
    replaced_strings = 0

    # Inject fonts
    for fpath, b in font_bytes.items():
        fid = rom.filenames.idOf(fpath)
        rom.files[fid] = b
        replaced_files.append(fpath)

    # Reinsert DMST
    for rel, id_map in overrides["dmst"].items():
        fid = rom.filenames.idOf(rel)
        blocks = formats.parse_dmst(rom.files[fid])
        for bi, blk in enumerate(blocks):
            for si, s in enumerate(blk.strings):
                eid = f"dmst:{rel}:{bi:04d}:{si:02d}"
                if eid in id_map:
                    s.raw = codec.encode_text(id_map[eid]["fr"])
                    replaced_strings += 1
        rom.files[fid] = formats.build_dmst(blocks)
        replaced_files.append(rel)

    # Reinsert MSB
    for rel, id_map in overrides["msb"].items():
        fid = rom.filenames.idOf(rel)
        strs = formats.parse_msb(rom.files[fid])
        for i, s in enumerate(strs):
            eid = f"msb:{rel}:{i:04d}"
            if eid in id_map:
                s.raw = codec.encode_text(id_map[eid]["fr"])
                replaced_strings += 1
        rom.files[fid] = formats.build_msb(strs)
        replaced_files.append(rel)

    # Reinsert DNGC
    for rel, id_map in overrides["dngc"].items():
        fid = rom.filenames.idOf(rel)
        ents = formats.parse_dngc(rom.files[fid])
        for ei, ent in enumerate(ents):
            for si in range(len(ent.strings)):
                eid = f"dngc:{rel}:{ei:04d}:{si}"
                if eid in id_map:
                    txt = id_map[eid]["fr"]
                    if rel in FULLWIDTH_DNGC_FILES:
                        txt = to_fullwidth_text(txt)
                    ent.strings[si] = codec.encode_text(txt)
                    replaced_strings += 1
        rom.files[fid] = formats.build_dngc(ents)
        replaced_files.append(rel)

    # Reinsert DCPB
    for rel, id_map in overrides["dcpb"].items():
        fid = rom.filenames.idOf(rel)
        dcpb = formats.parse_dcpb(rom.files[fid])
        for i, s in enumerate(dcpb.strings):
            eid = f"dcpb:{rel}:{i:04d}"
            if eid in id_map:
                s.raw = codec.encode_text(id_map[eid]["fr"])
                replaced_strings += 1
        rom.files[fid] = formats.build_dcpb(dcpb)
        replaced_files.append(rel)

    # Reinsert BIN tables
    for rel, id_map in overrides["bin_tables"].items():
        pref_len, field_len = BIN_SPECS[rel]
        fid = rom.filenames.idOf(rel)
        tbl = formats.parse_bin_table(rom.files[fid], pref_len, field_len)
        for i, r in enumerate(tbl.records):
            eid = f"bin:{rel}:{i:04d}"
            if eid in id_map:
                r.text_bytes = codec.encode_text(id_map[eid]["fr"])
                replaced_strings += 1
        rom.files[fid] = formats.build_bin_table(tbl)
        replaced_files.append(rel)

    if update_banner:
        update_banner_french(rom)

    out_rom.parent.mkdir(parents=True, exist_ok=True)
    rom.saveToFile(str(out_rom))

    # Re-open and verify every modified file parses cleanly back out of the rebuilt ROM
    if verify_reopen:
        chk = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))
        for fpath in font_bytes:
            fid = chk.filenames.idOf(fpath)
            nftr_tool.parse_nftr(chk.files[fid])
        for rel in overrides["dmst"]:
            formats.parse_dmst(chk.files[chk.filenames.idOf(rel)])
        for rel in overrides["msb"]:
            formats.parse_msb(chk.files[chk.filenames.idOf(rel)])
        for rel in overrides["dngc"]:
            formats.parse_dngc(chk.files[chk.filenames.idOf(rel)])
        for rel in overrides["dcpb"]:
            formats.parse_dcpb(chk.files[chk.filenames.idOf(rel)])
        for rel in overrides["bin_tables"]:
            p, f = BIN_SPECS[rel]
            formats.parse_bin_table(chk.files[chk.filenames.idOf(rel)], p, f)

    report = {
        "base_rom": str(JP_ROM),
        "base_sha256": sha256_file(JP_ROM),
        "output_rom": str(out_rom),
        "output_size": out_rom.stat().st_size,
        "output_sha256": sha256_file(out_rom),
        "replaced_files_count": len(replaced_files),
        "replaced_files": sorted(replaced_files),
        "replaced_strings_count": replaced_strings,
        "fonts_injected": sorted(font_bytes.keys()),
        "reopen_verified": verify_reopen,
    }
    return report


def main():
    rep = build_rom()
    print(json.dumps(rep, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
