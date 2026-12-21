"""Generate localized French title screen graphics: op_txt and op_logo (Nitro DS NCGR/NSCR)."""
from __future__ import annotations

import struct
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
JP_TITLE = ROOT / "work/fs_jp/data/data/0_title"
EN_TITLE = ROOT / "work/fs_en/data/data/0_title"
OUT_DIR = ROOT / "fonts/title_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"


def read_nclr(path: Path) -> list[tuple[int, int, int]]:
    d = path.read_bytes()
    pos = 16
    colors: list[tuple[int, int, int]] = []
    while pos < len(d):
        magic = d[pos : pos + 4]
        size = struct.unpack("<I", d[pos + 4 : pos + 8])[0]
        if magic == b"TTLP":
            pal_size = struct.unpack("<I", d[pos + 16 : pos + 20])[0]
            if pal_size == 0 or pal_size > size - 24:
                pal_size = size - 24
            raw = d[pos + 24 : pos + 24 + pal_size]
            for i in range(0, len(raw) - 1, 2):
                c = struct.unpack("<H", raw[i : i + 2])[0]
                colors.append(((c & 31) * 8, ((c >> 5) & 31) * 8, ((c >> 10) & 31) * 8))
        pos += size
    return colors


def build_ncgr(
    tile_bytes: bytes, bpp: int, tile_w: int = 32, min_tile_h: int = 0
) -> bytes:
  """Build a valid Nitro DS RGCN (NCGR) 4bpp or 8bpp file with RAHC + SOPC chunks."""
  tsize = 64 if bpp == 8 else 32
  ntiles = len(tile_bytes) // tsize
  assert len(tile_bytes) % tsize == 0
  tile_h = max(min_tile_h, (ntiles + tile_w - 1) // tile_w)
  target_ntiles = tile_w * tile_h
  if target_ntiles > ntiles:
    tile_bytes = tile_bytes + b"\x00" * ((target_ntiles - ntiles) * tsize)
  fmt = 4 if bpp == 8 else 3
  rahc_body = (
      struct.pack(
          "<HHIIIII",
          tile_h,
          tile_w,
          fmt,
          0,  # mapping mode
          0,  # tile flag
          len(tile_bytes),
          0x18,  # data offset relative to RAHC+8
      )
      + tile_bytes
  )
  rahc = b"RAHC" + struct.pack("<I", 8 + len(rahc_body)) + rahc_body
  sopc = b"SOPC" + struct.pack("<IIHH", 0x10, 0, tile_w, tile_h)
  total_size = 16 + len(rahc) + len(sopc)
  hdr = b"RGCN" + struct.pack("<HHIHH", 0xFEFF, 0x0101, total_size, 0x10, 2)
  return hdr + rahc + sopc


def build_nscr(
    entries: list[int],
    screen_w: int,
    screen_h: int,
    mode: int = 0,
    version: int = 0x0100,
) -> bytes:
  """Build a valid Nitro DS RCSN (NSCR) file with NRCS chunk (version 0x0100 matches JP/EN)."""
  raw = struct.pack(f"<{len(entries)}H", *entries)
  nrcs_body = struct.pack("<HHII", screen_w, screen_h, mode, len(raw)) + raw
  nrcs = b"NRCS" + struct.pack("<I", 8 + len(nrcs_body)) + nrcs_body
  total_size = 16 + len(nrcs)
  hdr = b"RCSN" + struct.pack("<HHIHH", 0xFEFF, version, total_size, 0x10, 1)
  return hdr + nrcs


def pack_tiles_linear(
    idx_img: list[list[int]], bpp: int, sw: int, sh: int
) -> tuple[bytes, list[int]]:
  """Pack tiles linearly in row-major order (exact match to JP button NCGR/NSCR layout)."""
  tw, th = sw // 8, sh // 8
  tiles: list[bytes] = []
  entries: list[int] = []
  for ty in range(th):
    for tx in range(tw):
      if bpp == 8:
        tb = bytearray(64)
        for y in range(8):
          for x in range(8):
            tb[y * 8 + x] = idx_img[ty * 8 + y][tx * 8 + x]
      else:
        tb = bytearray(32)
        for y in range(8):
          for x in range(0, 8, 2):
            c0 = idx_img[ty * 8 + y][tx * 8 + x] & 0xF
            c1 = idx_img[ty * 8 + y][tx * 8 + x + 1] & 0xF
            tb[y * 4 + x // 2] = c0 | (c1 << 4)
      entries.append(len(tiles))
      tiles.append(bytes(tb))
  return b"".join(tiles), entries


def pack_tiles_dedup(idx_img: list[list[int]], bpp: int, sw: int, sh: int) -> tuple[bytes, list[int]]:
    tw, th = sw // 8, sh // 8
    tile_map: dict[bytes, int] = {}
    unique_tiles: list[bytes] = []
    entries: list[int] = []
    for ty in range(th):
        for tx in range(tw):
            if bpp == 8:
                tb = bytearray(64)
                for y in range(8):
                    for x in range(8):
                        tb[y * 8 + x] = idx_img[ty * 8 + y][tx * 8 + x]
            else:
                tb = bytearray(32)
                for y in range(8):
                    for x in range(0, 8, 2):
                        c0 = idx_img[ty * 8 + y][tx * 8 + x] & 0xF
                        c1 = idx_img[ty * 8 + y][tx * 8 + x + 1] & 0xF
                        tb[y * 4 + x // 2] = c0 | (c1 << 4)
            key = bytes(tb)
            if key not in tile_map:
                tile_map[key] = len(unique_tiles)
                unique_tiles.append(key)
            entries.append(tile_map[key])
    return b"".join(unique_tiles), entries


def render_preview(idx_img: list[list[int]], pal: list[tuple[int, int, int]], out_path: Path) -> None:
    h, w = len(idx_img), len(idx_img[0])
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            ci = idx_img[y][x]
            px[x, y] = pal[ci] if ci < len(pal) else (0, 0, 0)
    img.save(out_path)


def build_op_txt() -> None:
    sw, sh = 256, 512
    pal = read_nclr(JP_TITLE / "op_txt.NCLR")
    # Render text onto separate L images for fill (alpha) and outline (alpha)
    fill_img = Image.new("L", (sw, sh), 0)
    out_img = Image.new("L", (sw, sh), 0)
    df = ImageDraw.Draw(fill_img)
    do = ImageDraw.Draw(out_img)
    font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 12)
    font_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 13)

    lines: list[tuple[int, str, ImageFont.FreeTypeFont]] = [
        (4, "…… Reliques ……", font_title),
        (54, "L’héritage laissé par", font),
        (72, "les Anciens Dieux créateurs…", font),
        (110, "Un symbole d’une", font),
        (128, "puissance prodigieuse…", font),
        (166, "Pour ces Reliques,", font),
        (184, "tant d’êtres s’affrontèrent…", font),
        (222, "Certains s’en emparèrent,", font),
        (240, "d’autres disparurent vaincus…", font),
        (282, "Et aujourd’hui…", font_title),
        (322, "Une nouvelle légende", font),
        (340, "est sur le point de commencer…", font),
    ]
    for y, text, f in lines:
        bb = df.textbbox((0, 0), text, font=f)
        tw = bb[2] - bb[0]
        x = (sw - tw) // 2
        df.text((x, y), text, fill=255, font=f)
        do.text((x, y), text, fill=255, font=f, stroke_width=1, stroke_fill=255)

    idx_img = [[0] * sw for _ in range(sh)]
    fpx = fill_img.load()
    opx = out_img.load()
    for y in range(sh):
        for x in range(sw):
            fv = fpx[x, y]
            ov = opx[x, y]
            if fv >= 220:
                idx_img[y][x] = 7
            elif fv >= 175:
                idx_img[y][x] = 6
            elif fv >= 130:
                idx_img[y][x] = 5
            elif fv >= 85:
                idx_img[y][x] = 4
            elif fv >= 45:
                idx_img[y][x] = 3
            elif ov >= 40:
                idx_img[y][x] = 1
            else:
                idx_img[y][x] = 0

    tile_bytes, entries = pack_tiles_dedup(idx_img, 4, sw, sh)
    ntiles = len(tile_bytes) // 32
    ncgr = build_ncgr(tile_bytes, 4, tile_w=32)
    nscr = build_nscr(entries, sw, sh, mode=0)
    (OUT_DIR / "op_txt.NCGR").write_bytes(ncgr)
    (OUT_DIR / "op_txt.NSCR").write_bytes(nscr)
    render_preview(idx_img, pal, PREVIEW_DIR / "op_txt_fr.png")
    print(f"op_txt FR built: {ntiles} unique tiles (NCGR={len(ncgr)}B, NSCR={len(nscr)}B)")


def build_op_logo() -> None:
    """Build French SaGa 2 / Légende des Reliques / GODDESS OF DESTINY logo (240x48, 8bpp)."""
    sw, sh = 240, 48
    pal = read_nclr(JP_TITLE / "op_logo.NCLR")

    # Render crisp RGBA logo matching original metallic red-orange/white/black aesthetic
    canvas = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    f_big = ImageFont.truetype(r"C:\Windows\Fonts\impact.ttf", 22)
    f_mid = ImageFont.truetype(r"C:\Windows\Fonts\trebucbd.ttf", 14)
    f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 9)

    def draw_gradient_text(y: int, text: str, font: ImageFont.FreeTypeFont, top_rgb, bot_rgb, stroke_w: int = 2):
        tmp = Image.new("L", (sw, sh), 0)
        dt = ImageDraw.Draw(tmp)
        bb = dt.textbbox((0, 0), text, font=font)
        tw = bb[2] - bb[0]
        x = (sw - tw) // 2 - bb[0]
        yy = y - bb[1]
        # Draw black outline on canvas first
        dc = ImageDraw.Draw(canvas)
        dc.text((x, yy), text, font=font, fill=(0, 0, 0, 255), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 255))
        # Draw thin white inner rim
        dc.text((x, yy), text, font=font, fill=(255, 255, 255, 255), stroke_width=1, stroke_fill=(255, 255, 255, 255))
        # Fill mask for gradient
        dt.text((x, yy), text, font=font, fill=255)
        tpx = tmp.load()
        cpx = canvas.load()
        gh = max(1, bb[3] - bb[1])
        for py in range(max(0, y), min(sh, y + gh + 1)):
            t = (py - y) / gh
            # Bright metallic highlight near top-middle
            if t < 0.45:
                k = t / 0.45
                r = int(top_rgb[0] * (1 - k) + 255 * k * 0.85)
                g = int(top_rgb[1] * (1 - k) + 185 * k * 0.85)
                b = int(top_rgb[2] * (1 - k) + 120 * k * 0.85)
            else:
                k = (t - 0.45) / 0.55
                r = int(215 * (1 - k) + bot_rgb[0] * k)
                g = int(45 * (1 - k) + bot_rgb[1] * k)
                b = int(20 * (1 - k) + bot_rgb[2] * k)
            r, g, b = min(255, r), min(255, g), min(255, b)
            for px in range(sw):
                if tpx[px, py] > 160:
                    cpx[px, py] = (r, g, b, 255)

    draw_gradient_text(1, "SaGa 2", f_big, (255, 110, 40), (110, 8, 8), stroke_w=2)
    draw_gradient_text(21, "La légende des reliques", f_mid, (255, 115, 50), (125, 10, 10), stroke_w=2)
    dc = ImageDraw.Draw(canvas)
    sub = "GODDESS OF DESTINY"
    bb = dc.textbbox((0, 0), sub, font=f_sub)
    sx = (sw - (bb[2] - bb[0])) // 2 - bb[0]
    sy = 37 - bb[1]
    dc.text((sx, sy), sub, font=f_sub, fill=(248, 248, 248, 255), stroke_width=1, stroke_fill=(0, 0, 0, 255))

    # Quantize to existing op_logo.NCLR palette (index 0 reserved for transparent!)
    # Precompute palette RGB (1..255)
    cpx = canvas.load()
    idx_img = [[0] * sw for _ in range(sh)]
    cache: dict[tuple[int, int, int], int] = {}
    for y in range(sh):
        for x in range(sw):
            r, g, b, a = cpx[x, y]
            if a < 128:
                idx_img[y][x] = 0
                continue
            key = (r, g, b)
            if key not in cache:
                best_i, best_d = 1, 10**9
                for i in range(1, len(pal)):
                    pr, pg, pb = pal[i]
                    d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
                    if d < best_d:
                        best_d = d
                        best_i = i
                cache[key] = best_i
            idx_img[y][x] = cache[key]

    tile_bytes, entries = pack_tiles_dedup(idx_img, 8, sw, sh)
    ntiles = len(tile_bytes) // 64
    ncgr = build_ncgr(tile_bytes, 8, tile_w=32, min_tile_h=5)
    nscr = build_nscr(entries, sw, sh, mode=1, version=0x0100)
    (OUT_DIR / "op_logo.NCGR").write_bytes(ncgr)
    (OUT_DIR / "op_logo.NSCR").write_bytes(nscr)
    render_preview(idx_img, pal, PREVIEW_DIR / "op_logo_fr.png")
    print(f"op_logo FR built: {ntiles} unique tiles (NCGR={len(ncgr)}B, NSCR={len(nscr)}B)")


