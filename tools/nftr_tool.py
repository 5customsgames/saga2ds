"""NFTR (RTFN v0x0101) parser, glyph compositor for French accents, and builder."""
from __future__ import annotations

import json
import struct
import sys
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
FS_JP = ROOT / "work/fs_jp/data/data/font"
FS_EN = ROOT / "work/fs_en/data/data/font"
FONTS_OUT = ROOT / "fonts"


@dataclass
class PamcBlock:
    c_first: int
    c_last: int
    map_type: int
    body_payload: bytes  # everything after <HHII header


@dataclass
class NftrFont:
    magic: bytes
    bom: int
    version: int
    header_size: int
    font_type: int
    height: int
    null_char_idx: int
    def_left: int
    def_glyph_w: int
    def_width: int
    def_enc: int
    cell_w: int
    cell_h: int
    cell_len: int
    baseline: int
    max_width: int
    bpp: int
    rotation: int
    glyphs: list[bytes]       # raw bytes, len == cell_len each
    widths: list[tuple[int, int, int]]  # (left, glyph_w, char_w)
    hdwc_unk: int
    pamcs: list[PamcBlock]
    plgc_pad_len: int = 0
    hdwc_pad_len: int = 0

    def char_map(self) -> dict[int, int]:
        cmap: dict[int, int] = {}
        for p in self.pamcs:
            if p.map_type == 0:
                g0 = struct.unpack_from("<H", p.body_payload, 0)[0]
                for c in range(p.c_first, p.c_last + 1):
                    cmap[c] = g0 + (c - p.c_first)
            elif p.map_type == 1:
                for i, c in enumerate(range(p.c_first, p.c_last + 1)):
                    gid = struct.unpack_from("<H", p.body_payload, i * 2)[0]
                    if gid != 0xFFFF:
                        cmap[c] = gid
            elif p.map_type == 2:
                cnt = struct.unpack_from("<H", p.body_payload, 0)[0]
                for i in range(cnt):
                    cc, gid = struct.unpack_from("<HH", p.body_payload, 2 + i * 4)
                    cmap[cc] = gid
        return cmap

    def decode_glyph(self, gid: int) -> list[list[int]]:
        gdata = self.glyphs[gid]
        bits: list[int] = []
        for byte in gdata:
            for sh in range(7, -1, -1):
                bits.append((byte >> sh) & 1)
        idx = 0
        grid: list[list[int]] = []
        for _ in range(self.cell_h):
            row: list[int] = []
            for _ in range(self.cell_w):
                val = 0
                for _ in range(self.bpp):
                    val = (val << 1) | bits[idx]
                    idx += 1
                row.append(val)
            grid.append(row)
        return grid

    def encode_glyph(self, grid: list[list[int]]) -> bytes:
        bits: list[int] = []
        mask = (1 << self.bpp) - 1
        for y in range(self.cell_h):
            for x in range(self.cell_w):
                v = max(0, min(mask, grid[y][x]))
                for sh in range(self.bpp - 1, -1, -1):
                    bits.append((v >> sh) & 1)
        total_bits = self.cell_len * 8
        if len(bits) < total_bits:
            bits.extend([0] * (total_bits - len(bits)))
        out = bytearray(self.cell_len)
        for i in range(self.cell_len):
            val = 0
            for b in range(8):
                val = (val << 1) | bits[i * 8 + b]
            out[i] = val
        return bytes(out)


