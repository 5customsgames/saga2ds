"""Exhaustive extractor for SaGa 2 DS with lossless round-trip verification."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import formats

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data"
FS_EN = ROOT / "work/fs_en/data"
EXTRACTED_DIR = ROOT / "extracted"
TRANSLATIONS_DIR = ROOT / "translations"

# Verified BIN\x00 fixed-width table specs: (rel_path, prefix_len, text_field_len)
BIN_TABLE_SPECS = [
    ("data/sound/sound_musicbox.bin", 4, 64),
    ("data/chara/meatdic_race.bin", 4, 16),
]


def make_entry(
    entry_id: str,
    source_file: str,
    offset: int,
    pointer_offset: int,
    ja_raw: bytes,
    en_raw: bytes | None,
    context: str,
    display_limit: dict | None = None,
) -> dict:
    ja = codec.decode_bytes(ja_raw)
    en = codec.decode_bytes(en_raw) if en_raw is not None else ""
    controls = codec.extract_control_codes(ja)
    return {
        "id": entry_id,
        "source_file": source_file,
        "offset": f"0x{offset:06X}",
        "pointer_address": f"0x{pointer_offset:06X}",
        "ja": ja,
        "en": en,
        "fr": "",
        "control_codes": controls,
        "display_limit": display_limit or {},
        "context": context,
        "translation_status": "untranslated" if ja_raw else "skipped",
        "validation_status": "untested",
    }


def extract_dmst_all() -> tuple[list[dict], int, int]:
    entries: list[dict] = []
    files = sorted((FS_JP / "data/msg").glob("*.mst"))
    roundtrip_ok = 0
    for p_jp in files:
        rel = p_jp.relative_to(FS_JP).as_posix()
        b_jp = p_jp.read_bytes()
        blocks_jp = formats.parse_dmst(b_jp)
        rebuilt = formats.build_dmst(blocks_jp)
        if rebuilt != b_jp:
            raise AssertionError(f"DMST round-trip FAILED for {rel}: {len(rebuilt)} != {len(b_jp)}")
        roundtrip_ok += 1

        p_en = FS_EN / rel
        blocks_en = formats.parse_dmst(p_en.read_bytes()) if p_en.exists() else []
        for bi, blk in enumerate(blocks_jp):
            blk_en = blocks_en[bi] if bi < len(blocks_en) else None
            for si, s in enumerate(blk.strings):
                s_en = blk_en.strings[si].raw if (blk_en and si < len(blk_en.strings)) else None
                # Usually sub_index 0=dialogue, 1=speaker, 2=emotion/portrait tag
                ctx_map = {0: "dialogue", 1: "speaker", 2: "portrait_or_tag"}
                ctx = f"dmst:{ctx_map.get(si, f'sub_{si}')}"
                eid = f"dmst:{rel}:{bi:04d}:{si:02d}"
                entries.append(make_entry(eid, rel, s.offset, s.pointer_offset, s.raw, s_en, ctx))
    return entries, len(files), roundtrip_ok


def extract_msb_all() -> tuple[list[dict], int, int]:
    entries: list[dict] = []
    files = sorted((FS_JP / "data/msg").glob("*.msb"))
    roundtrip_ok = 0
    for p_jp in files:
        rel = p_jp.relative_to(FS_JP).as_posix()
        b_jp = p_jp.read_bytes()
        strs_jp = formats.parse_msb(b_jp)
        rebuilt = formats.build_msb(strs_jp)
        if rebuilt != b_jp:
            raise AssertionError(f"MSB round-trip FAILED for {rel}: {len(rebuilt)} != {len(b_jp)}")
        roundtrip_ok += 1

        p_en = FS_EN / rel
        strs_en = formats.parse_msb(p_en.read_bytes()) if p_en.exists() else []
        for i, s in enumerate(strs_jp):
            s_en = strs_en[i].raw if i < len(strs_en) else None
            eid = f"msb:{rel}:{i:04d}"
            entries.append(make_entry(eid, rel, s.offset, s.pointer_offset, s.raw, s_en, "msb:static_ui"))
    return entries, len(files), roundtrip_ok


def extract_dngc_all() -> tuple[list[dict], int, int]:
    entries: list[dict] = []
    files = []
    for p in sorted((FS_JP / "data").rglob("*.bin")):
        if p.read_bytes()[:4] == b"DNGC":
            files.append(p)
    roundtrip_ok = 0
    for p_jp in files:
        rel = p_jp.relative_to(FS_JP).as_posix()
        b_jp = p_jp.read_bytes()
        ents_jp = formats.parse_dngc(b_jp)
        rebuilt = formats.build_dngc(ents_jp)
        if rebuilt != b_jp:
            raise AssertionError(f"DNGC round-trip FAILED for {rel}: {len(rebuilt)} != {len(b_jp)}")
        roundtrip_ok += 1

        p_en = FS_EN / rel
        ents_en = formats.parse_dngc(p_en.read_bytes()) if p_en.exists() else []
        for ei, ent in enumerate(ents_jp):
            ent_en = ents_en[ei] if ei < len(ents_en) else None
            for si, raw in enumerate(ent.strings):
                raw_en = ent_en.strings[si] if (ent_en and si < len(ent_en.strings)) else None
                role = "name_or_title" if si == 0 else "description_or_alt"
                eid = f"dngc:{rel}:{ei:04d}:{si}"
                entries.append(
                    make_entry(eid, rel, ent.offset, ent.pointer_offset, raw, raw_en, f"dngc:{role}")
                )
    return entries, len(files), roundtrip_ok


def extract_dcpb_all() -> tuple[list[dict], int, int]:
    entries: list[dict] = []
    files = sorted((FS_JP / "data").rglob("*.scripb")) + sorted((FS_JP / "test").rglob("*.scripb"))
    roundtrip_ok = 0
    for p_jp in files:
        rel = p_jp.relative_to(FS_JP).as_posix()
        b_jp = p_jp.read_bytes()
        d_jp = formats.parse_dcpb(b_jp)
        rebuilt = formats.build_dcpb(d_jp)
        if rebuilt != b_jp:
            raise AssertionError(f"DCPB round-trip FAILED for {rel}: {len(rebuilt)} != {len(b_jp)}")
        roundtrip_ok += 1

        if not d_jp.strings:
            continue
        p_en = FS_EN / rel
        d_en = formats.parse_dcpb(p_en.read_bytes()) if p_en.exists() else None
        for i, s in enumerate(d_jp.strings):
            s_en = d_en.strings[i].raw if (d_en and i < len(d_en.strings)) else None
            eid = f"dcpb:{rel}:{i:04d}"
            entries.append(make_entry(eid, rel, s.offset, s.pointer_offset, s.raw, s_en, "dcpb:script_message"))
    return entries, len(files), roundtrip_ok


def extract_bin_tables_all() -> tuple[list[dict], int, int]:
    entries: list[dict] = []
    roundtrip_ok = 0
    for rel, pref_len, field_len in BIN_TABLE_SPECS:
        b_jp = (FS_JP / rel).read_bytes()
        t_jp = formats.parse_bin_table(b_jp, pref_len, field_len)
        rebuilt = formats.build_bin_table(t_jp)
        if rebuilt != b_jp:
            raise AssertionError(f"BIN round-trip FAILED for {rel}: {len(rebuilt)} != {len(b_jp)}")
        roundtrip_ok += 1

        p_en = FS_EN / rel
        t_en = formats.parse_bin_table(p_en.read_bytes(), pref_len, field_len) if p_en.exists() else None
        for i, r in enumerate(t_jp.records):
            r_en = t_en.records[i].text_bytes if (t_en and i < len(t_en.records)) else None
            eid = f"bin:{rel}:{i:04d}"
            entries.append(
                make_entry(
                    eid,
                    rel,
                    r.offset,
                    r.pointer_offset,
                    r.text_bytes,
                    r_en,
                    "bin:fixed_table",
                    display_limit={"max_bytes_excl_nul": field_len - 1},
                )
            )
    return entries, len(BIN_TABLE_SPECS), roundtrip_ok


def save_bucket(name: str, entries: list[dict], overwrite_translations: bool = False):
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    TRANSLATIONS_DIR.mkdir(parents=True, exist_ok=True)
    ex_path = EXTRACTED_DIR / f"{name}.json"
    tr_path = TRANSLATIONS_DIR / f"{name}.json"
    payload = {
        "format": name,
        "count": len(entries),
        "entries": entries,
    }
    ex_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    if overwrite_translations or not tr_path.exists():
        tr_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    summary = {}
    for name, fn in (
        ("dmst", extract_dmst_all),
        ("msb", extract_msb_all),
        ("dngc", extract_dngc_all),
        ("dcpb", extract_dcpb_all),
        ("bin_tables", extract_bin_tables_all),
    ):
        ents, nfiles, ok = fn()
        save_bucket(name, ents)
        non_empty = sum(1 for e in ents if e["ja"] != "")
        summary[name] = {
            "files": nfiles,
            "roundtrip_ok": ok,
            "total_slots": len(ents),
            "non_empty_ja": non_empty,
            "with_en": sum(1 for e in ents if e["en"] != ""),
        }
        print(f"  {name:10s}: {ok:3d}/{nfiles:3d} files round-trip OK | {len(ents):5d} slots ({non_empty:5d} non-empty JA)")

    # Write manifest
    (EXTRACTED_DIR / "manifest.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    total_slots = sum(v["total_slots"] for v in summary.values())
    total_non_empty = sum(v["non_empty_ja"] for v in summary.values())
    print(f"\nTOTAL STRUCTURED SLOTS: {total_slots} ({total_non_empty} non-empty JA)")


if __name__ == "__main__":
    main()
