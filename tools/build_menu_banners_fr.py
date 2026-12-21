"""Generate localized French menu banners (data/menu/bg1/w_help5 and w_ttl00..47)."""
from __future__ import annotations

import struct
from pathlib import Path

import ndspy.rom
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
OUT_DIR = ROOT / "fonts/menu_bg1_fr"
PREVIEW_DIR = ROOT / "work/gfx_diff"

# Exact French translations for all 44 data/menu/bg1/w_ttlXX banners (JP/EN baked English graphics).
W_TTL_FR: dict[str, str] = {
    "w_ttl00": "Menu",
    "w_ttl02": "Objets",
    "w_ttl03": "Équip.",
    "w_ttl04": "Formation",
    "w_ttl05": "Journal",
    "w_ttl06": "Quête princ.",
    "w_ttl07": "Quête sec.",
    "w_ttl11": "Options",
    "w_ttl12": "Téléport.",
    "w_ttl13": "Auberge",
    "w_ttl14": "Boutique",
    "w_ttl15": "Trésors",
    "w_ttl16": "Comp. carte",
    "w_ttl17": "Fil du destin",
    "w_ttl18": "Dico viandes",
    "w_ttl19": "Mémo",
    "w_ttl20": "Couleur menu",
    "w_ttl21": "Contours 3D",
    "w_ttl22": "Vitesse texte",
    "w_ttl23": "Audio",
    "w_ttl24": "Curseur",
    "w_ttl25": "Barre PV",
    "w_ttl26": "Touches",
    "w_ttl27": "Commande",
    "w_ttl28": "Ordre fixe",
    "w_ttl29": "Combat",
    "w_ttl30": "Résultat",
    "w_ttl31": "Cible",
    "w_ttl32": "Acheter",
    "w_ttl33": "Vendre",
    "w_ttl34": "Création perso",
    "w_ttl35": "Sauvegarder",
    "w_ttl36": "Charger",
    "w_ttl37": "Stock objets",
    "w_ttl38": "Tutoriel",
    "w_ttl39": "Colisée",
    "w_ttl40": "Bout. Moires",
    "w_ttl41": "Prêteur",
    "w_ttl42": "Options",
    "w_ttl43": "Boussole",
    "w_ttl44": "Compétences",
    "w_ttl45": "Objets clés",
    "w_ttl46": "Juke-box",
    "w_ttl47": "Cadeau",
}