def parse_nftr(data: bytes) -> NftrFont:
    magic, bom, ver, _fsize, hsize, nblocks = struct.unpack_from("<4sHHIHH", data, 0)
    assert magic == b"RTFN", f"Bad NFTR magic: {magic!r}"
    pos = hsize
    fnif_body = plgc_body = hdwc_body = b""
    pamcs: list[PamcBlock] = []
    for _ in range(nblocks):
        bmagic, bsize = struct.unpack_from("<4sI", data, pos)
        body = data[pos + 8 : pos + bsize]
        if bmagic == b"FNIF":
            fnif_body = body
        elif bmagic == b"PLGC":
            plgc_body = body
        elif bmagic == b"HDWC":
            hdwc_body = body
        elif bmagic == b"PAMC":
            c0, c1, mtype, _nxt = struct.unpack_from("<HHII", body, 0)
            pamcs.append(PamcBlock(c0, c1, mtype, body[12:]))
        pos += bsize

    ftype, height, null_idx, def_l, def_gw, def_w, def_enc = struct.unpack_from("<BBHBBBB", fnif_body, 0)
    cw, ch, clen, baseline, maxw, bpp, rot = struct.unpack_from("<BBHBBBB", plgc_body, 0)
    gblob = plgc_body[8:]
    nglyphs = len(gblob) // clen
    plgc_pad_len = len(gblob) % clen
    glyphs = [gblob[i * clen : (i + 1) * clen] for i in range(nglyphs)]

    first_g, last_g, hdwc_unk = struct.unpack_from("<HHI", hdwc_body, 0)
    count_w = last_g - first_g + 1
    widths = [struct.unpack_from("<bBB", hdwc_body, 8 + i * 3) for i in range(count_w)]
    hdwc_pad_len = len(hdwc_body) - (8 + count_w * 3)

    return NftrFont(
        magic=magic,
        bom=bom,
        version=ver,
        header_size=hsize,
        font_type=ftype,
        height=height,
        null_char_idx=null_idx,
        def_left=def_l,
        def_glyph_w=def_gw,
        def_width=def_w,
        def_enc=def_enc,
        cell_w=cw,
        cell_h=ch,
        cell_len=clen,
        baseline=baseline,
        max_width=maxw,
        bpp=bpp,
        rotation=rot,
        glyphs=glyphs,
        widths=widths,
        hdwc_unk=hdwc_unk,
        pamcs=pamcs,
        plgc_pad_len=plgc_pad_len,
        hdwc_pad_len=hdwc_pad_len,
    )


def pad4(b: bytes) -> bytes:
    rem = len(b) % 4
    return b + (b"\x00" * (4 - rem) if rem else b"")


def build_nftr(font: NftrFont) -> bytes:
    # Build PLGC
    plgc_data = bytearray(struct.pack("<BBHBBBB", font.cell_w, font.cell_h, font.cell_len, font.baseline, font.max_width, font.bpp, font.rotation))
    for g in font.glyphs:
        plgc_data += g
    plgc_block_body = pad4(bytes(plgc_data))
    plgc_block = b"PLGC" + struct.pack("<I", 8 + len(plgc_block_body)) + plgc_block_body

    # Build HDWC
    last_g = len(font.widths) - 1
    hdwc_data = bytearray(struct.pack("<HHI", 0, last_g, font.hdwc_unk))
    for l, gw, cw in font.widths:
        hdwc_data += struct.pack("<bBB", l, gw, cw)
    hdwc_block_body = pad4(bytes(hdwc_data))
    hdwc_block = b"HDWC" + struct.pack("<I", 8 + len(hdwc_block_body)) + hdwc_block_body

    # Compute exact offsets
    header_size = font.header_size  # 16
    fnif_size = 28
    plgc_pos = header_size + fnif_size
    hdwc_pos = plgc_pos + len(plgc_block)
    pamc_start = hdwc_pos + len(hdwc_block)

    # Build PAMC linked list
    pamc_blocks: list[bytes] = []
    cur_pos = pamc_start
    for i, p in enumerate(font.pamcs):
        body_len = 12 + len(p.body_payload)
        padded_len = (body_len + 3) & ~3
        blk_size = 8 + padded_len
        next_ptr = (cur_pos + blk_size + 8) if i + 1 < len(font.pamcs) else 0
        raw_body = struct.pack("<HHII", p.c_first, p.c_last, p.map_type, next_ptr) + p.body_payload
        raw_body += b"\x00" * (padded_len - len(raw_body))
        pamc_blocks.append(b"PAMC" + struct.pack("<I", blk_size) + raw_body)
        cur_pos += blk_size

    fnif_body = struct.pack(
        "<BBHBBBBIII",
        font.font_type,
        font.height,
        font.null_char_idx,
        font.def_left,
        font.def_glyph_w,
        font.def_width,
        font.def_enc,
        plgc_pos + 8,
        hdwc_pos + 8,
        pamc_start + 8,
    )
    fnif_block = b"FNIF" + struct.pack("<I", 8 + len(fnif_body)) + fnif_body

    total_blocks = 3 + len(pamc_blocks)
    all_blocks = fnif_block + plgc_block + hdwc_block + b"".join(pamc_blocks)
    total_size = header_size + len(all_blocks)
    hdr = struct.pack("<4sHHIHH", font.magic, font.bom, font.version, total_size, header_size, total_blocks)
    return hdr + all_blocks