def _render_button_row(
    idx_img: list[list[int]],
    sw: int,
    y_offset: int,
    text: str,
    font: ImageFont.FreeTypeFont,
    idx_outline: int,
    idx_aa_dark: int,
    idx_aa_light: int,
    idx_fill: int,
) -> None:
    """Render one 16px-tall title menu button label using the exact op_newgame.NCLR indices."""
    fill_img = Image.new("L", (sw, 16), 0)
    out_img = Image.new("L", (sw, 16), 0)
    df = ImageDraw.Draw(fill_img)
    do = ImageDraw.Draw(out_img)
    bb = df.textbbox((0, 0), text, font=font)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    x = max(1, (sw - tw) // 2 - bb[0])
    y = max(1, (16 - th) // 2 - bb[1])
    do.text((x, y), text, font=font, fill=255, stroke_width=1, stroke_fill=255)
    df.text((x, y), text, font=font, fill=255)
    fpx = fill_img.load()
    opx = out_img.load()
    for py in range(16):
        for px in range(sw):
            fv = fpx[px, py]
            ov = opx[px, py]
            if fv >= 190:
                idx_img[y_offset + py][px] = idx_fill
            elif fv >= 115:
                idx_img[y_offset + py][px] = idx_aa_light
            elif fv >= 50:
                idx_img[y_offset + py][px] = idx_aa_dark
            elif ov >= 40:
                idx_img[y_offset + py][px] = idx_outline


def build_title_buttons() -> None:
    """Build French title menu buttons matching exact JP NCGR/NSCR sizes and op_newgame.NCLR."""
    pal = read_nclr(JP_TITLE / "op_newgame.NCLR")
    font = ImageFont.truetype(r"C:\Windows\Fonts\trebucbd.ttf", 12)
    font_plus = ImageFont.truetype(r"C:\Windows\Fonts\trebucbd.ttf", 12)

    specs = [
        ("op_newgame", 72, 16, "Nouveau", False, font),
        ("op_newgame2", 80, 32, "Nouveau+", True, font_plus),
        ("op_loadgame", 72, 16, "Charger", False, font),
        ("op_dictionary", 72, 16, "Lexique", False, font),
    ]
    for base, sw, sh, label, two_state, f in specs:
        idx_img = [[0] * sw for _ in range(sh)]
        # Top row: white selected state (indices 1, 2, 3, 4)
        _render_button_row(idx_img, sw, 0, label, f, 1, 2, 3, 4)
        if two_state:
            # Bottom row: gray unselected state (indices 5, 6, 6, 7)
            _render_button_row(idx_img, sw, 16, label, f, 5, 6, 6, 7)
        tile_bytes, entries = pack_tiles_linear(idx_img, 4, sw, sh)
        ncgr = build_ncgr(tile_bytes, 4, tile_w=sw // 8, min_tile_h=sh // 8)
        nscr = build_nscr(entries, sw, sh, mode=0, version=0x0100)
        (OUT_DIR / f"{base}.NCGR").write_bytes(ncgr)
        (OUT_DIR / f"{base}.NSCR").write_bytes(nscr)
        render_preview(idx_img, pal, PREVIEW_DIR / f"{base}_fr.png")
        print(f"{base} FR built: {sw}x{sh} (NCGR={len(ncgr)}B, NSCR={len(nscr)}B)")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    build_op_txt()
    build_op_logo()
    build_title_buttons()


if __name__ == "__main__":
    main()
