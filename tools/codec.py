"""Bidirectional Shift-JIS + French custom charmap codec for SaGa 2 DS."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
CHARMAP_PATH = ROOT / "glossary/fr_charmap.json"

# Standard Shift-JIS lead byte 0x85 is 100% UNUSED in all 3 game fonts
# (iwa_min.NFTR, system.NFTR, btl88.NFTR) and avoids 0x7F/0x80 control conflicts.
FR_CHARS = [
    # Lowercase French accented & ligatures
    "à", "â", "ä", "æ", "ç", "é", "è", "ê", "ë", "î", "ï",
    "ô", "ö", "œ", "ù", "û", "ü", "ÿ",
    # Uppercase French accented & ligatures
    "À", "Â", "Ä", "Æ", "Ç", "É", "È", "Ê", "Ë", "Î", "Ï",
    "Ô", "Ö", "Œ", "Ù", "Û", "Ü", "Ÿ",
    # French typography & punctuation
    "«", "»", "’", "‘", "–", "—", "°", "…", "€",
]


def build_default_charmap() -> dict[str, int]:
    """Map French characters to unused Shift-JIS codes 0x8540.. (skipping 0x7F)."""
    mapping: dict[str, int] = {}
    lead = 0x85
    trail = 0x40
    for ch in FR_CHARS:
        # Check if standard CP932 already has a glyph we shouldn't duplicate?
        # Keep explicit mapping for every French char so NFTR always renders crisp Latin glyphs!
        if trail == 0x7F:
            trail = 0x80
        if trail > 0xFC:
            lead += 1
            trail = 0x40
        mapping[ch] = (lead << 8) | trail
        trail += 1
    return mapping


def ensure_charmap(path: Path = CHARMAP_PATH) -> dict[str, int]:
    if path.exists():
        raw = json.loads(path.read_text(encoding="utf-8"))
        return {k: int(v, 16) for k, v in raw["char_to_code"].items()}
    mapping = build_default_charmap()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "encoding": "shift_jis_extended_0x85",
        "description": "Table d'encodage Shift-JIS étendue pour le français (plage inutilisée 0x8540..)",
        "lead_range": "0x85",
        "char_to_code": {k: f"0x{v:04X}" for k, v in mapping.items()},
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return mapping


CHAR_TO_CODE = ensure_charmap()
CODE_TO_CHAR = {v: k for k, v in CHAR_TO_CODE.items()}

# Control code regex: literal \n, \p, \r, \t, C format specifiers, or raw <XX> bytes
CONTROL_RE = re.compile(r"(\\[nprt]|%[+-]?\d*[sdcuoxX]|<0x[0-9A-Fa-f]{2}>)")


def extract_control_codes(text: str) -> list[str]:
    return CONTROL_RE.findall(text)


def decode_bytes(raw: bytes) -> str:
    """Decode SaGa 2 DS Shift-JIS + custom 0x85xx codes losslessly."""
    out: list[str] = []
    i = 0
    n = len(raw)
    while i < n:
        b = raw[i]
        # Custom 2-byte French character
        if b == 0x85 and i + 1 < n:
            code = (b << 8) | raw[i + 1]
            if code in CODE_TO_CHAR:
                out.append(CODE_TO_CHAR[code])
                i += 2
                continue
        # Standard ASCII (0x20..0x7E)
        if 0x20 <= b <= 0x7E:
            out.append(chr(b))
            i += 1
            continue
        # Half-width katakana (0xA1..0xDF)
        if 0xA1 <= b <= 0xDF:
            out.append(bytes([b]).decode("cp932"))
            i += 1
            continue
        # Standard Shift-JIS 2-byte sequence
        if ((0x81 <= b <= 0x9F) or (0xE0 <= b <= 0xFC)) and i + 1 < n:
            pair = raw[i : i + 2]
            try:
                out.append(pair.decode("cp932"))
                i += 2
                continue
            except UnicodeDecodeError:
                pass
        # Preserve raw control/unknown bytes explicitly so nothing is EVER lost
        out.append(f"<0x{b:02X}>")
        i += 1
    return "".join(out)


def encode_text(text: str) -> bytes:
    """Encode text back into SaGa 2 DS Shift-JIS + custom 0x85xx codes."""
    out = bytearray()
    i = 0
    n = len(text)
    while i < n:
        # Check explicit <0xXX> raw byte escape
        if text[i] == "<" and i + 6 <= n and text[i : i + 3] == "<0x" and text[i + 5] == ">":
            hex_part = text[i + 3 : i + 5]
            try:
                out.append(int(hex_part, 16))
                i += 6
                continue
            except ValueError:
                pass
        ch = text[i]
        # Prefer custom FR mapping for French accented & typographic chars
        if ch in CHAR_TO_CODE:
            code = CHAR_TO_CODE[ch]
            out.append((code >> 8) & 0xFF)
            out.append(code & 0xFF)
            i += 1
            continue
        # Standard ASCII
        if ord(ch) <= 0x7E:
            out.append(ord(ch))
            i += 1
            continue
        # Standard CP932
        try:
            out += ch.encode("cp932")
        except UnicodeEncodeError as exc:
            raise ValueError(f"Unencodable character {ch!r} (U+{ord(ch):04X}) in {text!r}") from exc
        i += 1
    return bytes(out)