# ---------------------------------------------------------------------------
# Crisp pixel-art diacritics & French character compositor
# ---------------------------------------------------------------------------

def empty_grid(w: int, h: int) -> list[list[int]]:
    return [[0] * w for _ in range(h)]


def bbox_x(grid: list[list[int]], fg_min: int = 1) -> tuple[int, int]:
    h, w = len(grid), len(grid[0])
    xs = [x for y in range(h) for x in range(w) if grid[y][x] >= fg_min]
    if not xs:
        return (0, 0)
    return min(xs), max(xs)


def bbox_y(grid: list[list[int]], fg_min: int = 1) -> tuple[int, int]:
    h, w = len(grid), len(grid[0])
    ys = [y for y in range(h) for x in range(w) if grid[y][x] >= fg_min]
    if not ys:
        return (0, 0)
    return min(ys), max(ys)


def stamp(dst: list[list[int]], pat: list[str], ox: int, oy: int, fg: int):
    h, w = len(dst), len(dst[0])
    for dy, row in enumerate(pat):
        y = oy + dy
        if 0 <= y < h:
            for dx, ch in enumerate(row):
                x = ox + dx
                if 0 <= x < w and ch == "#":
                    dst[y][x] = max(dst[y][x], fg)


def add_outline(grid: list[list[int]], fg_val: int, out_val: int):
    """For 2bpp outlined battle font (btl88): surround fg pixels with outline value."""
    h, w = len(grid), len(grid[0])
    out = [row[:] for row in grid]
    for y in range(h):
        for x in range(w):
            if grid[y][x] == fg_val:
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and out[ny][nx] == 0:
                        out[ny][nx] = out_val
    return out


def copy_shift(src: list[list[int]], dx: int, dy: int) -> list[list[int]]:
    h, w = len(src), len(src[0])
    dst = empty_grid(w, h)
    for y in range(h):
        for x in range(w):
            v = src[y][x]
            if v:
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w:
                    dst[ny][nx] = max(dst[ny][nx], v)
    return dst


def strip_outline(grid: list[list[int]], fg_val: int) -> list[list[int]]:
    return [[fg_val if c == fg_val else 0 for c in row] for row in grid]


# Diacritic patterns per font height/style
DIACRITICS_SMALL = {
    "acute": [" #", "# "],
    "grave": ["# ", " #"],
    "circ":  [" # ", "# #"],
    "diae":  ["# #"],
    "ced":   [" #", "# "],
}

DIACRITICS_LARGE = {
    "acute": ["  #", " # ", "#  "],
    "grave": ["#  ", " # ", "  #"],
    "circ":  ["  #  ", " # # ", "#   #"],
    "diae":  ["#   #", "#   #"],
    "ced":   [" # ", "  #", "## "],
}

DECOMPOSITION = {
    "à": ("a", "grave"), "â": ("a", "circ"), "ä": ("a", "diae"),
    "ç": ("c", "ced"),
    "é": ("e", "acute"), "è": ("e", "grave"), "ê": ("e", "circ"), "ë": ("e", "diae"),
    "î": ("i", "circ"), "ï": ("i", "diae"),
    "ô": ("o", "circ"), "ö": ("o", "diae"),
    "ù": ("u", "grave"), "û": ("u", "circ"), "ü": ("u", "diae"),
    "ÿ": ("y", "diae"),
    "À": ("A", "grave"), "Â": ("A", "circ"), "Ä": ("A", "diae"),
    "Ç": ("C", "ced"),
    "É": ("E", "acute"), "È": ("E", "grave"), "Ê": ("E", "circ"), "Ë": ("E", "diae"),
    "Î": ("I", "circ"), "Ï": ("I", "diae"),
    "Ô": ("O", "circ"), "Ö": ("O", "diae"),
    "Ù": ("U", "grave"), "Û": ("U", "circ"), "Ü": ("U", "diae"),
    "Ÿ": ("Y", "diae"),
}


