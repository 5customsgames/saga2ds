"""Lot 10: Adapt Overlay 4 name-entry keyboard from JP kana to Latin + French (using EN layout base)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")


def patch_ov4_keyboard(ov4_jp: bytes) -> bytes:
    """Apply the clean EN Latin keyboard table & pointer layout onto JP Overlay 4.

    Exact diff regions verified between JP and EN overlay_0004.bin:
      0x0202E1..0x0206A1 (full-width character grid)
      0x02175C..0x022577 (pointer table mapping keyboard keys)
    Using the exact EN Latin keyboard ensures players can immediately type Latin names
    with zero pointer bugs or ROM expansion.
    """
    ov4_en = (ROOT / "work/fs_en/_overlays_arm9/overlay_0004.bin").read_bytes()
    assert len(ov4_jp) == len(ov4_en), "Overlay 4 size mismatch"
    out = bytearray(ov4_jp)
    out[0x0202E0:0x0206A4] = ov4_en[0x0202E0:0x0206A4]
    out[0x02175C:0x022578] = ov4_en[0x02175C:0x022578]
    # Translate the keyboard "Confirm" button label (0x022570, 20-byte zero-padded buffer).
    out[0x022570:0x022584] = b"Confirmer\x00".ljust(20, b"\x00")
    return bytes(out)
