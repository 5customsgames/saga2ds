"""Generate localized French full-screen title logos: data/bgd/0009 and data/bgd/0010."""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/bgd_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"


def read_nclr(d: bytes) -> list[tuple[int, int, int]]:
    pos = 16
    pal: list[tuple[int, int, int]] = []
    while pos < len(d):
        m = d[pos : pos + 4]
        sz = struct.unpack("<I", d[pos + 4 : pos + 8])[0]
        if m == b"TTLP":
            ps = struct.unpack("<I", d[pos + 16 : pos + 20])[0]
            if ps == 0 or ps > sz - 24:
                ps = sz - 24
            raw = d[pos + 24 : pos + 24 + ps]
            for i in range(0, len(raw) - 1, 2):
                c = struct.unpack("<H", raw[i : i + 2])[0]
                pal.append(((c & 31) * 8, ((c >> 5) & 31) * 8, ((c >> 10) & 31) * 8))
        pos += sz
    return pal


def quantize_to_pal(img: Image.Image, pal: list[tuple[int, int, int]]) -> list[list[int]]:
    w, h = img.size
    px = img.load()
    cache: dict[tuple[int, int, int], int] = {}
    idx = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y][:3]
            key = (r >> 2, g >> 2, b >> 2)
            if key not in cache:
                best_i, best_d = 0, 10**9
                for i, (pr, pg, pb) in enumerate(pal):
                    d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
                    if d < best_d:
                        best_d = d
                        best_i = i
                cache[key] = best_i
            idx[y][x] = cache[key]
    return idx


def pack_8bpp_full(idx: list[list[int]], sw: int = 256, sh: int = 192) -> tuple[bytes, bytes]:
    tw, th = sw // 8, sh // 8
    tiles = bytearray(tw * th * 64)
    entries = list(range(tw * th))
    for ty in range(th):
        for tx in range(tw):
            ti = ty * tw + tx
            base = ti * 64
            for y in range(8):
                for x in range(8):
                    tiles[base + y * 8 + x] = idx[ty * 8 + y][tx * 8 + x] & 0xFF
    rahc_body = struct.pack("<HHIIIII", th, tw, 4, 0, 0, len(tiles), 0x18) + bytes(tiles)
    rahc = b"RAHC" + struct.pack("<I", 8 + len(rahc_body)) + rahc_body
    sopc = b"SOPC" + struct.pack("<IIHH", 0x10, 0, tw, th)
    ncgr = b"RGCN" + struct.pack("<HHIHH", 0xFEFF, 0x0101, 16 + len(rahc) + len(sopc), 0x10, 2) + rahc + sopc
    raw = struct.pack(f"<{len(entries)}H", *entries)
    nrcs_body = struct.pack("<HHII", sw, sh, 0, len(raw)) + raw
    nrcs = b"NRCS" + struct.pack("<I", 8 + len(nrcs_body)) + nrcs_body
    nscr = b"RCSN" + struct.pack("<HHIHH", 0xFEFF, 0x0100, 16 + len(nrcs), 0x10, 1) + nrcs
    return ncgr, nscr


def render_preview(idx: list[list[int]], pal: list[tuple[int, int, int]], out_path: Path) -> None:
    h, w = len(idx), len(idx[0])
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            ci = idx[y][x]
            px[x, y] = pal[ci] if ci < len(pal) else (0, 0, 0)
    im.save(out_path)


def build_0009(rom_jp: ndspy.rom.NintendoDSRom) -> None:
    """Glowing white/blue title flash (256x192, 8bpp)."""
    sw, sh = 256, 192
    pal = read_nclr(rom_jp.getFileByName("data/bgd/0009.NCLR"))
    f_big = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 38)
    f_mid = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 21)

    mask = Image.new("L", (sw, sh), 0)
    dm = ImageDraw.Draw(mask)
    for y, text, f in [(52, "SaGa 2", f_big), (100, "La légende des reliques", f_mid)]:
        bb = dm.textbbox((0, 0), text, font=f)
        x = (sw - (bb[2] - bb[0])) // 2 - bb[0]
        yy = y - bb[1]
        dm.text((x, yy), text, font=f, fill=255)

    glow_wide = mask.filter(ImageFilter.GaussianBlur(10))
    glow_tight = mask.filter(ImageFilter.GaussianBlur(3.5))
    img = Image.new("RGB", (sw, sh), (0, 0, 0))
    px = img.load()
    mp, gwp, gtp = mask.load(), glow_wide.load(), glow_tight.load()
    for y in range(sh):
        for x in range(sw):
            gw = gwp[x, y] / 255.0
            gt = gtp[x, y] / 255.0
            m = mp[x, y] / 255.0
            r = int(min(255, gw * 25 + gt * 110 + m * 255))
            g = int(min(255, gw * 95 + gt * 195 + m * 255))
            b = int(min(255, gw * 225 + gt * 255 + m * 255))
            px[x, y] = (r, g, b)

    idx = quantize_to_pal(img, pal)
    ncgr, nscr = pack_8bpp_full(idx, sw, sh)
    (OUT_DIR / "0009.NCGR").write_bytes(ncgr)
    (OUT_DIR / "0009.NSCR").write_bytes(nscr)
    render_preview(idx, pal, PREVIEW_DIR / "bgd_0009_fr.png")
    print(f"bgd/0009 FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B")