# Crisp 5px-tall pixel font (matching original w_ttl & w_help5 aesthetic).
FONT_5PX: dict[str, list[str]] = {
    " ": ["00", "00", "00", "00", "00"],
    "-": ["000", "000", "111", "000", "000"],
    ".": ["0", "0", "0", "0", "1"],
    "3": ["111", "001", "011", "001", "111"],
    "A": ["0110", "1001", "1111", "1001", "1001"],
    "B": ["1110", "1001", "1110", "1001", "1110"],
    "C": ["0111", "1000", "1000", "1000", "0111"],
    "D": ["1110", "1001", "1001", "1001", "1110"],
    "E": ["1111", "1000", "1110", "1000", "1111"],
    "F": ["1111", "1000", "1110", "1000", "1000"],
    "G": ["0111", "1000", "1011", "1001", "0111"],
    "H": ["1001", "1001", "1111", "1001", "1001"],
    "I": ["111", "010", "010", "010", "111"],
    "J": ["0011", "0001", "0001", "1001", "0110"],
    "K": ["1001", "1010", "1100", "1010", "1001"],
    "L": ["1000", "1000", "1000", "1000", "1111"],
    "M": ["10001", "11011", "10101", "10001", "10001"],
    "N": ["1001", "1101", "1011", "1001", "1001"],
    "O": ["0110", "1001", "1001", "1001", "0110"],
    "P": ["1110", "1001", "1110", "1000", "1000"],
    "Q": ["0110", "1001", "1001", "1010", "0101"],
    "R": ["1110", "1001", "1110", "1010", "1001"],
    "S": ["0111", "1000", "0110", "0001", "1110"],
    "T": ["11111", "00100", "00100", "00100", "00100"],
    "U": ["1001", "1001", "1001", "1001", "0110"],
    "V": ["1001", "1001", "1001", "0110", "0110"],
    "W": ["10001", "10001", "10101", "11011", "10001"],
    "X": ["1001", "0110", "0110", "0110", "1001"],
    "Y": ["1001", "0110", "0110", "0110", "0110"],
    "Z": ["1111", "0010", "0100", "1000", "1111"],
    "a": ["000", "011", "101", "101", "0111"],
    "b": ["100", "110", "101", "101", "110"],
    "c": ["000", "011", "100", "100", "011"],
    "d": ["001", "011", "101", "101", "011"],
    "e": ["000", "0110", "1111", "1000", "0111"],
    "f": ["011", "010", "111", "010", "010"],
    "g": ["011", "101", "011", "001", "110"],
    "h": ["100", "110", "101", "101", "101"],
    "i": ["1", "0", "1", "1", "1"],
    "j": ["01", "00", "01", "01", "10"],
    "k": ["100", "101", "110", "101", "101"],
    "l": ["10", "10", "10", "10", "01"],
    "m": ["00000", "11010", "10101", "10101", "10001"],
    "n": ["000", "110", "101", "101", "101"],
    "o": ["000", "010", "101", "101", "010"],
    "p": ["000", "110", "101", "110", "100"],
    "q": ["000", "011", "101", "011", "001"],
    "r": ["000", "101", "110", "100", "100"],
    "s": ["000", "011", "110", "011", "110"],
    "t": ["010", "111", "010", "010", "011"],
    "u": ["000", "101", "101", "101", "011"],
    "v": ["000", "101", "101", "101", "010"],
    "w": ["00000", "10001", "10101", "10101", "01010"],
    "x": ["000", "101", "010", "010", "101"],
    "y": ["000", "101", "101", "011", "110"],
    "z": ["000", "111", "010", "100", "111"],
}
# Normalize widths per row
FONT_5PX["a"] = ["0000", "0110", "1010", "1010", "0111"]

# Accent overlays: (base_char, accent_type)
ACCENT_MAP: dict[str, tuple[str, str]] = {
    "é": ("e", "acute"),
    "è": ("e", "grave"),
    "ê": ("e", "circ"),
    "ë": ("e", "uml"),
    "à": ("a", "grave"),
    "â": ("a", "circ"),
    "ç": ("c", "ced"),
    "î": ("i", "circ"),
    "ï": ("i", "uml"),
    "ô": ("o", "circ"),
    "ù": ("u", "grave"),
    "û": ("u", "circ"),
    "É": ("E", "acute"),
    "È": ("E", "grave"),
    "Ê": ("E", "circ"),
    "À": ("A", "grave"),
    "Ç": ("C", "ced"),
}

# Crisp 6px-tall capital AIDE matching original w_help5 HELP style exactly.
HELP_AIDE_6PX = [
    " 111  111 1111  111111",
    "1   1  1  1   1 1     ",
    "11111  1  1   1 11111 ",
    "1   1  1  1   1 1     ",
    "1   1  1  1   1 1     ",
    "1   1 111 1111  111111",
]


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


