"""Generate ImageView's per-format file-type icons (src/icons/*.ico).

Style: white document with a coloured folded corner, a coloured picture
badge in the middle and a coloured label band with the format name.

Usage:  python tools/make_filetype_icons.py
Requires Pillow. Uses Segoe UI Bold from C:/Windows/Fonts.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "icons"
DOCS = ROOT / "docs" / "images"
FONT = "C:/Windows/Fonts/segoeuib.ttf"

# name, label, colour, badge kind
FORMATS = [
    ("jpeg", "JPEG", "#3DB54A", "photo"),
    ("png",  "PNG",  "#1BA9E1", "photo"),
    ("gif",  "GIF",  "#D81B60", "play"),
    ("bmp",  "BMP",  "#6A3FA0", "photo"),
    ("tiff", "TIFF", "#C62828", "photo"),
    ("webp", "WEBP", "#1B7A3E", "photo"),
    ("svg",  "SVG",  "#F39200", "vector"),
    ("heic", "HEIC", "#00897B", "photo"),
    ("avif", "AVIF", "#3949AB", "photo"),
    ("qoi",  "QOI",  "#795548", "photo"),
    ("hdr",  "HDR",  "#263238", "photo"),
    ("ico",  "ICO",  "#607D8B", "photo"),
]

# 20/40/96/128 are left out: Windows scales them from the next size up,
# and dropping them keeps the exe noticeably smaller.
SIZES = [16, 24, 32, 48, 64, 256]
S = 4  # supersampling factor; drawing is done on a 256*S canvas


def shade(hex_colour, f):
    c = tuple(int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))
    return tuple(max(0, min(255, int(v * f))) for v in c) + (255,)


def rgba(hex_colour):
    return shade(hex_colour, 1.0)


def u(v):
    return int(round(v * S))


def page_mask(x0, y0, x1, y1, r, fold):
    """Document outline: rounded rect with the top-right corner cut off."""
    m = Image.new("L", (u(256), u(256)), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([u(x0), u(y0), u(x1), u(y1)], radius=u(r), fill=255)
    d.polygon([(u(x1 - fold), u(y0) - 1), (u(x1) + 1, u(y0) - 1),
               (u(x1) + 1, u(y0 + fold))], fill=0)
    return m


def draw_photo(d, box, colour, small):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rounded_rectangle([u(x0), u(y0), u(x1), u(y1)], radius=u(w * 0.14), fill=rgba(colour))
    white = (255, 255, 255, 255)
    # sun
    if not small:
        cx, cy, r = x0 + w * 0.70, y0 + h * 0.30, w * 0.09
        d.ellipse([u(cx - r), u(cy - r), u(cx + r), u(cy + r)], fill=white)
    # mountains
    base = y0 + h * 0.82
    d.polygon([(u(x0 + w * 0.12), u(base)), (u(x0 + w * 0.40), u(y0 + h * 0.36)),
               (u(x0 + w * 0.66), u(base))], fill=white)
    d.polygon([(u(x0 + w * 0.46), u(base)), (u(x0 + w * 0.66), u(y0 + h * 0.52)),
               (u(x0 + w * 0.88), u(base))], fill=white)


def draw_play(d, box, colour, small):
    draw_photo(d, box, colour, True)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy, r = x0 + w * 0.5, y0 + h * 0.55, min(w, h) * (0.30 if small else 0.24)
    d.ellipse([u(cx - r), u(cy - r), u(cx + r), u(cy + r)], fill=rgba(colour),
              outline=(255, 255, 255, 255), width=u(max(1.5, r * 0.16)))
    t = r * 0.5
    d.polygon([(u(cx - t * 0.7), u(cy - t)), (u(cx - t * 0.7), u(cy + t)),
               (u(cx + t), u(cy))], fill=(255, 255, 255, 255))


def draw_vector(d, box, colour, small):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c = rgba(colour)
    lw = u(max(2.0, w * (0.07 if small else 0.045)))
    # quadratic bezier from bottom-left over the top to bottom-right
    p0, p1, p2 = (x0 + w * 0.08, y0 + h * 0.85), (x0 + w * 0.5, y0 - h * 0.25), (x0 + w * 0.92, y0 + h * 0.85)
    pts = []
    for i in range(41):
        t = i / 40
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((u(x), u(y)))
    d.line(pts, fill=c, width=lw, joint="curve")
    if small:
        return
    # handles and nodes
    top = (x0 + w * 0.5, y0 + h * 0.30)
    d.line([(u(x0 + w * 0.18), u(top[1])), (u(x0 + w * 0.82), u(top[1]))], fill=c, width=u(2))
    for (nx, ny), s in [(p0, 0.075), (p2, 0.075), (top, 0.075),
                        ((x0 + w * 0.18, top[1]), 0.05), ((x0 + w * 0.82, top[1]), 0.05)]:
        r = w * s
        d.rectangle([u(nx - r), u(ny - r), u(nx + r), u(ny + r)], fill=(255, 255, 255, 255),
                    outline=c, width=u(2))
    # pen nib in the middle
    nx, ny = top[0], y0 + h * 0.62
    d.polygon([(u(nx), u(ny + h * 0.30)), (u(nx - w * 0.12), u(ny - h * 0.02)),
               (u(nx), u(ny - h * 0.16)), (u(nx + w * 0.12), u(ny - h * 0.02))], fill=c)
    d.ellipse([u(nx - w * 0.025), u(ny + h * 0.02), u(nx + w * 0.025), u(ny + h * 0.07)],
              fill=(255, 255, 255, 255))


BADGES = {"photo": draw_photo, "play": draw_play, "vector": draw_vector}


def render(label, colour, kind, small):
    """Render the 256x256 master (small=True: simplified glyph for <=24px)."""
    canvas = Image.new("RGBA", (u(256), u(256)), (0, 0, 0, 0))
    x0, y0, x1, y1 = (38, 8, 218, 248) if not small else (28, 4, 228, 252)
    r, fold = (20, 58) if not small else (16, 72)

    mask = page_mask(x0, y0, x1, y1, r, fold)

    # soft drop shadow so the white page reads on white Explorer backgrounds
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow.putalpha(mask.point(lambda a: a * 70 // 255))
    shadow = shadow.filter(ImageFilter.GaussianBlur(u(5)))
    canvas.alpha_composite(shadow, (0, u(4)))

    page = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(page)
    pd.rectangle([0, 0, u(256), u(256)], fill=(252, 252, 252, 255))

    band_top = y1 - (64 if not small else 92)
    pd.rectangle([0, u(band_top), u(256), u(256)], fill=rgba(colour))

    if not small:
        badge = (x0 + 34, y0 + 66, x1 - 34, band_top - 18)
    else:
        badge = (x0 + 30, y0 + 40, x1 - 30, band_top - 18)
    BADGES[kind](pd, badge, colour, small)

    if not small:
        font_size = 52
        while True:
            font = ImageFont.truetype(FONT, u(font_size))
            l, t, rr, b = pd.textbbox((0, 0), label, font=font)
            if rr - l <= u((x1 - x0) - 34) or font_size <= 20:
                break
            font_size -= 2
        cx, cy = (x0 + x1) / 2, (band_top + y1) / 2
        pd.text((u(cx), u(cy)), label, font=font, fill=(255, 255, 255, 255), anchor="mm")

    page.putalpha(mask)
    canvas.alpha_composite(page)

    # folded corner
    fd = ImageDraw.Draw(canvas)
    fd.polygon([(u(x1 - fold), u(y0)), (u(x1), u(y0 + fold)), (u(x1 - fold), u(y0 + fold))],
               fill=shade(colour, 0.80))
    return canvas.resize((256, 256), Image.LANCZOS)


def main(preview_dir=None):
    OUT.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    cell = 96
    strip = Image.new("RGBA", (cell * len(FORMATS), cell), (0, 0, 0, 0))
    for i, (name, label, colour, kind) in enumerate(FORMATS):
        strip.alpha_composite(render(label, colour, kind, small=False).resize((cell, cell), Image.LANCZOS),
                              (i * cell, 0))
    strip.save(DOCS / "filetype-icons.png", optimize=True)
    print("wrote", DOCS / "filetype-icons.png")

    for name, label, colour, kind in FORMATS:
        big = render(label, colour, kind, small=False)
        small = render(label, colour, kind, small=True)
        frames = []
        for s in SIZES:
            src = small if s <= 24 else big
            frames.append(src.resize((s, s), Image.LANCZOS))
        path = OUT / f"{name}.ico"
        frames[-1].save(path, format="ICO", sizes=[(s, s) for s in SIZES],
                        append_images=frames[:-1])
        print("wrote", path)
        if preview_dir:
            big.save(Path(preview_dir) / f"{name}.png")
            small.resize((24, 24), Image.LANCZOS).save(Path(preview_dir) / f"{name}_24.png")


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
