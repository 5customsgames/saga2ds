"""Automated regression tests for SaGa 2 DS codec, binary formats, and NFTR fonts."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
sys.path.insert(0, str(ROOT / "tools"))

import codec
import formats
import nftr_tool

FS_JP = ROOT / "work/fs_jp/data"


class TestCodec(unittest.TestCase):
    def test_french_chars_roundtrip(self):
        sample = "àâäæçéèêëîïôöœùûüÿÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸ«»’‘–—°…€"
        enc = codec.encode_text(sample)
        dec = codec.decode_bytes(enc)
        self.assertEqual(dec, sample)
        self.assertEqual(len(enc), len(sample) * 2)  # every FR char is 2 bytes 0x85xx

    def test_mixed_ascii_controls_and_jp_vars(self):
        sample = "Hé, (主人公名) !\\nVoici %d Reliques « sacrées » !\\p"
        enc = codec.encode_text(sample)
        dec = codec.decode_bytes(enc)
        self.assertEqual(dec, sample)
        self.assertIn("%d", codec.extract_control_codes(dec))
        self.assertIn("\\n", codec.extract_control_codes(dec))
        self.assertIn("\\p", codec.extract_control_codes(dec))

    def test_raw_byte_escape_roundtrip(self):
        raw = bytes([0x01, 0x05, 0x41, 0x85, 0x40, 0xFF])
        dec = codec.decode_bytes(raw)
        self.assertEqual(codec.encode_text(dec), raw)


class TestBinaryFormats(unittest.TestCase):
    def test_dmst_roundtrip_all(self):
        for p in sorted((FS_JP / "data/msg").glob("*.mst")):
            b = p.read_bytes()
            self.assertEqual(formats.build_dmst(formats.parse_dmst(b)), b, p.name)

    def test_msb_roundtrip_all(self):
        for p in sorted((FS_JP / "data/msg").glob("*.msb")):
            b = p.read_bytes()
            self.assertEqual(formats.build_msb(formats.parse_msb(b)), b, p.name)

    def test_dngc_roundtrip_all(self):
        for p in sorted((FS_JP / "data").rglob("*.bin")):
            b = p.read_bytes()
            if b[:4] == b"DNGC":
                self.assertEqual(formats.build_dngc(formats.parse_dngc(b)), b, p.name)

    def test_dcpb_roundtrip_all(self):
        for p in sorted((FS_JP / "data").rglob("*.scripb")):
            b = p.read_bytes()
            self.assertEqual(formats.build_dcpb(formats.parse_dcpb(b)), b, p.name)

    def test_bin_tables_roundtrip(self):
        for rel, pref, field in (
            ("data/sound/sound_musicbox.bin", 4, 64),
            ("data/chara/meatdic_race.bin", 4, 16),
        ):
            b = (FS_JP / rel).read_bytes()
            self.assertEqual(formats.build_bin_table(formats.parse_bin_table(b, pref, field)), b, rel)


class TestNftrFonts(unittest.TestCase):
    def test_jp_nftr_exact_roundtrip(self):
        for name in ("iwa_min.NFTR", "system.NFTR", "btl88.NFTR"):
            b = (FS_JP / "data/font" / name).read_bytes()
            self.assertEqual(nftr_tool.build_nftr(nftr_tool.parse_nftr(b)), b, name)

    def test_fr_fonts_cover_all_charmap(self):
        mapping = codec.ensure_charmap()
        for name in ("iwa_min.NFTR", "system.NFTR", "btl88.NFTR"):
            fp = ROOT / "fonts" / name
            self.assertTrue(fp.exists(), f"Missing {fp}")
            cmap = nftr_tool.parse_nftr(fp.read_bytes()).char_map()
            for ch, code in mapping.items():
                self.assertIn(code, cmap, f"Missing {ch!r} (0x{code:04X}) in {name}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