def _clean_sky_from_jp(jp_path: Path) -> Image.Image:
    """Load JP 0010 background and smoothly reconstruct the starry sky behind the logo zone."""
    bg = Image.open(jp_path).convert("RGB")
    px = bg.load()
    w, h = bg.size
    # Replace horizontal JP logo band (y=68..128) with a smooth vertical gradient from clean rows
    # blending smoothly into the left/right edges so clouds stay intact.
    top_y, bot_y = 64, 132
    for x in range(w):
        # Smooth feather horizontally so the far edges keep the original clouds
        edge = 1.0
        if x < 18:
            edge = x / 18.0
        elif x > w - 18:
            edge = (w - 1 - x) / 18.0
        tr, tg, tb = px[x, top_y]
        br, bgc, bb = px[x, bot_y]
        for y in range(top_y + 1, bot_y):
            t = (y - top_y) / (bot_y - top_y)
            ir = tr * (1 - t) + br * t
            ig = tg * (1 - t) + bgc * t
            ib = tb * (1 - t) + bb * t
            or_, og, ob = px[x, y]
            px[x, y] = (
                int(or_ * (1 - edge) + ir * edge),
                int(og * (1 - edge) + ig * edge),
                int(ob * (1 - edge) + ib * edge),
            )
    # Smooth out vertical streaks inside the reconstructed band
    blurred = bg.filter(ImageFilter.GaussianBlur(8))
    bpx = blurred.load()
    for y in range(top_y - 4, bot_y + 4):
        for x in range(w):
            # Keep original far edges sharp
            if x < 18 or x > w - 18:
                continue
            wy = 1.0
            if y < top_y + 6:
                wy = max(0.0, (y - (top_y - 4)) / 10.0)
            elif y > bot_y - 6:
                wy = max(0.0, ((bot_y + 4) - y) / 10.0)
            r0, g0, b0 = px[x, y]
            r1, g1, b1 = bpx[x, y]
            px[x, y] = (
                int(r0 * (1 - wy) + r1 * wy),
                int(g0 * (1 - wy) + g1 * wy),
                int(b0 * (1 - wy) + b1 * wy),
            )
    return bg


def build_0010(rom_jp: ndspy.rom.NintendoDSRom) -> None:
    """Main full-screen title logo (256x192, 8bpp)."""
    sw, sh = 256, 192
    pal = read_nclr(rom_jp.getFileByName("data/bgd/0010.NCLR"))
    # First save clean sky base from JP 0010
    bg = _clean_sky_from_jp(PREVIEW_DIR / "bgd_0010_jp.png").convert("RGBA")

    f_big = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 40)
    f_mid = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
    f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 13)

    overlay = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    do = ImageDraw.Draw(overlay)

    def draw_metallic(y: int, text: str, font: ImageFont.FreeTypeFont, stroke_w: int = 3) -> None:
        tmp = Image.new("L", (sw, sh), 0)
        dt = ImageDraw.Draw(tmp)
        bb = dt.textbbox((0, 0), text, font=font)
        tw = bb[2] - bb[0]
        gh = max(1, bb[3] - bb[1])
        x = (sw - tw) // 2 - bb[0]
        yy = y - bb[1]
        # Outer black rim
        do.text((x, yy), text, font=font, fill=(0, 0, 0, 255), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 255))
        # Crisp white inner rim
        do.text((x, yy), text, font=font, fill=(255, 255, 255, 255), stroke_width=max(1, stroke_w - 2), stroke_fill=(255, 255, 255, 255))
        dt.text((x, yy), text, font=font, fill=255)
        tpx = tmp.load()
        opx = overlay.load()
        for py in range(max(0, y - 2), min(sh, y + gh + 2)):
            t = max(0.0, min(1.0, (py - y) / gh))
            if t < 0.45:
                k = t / 0.45
                r = int(255 * (1 - k) + 250 * k)
                g = int(135 * (1 - k) + 80 * k)
                b = int(75 * (1 - k) + 45 * k)
            else:
                k = (t - 0.45) / 0.55
                r = int(195 * (1 - k) + 95 * k)
                g = int(30 * (1 - k) + 8 * k)
                b = int(15 * (1 - k) + 8 * k)
            for px in range(sw):
                if tpx[px, py] > 150:
                    opx[px, py] = (r, g, b, 255)

    draw_metallic(54, "SaGa 2", f_big, stroke_w=3)
    draw_metallic(99, "La légende des reliques", f_mid, stroke_w=3)
    sub = "GODDESS OF DESTINY"
    bb = do.textbbox((0, 0), sub, font=f_sub)
    sx = (sw - (bb[2] - bb[0])) // 2 - bb[0]
    sy = 123 - bb[1]
    do.text((sx, sy), sub, font=f_sub, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))

    comp = Image.alpha_composite(bg, overlay).convert("RGB")
    idx = quantize_to_pal(comp, pal)
    ncgr, nscr = pack_8bpp_full(idx, sw, sh)
    (OUT_DIR / "0010.NCGR").write_bytes(ncgr)
    (OUT_DIR / "0010.NSCR").write_bytes(nscr)
    render_preview(idx, pal, PREVIEW_DIR / "bgd_0010_fr.png")
    print(f"bgd/0010 FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    rom_jp = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    build_0009(rom_jp)
    build_0010(rom_jp)


if __name__ == "__main__":
    main()