def build_special_glyph(ch: str, font: NftrFont, cmap: dict[int, int], fg: int, is_outlined: bool) -> tuple[list[list[int]], int, int]:
    """Build French accented glyph + proportional (left, width) using base font glyphs."""
    w, h = font.cell_w, font.cell_h
    diac_map = DIACRITICS_LARGE if h >= 12 else DIACRITICS_SMALL
    fg_min = fg if is_outlined else 1

    def get_base(c: str) -> list[list[int]]:
        gid = cmap.get(ord(c), 0)
        g = font.decode_glyph(gid)
        return strip_outline(g, fg) if is_outlined else g

    if ch in DECOMPOSITION:
        base_c, mark = DECOMPOSITION[ch]
        g = get_base(base_c)
        # For dotted lowercase 'i', remove the top dot before placing circumflex/diaeresis
        if base_c == "i":
            min_y, max_y = bbox_y(g, fg_min)
            for y in range(min_y, min(min_y + 3, max_y)):
                row_on = sum(1 for v in g[y] if v > 0)
                if row_on <= 2 and y + 1 < h and sum(1 for v in g[y + 1] if v > 0) == 0:
                    for x in range(w):
                        g[y][x] = 0
            # Shift narrow 'i' right by 1px (2px in large font) so wide accents (î, ï) stay centered
            ix0, ix1 = bbox_x(g, fg_min)
            shift_i = 2 if (h >= 12 and ix0 == 0 and ix1 + 3 < w) else (1 if (ix0 == 0 and ix1 + 2 < w) else 0)
            if shift_i:
                g = copy_shift(g, shift_i, 0)
        # Same for narrow uppercase 'I' in large font
        if base_c == "I" and h >= 12:
            ix0, ix1 = bbox_x(g, fg_min)
            if ix0 <= 1 and ix1 + 2 < w:
                g = copy_shift(g, 1, 0)

        min_y, max_y = bbox_y(g, fg_min)
        pat = diac_map[mark]
        ph = len(pat)
        pw = len(pat[0])

        # Compute base center x
        x0, x1 = bbox_x(g, fg_min)
        cx = (x0 + x1) // 2

        if mark == "ced":
            # Shift slightly up if no bottom room (9px font)
            if max_y + ph >= h:
                g = copy_shift(g, 0, max( -1, h - 1 - (max_y + ph)))
                min_y, max_y = bbox_y(g, fg_min)
            oy = min(h - ph, max_y + 1)
            ox = max(0, min(w - pw, cx - pw // 2))
            stamp(g, pat, ox, oy, fg)
        else:
            # Ensure room above base letter
            needed_top = ph + (1 if h >= 12 else 0)
            if min_y < needed_top:
                shift_down = needed_top - min_y
                # Don't push past bottom edge
                max_shift = max(0, (h - 1) - max_y)
                g = copy_shift(g, 0, min(shift_down, max_shift))
                min_y, max_y = bbox_y(g, fg_min)
            oy = max(0, min_y - ph - (1 if (h >= 12 and min_y >= ph + 1) else 0))
            ox = max(0, min(w - pw, cx - pw // 2))
            stamp(g, pat, ox, oy, fg)

        if is_outlined:
            g = add_outline(g, fg, 1)
        bx0, bx1 = bbox_x(g, 1)
        return g, bx0, (bx1 - bx0 + 1)

    # Ligatures: æ, œ, Æ, Œ
    if ch in ("æ", "œ", "Æ", "Œ"):
        left_c, right_c = {"æ": ("a", "e"), "œ": ("o", "e"), "Æ": ("A", "E"), "Œ": ("O", "E")}[ch]
        gl = get_base(left_c)
        gr = get_base(right_c)
        lx0, lx1 = bbox_x(gl, fg_min)
        rx0, rx1 = bbox_x(gr, fg_min)
        # Overlap by 1px for natural ligature
        out = empty_grid(w, h)
        # Draw left shifted to x=0
        shift_l = -lx0
        shift_r = (lx1 - lx0) - rx0  # overlap 1px
        if (rx1 - rx0 + 1) + (lx1 - lx0) > w:
            shift_r = w - 1 - rx1
        for y in range(h):
            for x in range(w):
                if gl[y][x] and 0 <= x + shift_l < w:
                    out[y][x + shift_l] = max(out[y][x + shift_l], gl[y][x])
                if gr[y][x] and 0 <= x + shift_r < w:
                    out[y][x + shift_r] = max(out[y][x + shift_r], gr[y][x])
        if is_outlined:
            out = add_outline(out, fg, 1)
        bx0, bx1 = bbox_x(out, 1)
        return out, bx0, (bx1 - bx0 + 1)

    # Typography: « » ’ ‘ – — ° … €
    g = empty_grid(w, h)
    mid_y = h // 2
    if ch == "«":
        pat = [" #  #", "#  # ", " #  #", "#  # "] if h < 12 else ["  #   #", " #   # ", "#   #  ", " #   # ", "  #   #"]
        stamp(g, pat, 0, max(1, mid_y - len(pat) // 2), fg)
    elif ch == "»":
        pat = ["#  # ", " #  #", "#  # ", " #  #"] if h < 12 else ["#   #  ", " #   # ", "  #   #", " #   # ", "#   #  "]
        stamp(g, pat, 0, max(1, mid_y - len(pat) // 2), fg)
    elif ch == "’":
        pat = [" #", " #", "# "] if h >= 12 else ["#", "#"]
        stamp(g, pat, 0, 2 if h >= 12 else 1, fg)
    elif ch == "‘":
        pat = [" #", "# ", "# "] if h >= 12 else ["#", "#"]
        stamp(g, pat, 0, 2 if h >= 12 else 1, fg)
    elif ch == "–":
        pat = ["####"] if h < 12 else ["######"]
        stamp(g, pat, 0, mid_y + (1 if h >= 12 else 0), fg)
    elif ch == "—":
        pat = ["######"] if h < 12 else ["#########"]
        stamp(g, pat, 0, mid_y + (1 if h >= 12 else 0), fg)
    elif ch == "°":
        pat = [" # ", "# #", " # "]
        stamp(g, pat, 0, 2 if h >= 12 else 1, fg)
    elif ch == "…":
        pat = ["# # #"] if h < 12 else ["#  #  #"]
        stamp(g, pat, 0, h - (3 if h >= 12 else 2), fg)
    elif ch == "€":
        pat = ["  ###", " #   ", "#### ", " #   ", "  ###"] if h < 12 else [
            "  ####", " #    ", "######", " #    ", "######", " #    ", "  ####"
        ]
        stamp(g, pat, 0, max(1, h - len(pat) - 2), fg)

    if is_outlined:
        g = add_outline(g, fg, 1)
    bx0, bx1 = bbox_x(g, 1) if any(any(r) for r in g) else (0, 2)
    return g, bx0, (bx1 - bx0 + 1)


def add_french_glyphs(font: NftrFont, font_name: str) -> tuple[NftrFont, list[tuple[str, int, int]]]:
    cmap = font.char_map()
    is_outlined = font.bpp == 2
    fg = (1 << font.bpp) - 1 if font.bpp != 2 else 2

    # Check consecutive codes from fr_charmap.json
    mapping = codec.ensure_charmap()
    items = sorted(mapping.items(), key=lambda kv: kv[1])
    codes = [c for _, c in items]
    # Verify contiguous (skipping 0x7F wouldn't happen for <= 60 chars starting at 0x8540)
    assert codes == list(range(codes[0], codes[0] + len(codes))), "Expected contiguous 0x85xx range"

    first_new_gid = len(font.glyphs)
    added: list[tuple[str, int, int]] = []
    for ch, code in items:
        grid, bx0, bw = build_special_glyph(ch, font, cmap, fg, is_outlined)
        gid = len(font.glyphs)
        font.glyphs.append(font.encode_glyph(grid))
        # Shift left bearing by 0 and add 1px spacing for proportional rendering
        left = 0
        gw = max(1, bw + (1 if bx0 > 0 else 0))
        # Keep tight natural spacing matching EN font (+1px breathing room on wide Æ/Œ ligatures)
        extra = 1 if ch in ("Æ", "Œ") else 0
        char_w = min(font.cell_w, bx0 + bw + 1 + extra)
        if font_name == "btl88.NFTR":
            char_w = min(font.cell_w, bw + 1)
            gw = min(font.cell_w, bw + 1)
        font.widths.append((left, gw, char_w))
        added.append((ch, code, gid))

    # Insert new PAMC direct range BEFORE the final type=2 scan block
    new_pamc = PamcBlock(
        c_first=codes[0],
        c_last=codes[-1],
        map_type=0,
        body_payload=struct.pack("<H", first_new_gid),
    )
    font.pamcs.insert(-1, new_pamc)
    return font, added


def render_preview_png(font: NftrFont, added: list[tuple[str, int, int]], out_path: Path, scale: int = 4):
    cols = 16
    rows = (len(added) + cols - 1) // cols
    pad = 4
    cw, ch = font.cell_w, font.cell_h
    img = Image.new("RGB", (cols * (cw + pad) * scale, rows * (ch + pad + 4) * scale), (28, 30, 42))
    draw = ImageDraw.Draw(img)
    mx = (1 << font.bpp) - 1
    for i, (_ch, _code, gid) in enumerate(added):
        r, c = divmod(i, cols)
        ox = c * (cw + pad) * scale + pad
        oy = r * (ch + pad + 4) * scale + pad
        # cell box
        draw.rectangle([ox - 1, oy - 1, ox + cw * scale, oy + ch * scale], outline=(60, 65, 85), fill=(12, 14, 24))
        grid = font.decode_glyph(gid)
        for y in range(ch):
            for x in range(cw):
                v = grid[y][x]
                if v == 0:
                    continue
                if font.bpp == 2:
                    col = (80, 90, 120) if v == 1 else (255, 255, 255)
                else:
                    lum = int(255 * v / mx)
                    col = (lum, lum, lum)
                draw.rectangle([ox + x * scale, oy + y * scale, ox + (x + 1) * scale - 1, oy + (y + 1) * scale - 1], fill=col)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)


def main():
    FONTS_OUT.mkdir(parents=True, exist_ok=True)
    previews_dir = FONTS_OUT / "previews"
    previews_dir.mkdir(parents=True, exist_ok=True)

    # First verify lossless round-trip on JP fonts
    for name in ("iwa_min.NFTR", "system.NFTR", "btl88.NFTR"):
        jp_bytes = (FS_JP / name).read_bytes()
        parsed_jp = parse_nftr(jp_bytes)
        rebuilt_jp = build_nftr(parsed_jp)
        same = rebuilt_jp == jp_bytes
        print(f"Round-trip JP {name:12s}: exact={same} (orig={len(jp_bytes)}, rebuilt={len(rebuilt_jp)})")

        # Build French font starting from EN proportional ASCII base (cleaner Latin kerning)
        # Note: verify we document clearly in ROM_MAPPING.md!
        en_bytes = (FS_EN / name).read_bytes()
        font = parse_nftr(en_bytes)
        font, added = add_french_glyphs(font, name)
        out_bytes = build_nftr(font)
        # Re-parse check!
        reparsed = parse_nftr(out_bytes)
        cmap = reparsed.char_map()
        for ch, code, gid in added:
            assert cmap.get(code) == gid, f"CMAP check failed for {ch} (0x{code:X})"
        out_path = FONTS_OUT / name
        out_path.write_bytes(out_bytes)
        render_preview_png(reparsed, added, previews_dir / f"{Path(name).stem}_fr.png", scale=4)
        print(f"  -> Built {out_path.name}: {len(out_bytes)}B (+{len(out_bytes)-len(en_bytes)}B), {len(added)} FR glyphs added, verified reparse OK")


if __name__ == "__main__":
    main()