def decode_indices(ncgr_d: bytes, nscr_d: bytes) -> tuple[list[list[int]], int, int]:
    h, w, fmt, mapm, flag, dlen, doff = struct.unpack("<HHIIIII", ncgr_d[24:48])
    tiles = ncgr_d[24 + doff : 24 + doff + dlen]
    sw, sh, mode, sdlen = struct.unpack("<HHII", nscr_d[24:36])
    entries = struct.unpack(f"<{sdlen // 2}H", nscr_d[36 : 36 + sdlen])
    tw, th = sw // 8, sh // 8
    img = [[0] * sw for _ in range(sh)]
    for ty in range(th):
        for tx in range(tw):
            e = entries[ty * tw + tx]
            tidx = e & 0x3FF
            hflip = (e >> 10) & 1
            vflip = (e >> 11) & 1
            tb = tiles[tidx * 32 : (tidx + 1) * 32]
            for y in range(8):
                for x in range(8):
                    sx = 7 - x if hflip else x
                    sy = 7 - y if vflip else y
                    b = tb[sy * 4 + sx // 2]
                    img[ty * 8 + y][tx * 8 + x] = (b & 0xF) if (sx % 2 == 0) else (b >> 4)
    return img, sw, sh


def pack_4bpp_dedup(img: list[list[int]], sw: int, sh: int) -> tuple[bytes, bytes]:
    tw, th = sw // 8, sh // 8
    tile_map: dict[bytes, int] = {}
    tiles: list[bytes] = []
    entries: list[int] = []
    for ty in range(th):
        for tx in range(tw):
            tb = bytearray(32)
            for y in range(8):
                for x in range(0, 8, 2):
                    c0 = img[ty * 8 + y][tx * 8 + x] & 0xF
                    c1 = img[ty * 8 + y][tx * 8 + x + 1] & 0xF
                    tb[y * 4 + x // 2] = c0 | (c1 << 4)
            key = bytes(tb)
            if key not in tile_map:
                tile_map[key] = len(tiles)
                tiles.append(key)
            entries.append(tile_map[key])

    tile_bytes = b"".join(tiles)
    ntiles = len(tiles)
    tile_w = ntiles
    tile_h = 1
    rahc_body = (
        struct.pack("<HHIIIII", tile_h, tile_w, 3, 0, 0, len(tile_bytes), 0x18)
        + tile_bytes
    )
    rahc = b"RAHC" + struct.pack("<I", 8 + len(rahc_body)) + rahc_body
    sopc = b"SOPC" + struct.pack("<IIHH", 0x10, 0, tile_w, tile_h)
    ncgr = b"RGCN" + struct.pack("<HHIHH", 0xFEFF, 0x0101, 16 + len(rahc) + len(sopc), 0x10, 2) + rahc + sopc

    raw = struct.pack(f"<{len(entries)}H", *entries)
    nrcs_body = struct.pack("<HHII", sw, sh, 0, len(raw)) + raw
    nrcs = b"NRCS" + struct.pack("<I", 8 + len(nrcs_body)) + nrcs_body
    nscr = b"RCSN" + struct.pack("<HHIHH", 0xFEFF, 0x0100, 16 + len(nrcs), 0x10, 1) + nrcs
    return ncgr, nscr


def render_5px_text(text: str) -> list[tuple[int, int]]:
    """Return list of (x, y) foreground pixels for text in a 0..6 vertical band."""
    pixels: list[tuple[int, int]] = []
    cx = 0
    for ch in text:
        acc = None
        base = ch
        if ch in ACCENT_MAP:
            base, acc = ACCENT_MAP[ch]
        glyph = FONT_5PX.get(base, FONT_5PX.get(base.upper(), FONT_5PX[" "]))
        gw = len(glyph[0])
        y_base = 1 if base.islower() or acc not in ("acute", "grave", "circ", "uml") else 2
        if base.isupper() and acc in ("acute", "grave", "circ"):
            y_base = 2
        for ry, row in enumerate(glyph):
            yy = min(6, y_base + ry)
            for rx, bit in enumerate(row):
                if bit == "1":
                    pixels.append((cx + rx, yy))
        if acc == "acute":
            mid = max(1, gw // 2)
            ay = 0 if base.isupper() else 1
            pixels.append((cx + mid, ay))
        elif acc == "grave":
            mid = max(0, gw // 2 - 1)
            ay = 0 if base.isupper() else 1
            pixels.append((cx + mid, ay))
        elif acc == "circ":
            mid = gw // 2
            pixels.append((cx + mid, 0))
            if gw >= 3:
                pixels.append((cx + max(0, mid - 1), 1 if not base.isupper() else 1))
        elif acc == "ced":
            pixels.append((cx + gw // 2, 6))
        cx += gw + 1
    return pixels


def render_preview(img: list[list[int]], pal: list[tuple[int, int, int]]) -> Image.Image:
    h, w = len(img), len(img[0])
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            ci = img[y][x]
            px[x, y] = pal[ci] if ci < len(pal) else (255, 0, 255)
    return im


def build_w_help5(rom: ndspy.rom.NintendoDSRom, pal: list[tuple[int, int, int]]) -> None:
    img, sw, sh = decode_indices(
        rom.getFileByName("data/menu/bg1/w_help5.NCGR"),
        rom.getFileByName("data/menu/bg1/w_help5.NSCR"),
    )
    # Clear old "HELP" region (x=8..38, y=0..7) to background index 3
    for y in range(8):
        for x in range(8, 39):
            img[y][x] = 3

    # Draw crisp "AIDE" centered in x=8..38, y=1..6 with 1px outline (index 1) and fill (index 12)
    fg: set[tuple[int, int]] = set()
    ox = 12
    for ry, row in enumerate(HELP_AIDE_6PX):
        for rx, ch in enumerate(row):
            if ch == "1":
                fg.add((ox + rx, 1 + ry))
    for x, y in fg:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                nx, ny = x + dx, y + dy
                if 0 <= nx < 39 and 0 <= ny < 8 and (nx, ny) not in fg:
                    img[ny][nx] = 1
    for x, y in fg:
        img[y][x] = 12

    ncgr, nscr = pack_4bpp_dedup(img, sw, sh)
    (OUT_DIR / "w_help5.NCGR").write_bytes(ncgr)
    (OUT_DIR / "w_help5.NSCR").write_bytes(nscr)
    render_preview(img, pal).save(PREVIEW_DIR / "w_help5_fr.png")
    print(f"w_help5 FR built: NCGR={len(ncgr)}B, NSCR={len(nscr)}B")


def build_w_ttl_all(rom: ndspy.rom.NintendoDSRom, pal: list[tuple[int, int, int]]) -> None:
    def walk(folder, prefix=""):
        for f in folder.files:
            yield prefix + f
        for name, sub in folder.folders:
            yield from walk(sub, prefix + name + "/")

    all_files = {p.lower(): p for p in walk(rom.filenames)}
    previews: list[tuple[str, Image.Image]] = []
    for base, label in sorted(W_TTL_FR.items()):
        gp = all_files[f"data/menu/bg1/{base}.ncgr"]
        sp = all_files[f"data/menu/bg1/{base}.nscr"]
        img, sw, sh = decode_indices(rom.getFileByName(gp), rom.getFileByName(sp))

        # Clear existing text pixels (12=fill, 13=outline) inside the flat center strip
        for y in range(sh):
            for x in range(72, 184):
                if img[y][x] in (12, 13):
                    img[y][x] = 3

        raw_px = render_5px_text(label)
        tw = max((x for x, _ in raw_px), default=0) + 1
        ox = (sw - tw) // 2
        fg = {(ox + x, y) for x, y in raw_px if 0 <= ox + x < sw and 0 <= y < sh}
        # 1px outline (index 13) then fill (index 12)
        for x, y in fg:
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < sw and 0 <= ny < sh and (nx, ny) not in fg:
                        if img[ny][nx] == 3:
                            img[ny][nx] = 13
        for x, y in fg:
            img[y][x] = 12

        ncgr, nscr = pack_4bpp_dedup(img, sw, sh)
        (OUT_DIR / f"{base}.NCGR").write_bytes(ncgr)
        (OUT_DIR / f"{base}.NSCR").write_bytes(nscr)
        previews.append((base, render_preview(img, pal)))

    # Save contact sheet
    cols = 2
    cell_w, cell_h = 320, 20
    nrows = (len(previews) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, nrows * cell_h), (25, 25, 35))
    dr = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(previews):
        cx = (idx % cols) * cell_w
        cy = (idx // cols) * cell_h
        dr.text((cx + 2, cy + 4), label, fill=(255, 220, 120))
        sheet.paste(im, (cx + 55, cy + 3))
    sheet.save(PREVIEW_DIR / "w_ttl_sheet_fr.png")
    print(f"w_ttl FR built: {len(previews)} banners -> w_ttl_sheet_fr.png")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(ROOT / "work/roms/saga2_jp.nds"))
    pal = read_nclr(rom.getFileByName("data/menu/bg1/w_ttl00.NCLR"))
    build_w_help5(rom, pal)
    build_w_ttl_all(rom, pal)


if __name__ == "__main__":
    main()
