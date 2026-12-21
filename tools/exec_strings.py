"""Extractor and safe pool-repacking reinserter for ARM9 & Overlay 1 embedded strings."""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
A9_BASE = 0x02000000
OV_BASE = 0x0213C9C0

# Verified ARM9 strings to localize (player-visible only; debug/engine strings excluded).
# Each entry lists: id, ptr_offsets (RAM ptr locations in ARM9), ja_off, ja_text, en_ref, context
def extract_exec_json():
    src = json.loads((ROOT / "reports/exec_strings_map.json").read_text(encoding="utf-8"))
    a9_jp = (ROOT / "work/fs_jp/_sys/arm9.bin").read_bytes()
    ov1_jp = (ROOT / "work/fs_jp/_overlays_arm9/overlay_0001.bin").read_bytes()

    entries = []
    # Group ARM9 pointers by unique ja_str_off
    for item in src["arm9_repointed_strings"]:
        ja = item["ja"]
        # Skip purely format placeholders or debug labels that shouldn't be translated
        ctx = "arm9:debug" if any(k in ja for k in ("削除", "ステップ", "リクエスト")) else "arm9:ui_battle"
        status = "skipped" if ctx == "arm9:debug" or ja in ("%s%s", "１２３４５６７８") else "untranslated"
        entries.append({
            "id": f"arm9:{item['ptr_off']}",
            "source_file": "arm9.bin",
            "offset": item["jp_str_off"],
            "pointer_address": item["ptr_off"],
            "ja": ja,
            "en": item["en"],
            "fr": "",
            "control_codes": codec.extract_control_codes(ja),
            "display_limit": {},
            "context": ctx,
            "translation_status": status,
            "validation_status": "untested",
        })

    for item in src["overlay1_strings"]:
        ja = item["ja"]
        if ja.startswith("./data/") or "std::" in ja or "vector length" in ja or ja in ("%s", "%s%s", "%s%s%s", "%d%s", "%d%s！"):
            status = "skipped"
            ctx = "ov1:engine"
        else:
            status = "untranslated"
            ctx = "ov1:battle_result"
        entries.append({
            "id": f"ov1:{item['offset']}",
            "source_file": "overlay_0001.bin",
            "offset": item["offset"],
            "pointer_address": ",".join(item["refs"]),
            "ja": ja,
            "en": "",
            "fr": "",
            "control_codes": codec.extract_control_codes(ja),
            "display_limit": {},
            "context": ctx,
            "translation_status": status,
            "validation_status": "untested",
        })

    payload = {"format": "exec_strings", "count": len(entries), "entries": entries}
    (ROOT / "extracted/exec_strings.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    tr_path = ROOT / "translations/exec_strings.json"
    if not tr_path.exists():
        tr_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Extracted {len(entries)} ARM9/OV1 entries -> extracted/exec_strings.json")


def _subtract_ranges(
    regions: list[tuple[int, int]], used: list[tuple[int, int]]
) -> list[list[int]]:
    """Return disjoint free intervals [start, end) = regions \\ used."""
    free = [[s, e] for s, e in regions if s < e]
    for us, ue in used:
        nxt: list[list[int]] = []
        for s, e in free:
            if ue <= s or us >= e:
                nxt.append([s, e])
            else:
                if s < us:
                    nxt.append([s, us])
                if ue < e:
                    nxt.append([ue, e])
        free = nxt
    return free


def patch_binary_strings(
    buf: bytearray,
    base_ram: int,
    replacements: list[dict],
    pool_regions: list[tuple[int, int]],
) -> int:
    """Two-pass safe pool-repacking reinserter with post-write self-verification.

    Pass 1 writes strings that fit in-place and reserves their byte ranges so Pass 2
    NEVER allocates over a live in-place string. Pass 3 verifies EVERY pointer reads
    back the exact expected byte sequence.
    """
    used_ranges: list[tuple[int, int]] = []
    deferred: list[tuple[dict, bytes]] = []
    patched_count = 0

    # Pass 1: fit-in-place strings (reserve exact [orig_off, end+1) so pool cannot clobber them)
    for r in replacements:
        fr = r.get("fr", "")
        if not fr:
            continue
        encoded = codec.encode_text(fr)
        orig_off = int(r["offset"], 16)
        end = buf.find(b"\x00", orig_off)
        # Preserve trailing NUL padding up to next non-zero byte / 4-byte boundary
        if end != -1 and len(encoded) <= (end - orig_off):
            buf[orig_off : orig_off + len(encoded)] = encoded
            buf[orig_off + len(encoded)] = 0
            for k in range(orig_off + len(encoded) + 1, end):
                buf[k] = 0
            used_ranges.append((orig_off, orig_off + len(encoded) + 1))
            patched_count += 1
        else:
            deferred.append((r, encoded))

    # Subtract all live in-place strings from allocatable pool regions!
    free_cursors = _subtract_ranges(pool_regions, used_ranges)
    placed: dict[bytes, int] = {}

    def alloc(raw: bytes) -> int:
        if raw in placed:
            return placed[raw]
        need = len(raw) + 1
        for cur in free_cursors:
            aligned = (cur[0] + 3) & ~3
            if aligned + need <= cur[1]:
                buf[aligned : aligned + len(raw)] = raw
                buf[aligned + len(raw)] = 0
                cur[0] = aligned + need
                placed[raw] = base_ram + aligned
                return base_ram + aligned
        raise RuntimeError(f"Insufficient free space in executable pool for {raw!r} ({need}B)")

    # Pass 2: allocate deferred strings strictly in remaining free space & repoint all refs
    for r, encoded in deferred:
        new_ram = alloc(encoded)
        for ptr_hex in r["pointer_address"].split(","):
            ptr_hex = ptr_hex.strip()
            if not ptr_hex:
                continue
            p_off = int(ptr_hex, 16)
            struct.pack_into("<I", buf, p_off, new_ram)
        patched_count += 1

    # Pass 3: self-verify every single patched pointer reads back the exact expected bytes!
    for r in replacements:
        fr = r.get("fr", "")
        if not fr:
            continue
        expected = codec.encode_text(fr)
        for ptr_hex in r["pointer_address"].split(","):
            ptr_hex = ptr_hex.strip()
            if not ptr_hex:
                continue
            p_off = int(ptr_hex, 16)
            ram = struct.unpack_from("<I", buf, p_off)[0]
            off = ram - base_ram
            end = buf.find(b"\x00", off)
            got = bytes(buf[off:end])
            if got != expected:
                raise RuntimeError(
                    f"Self-verify FAILED for {r['id']} at ptr 0x{p_off:06x} -> 0x{off:06x}: "
                    f"got={got!r} expected={expected!r}"
                )

    return patched_count


def main():
    extract_exec_json()


if __name__ == "__main__":
    main()
