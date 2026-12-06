"""Generate ImageView's application icon (src/app.ico).

Style matches the file-type icons (tools/make_filetype_icons.py): a rounded
gradient tile holding a small stack of photo cards in the format colours,
with the same mountain-and-sun picture on the front card.

Usage:  python tools/make_app_icon.py [preview_dir]
Requires Pillow.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "app.ico"
DOCS = ROOT / "docs" / "images"

# 20/40/96/128 are left out: Windows scales them from the next size up,
# and dropping them keeps the exe noticeably smaller.
SIZES = [16, 24, 32, 48, 64, 256]
S = 4  # supersampling
N = 256 * S

TILE_TOP = (106, 90, 224)     # violet
TILE_BOTTOM = (27, 169, 225)  # cyan (PNG blue)
PINK = "#D81B60"   # GIF
ORANGE = "#F39200" # SVG
GREEN = "#3DB54A"  # JPEG
DGREEN = "#1B7A3E" # WEBP


def u(v):
    return int(round(v * S))


def rgba(h, a=255):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (a,)


def gradient(size, c0, c1):
    """Diagonal gradient, top-left c0 to bottom-right c1."""
    w, h = size
    g = Image.new("RGBA", (256, 256))
    px = g.load()
    for y in range(256):
        for x in range(256):
            t = (x + y) / 510
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)) + (255,)
    return g.resize((w, h), Image.BICUBIC)


def rounded_mask(box, r):
    m = Image.new("L", (N, N), 0)
    ImageDraw.Draw(m).rounded_rectangle([u(v) for v in box], radius=u(r), fill=255)
    return m


def shadow_of(mask, alpha, blur, dy):
    sh = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    sh.putalpha(mask.point(lambda a: a * alpha // 255))
    sh = sh.filter(ImageFilter.GaussianBlur(u(blur)))
    out = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, u(dy)))
    return out


def photo_card(box, small):
    """White card with a landscape picture, on its own full-size layer."""
    x0, y0, x1, y1 = box
    layer = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([u(x0), u(y0), u(x1), u(y1)], radius=u(16 if not small else 12),
                        fill=(255, 255, 255, 255))

    pad = 12 if not small else 14
    px0, py0, px1, py1 = x0 + pad, y0 + pad, x1 - pad, y1 - pad
    w, h = px1 - px0, py1 - py0
    pic = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pic)
    # sky
    sky = gradient((u(w), u(h)), (190, 232, 255), (120, 200, 250))
    pic.paste(sky, (u(px0), u(py0)))
    # sun
    if not small:
        cx, cy, r = px0 + w * 0.72, py0 + h * 0.30, w * 0.11
        pd.ellipse([u(cx - r), u(cy - r), u(cx + r), u(cy + r)], fill=rgba(ORANGE))
    # mountains
    base = py1 + 2
    pd.polygon([(u(px0 - 4), u(base)), (u(px0 + w * 0.36), u(py0 + h * 0.34)),
                (u(px0 + w * 0.72), u(base))], fill=rgba(GREEN))
    pd.polygon([(u(px0 + w * 0.40), u(base)), (u(px0 + w * 0.68), u(py0 + h * 0.52)),
                (u(px1 + 4), u(base))], fill=rgba(DGREEN))
    m = rounded_mask((px0, py0, px1, py1), 9 if not small else 7)
    clipped = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    clipped.paste(pic, (0, 0), m)
    layer.alpha_composite(clipped)
    return layer


def tinted_card(box, colour, angle):
    x0, y0, x1, y1 = box
    layer = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle([u(x0), u(y0), u(x1), u(y1)], radius=u(16),
                                            fill=rgba(colour))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return layer.rotate(angle, resample=Image.BICUBIC, center=(u(cx), u(cy)))


def render(small):
    canvas = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    tile = (14, 14, 242, 242) if not small else (4, 4, 252, 252)
    tile_mask = rounded_mask(tile, 56 if not small else 52)

    if not small:
        canvas.alpha_composite(shadow_of(tile_mask, 80, 6, 4))

    bg = gradient((N, N), TILE_TOP, TILE_BOTTOM)
    # soft glossy highlight in the upper-left
    hl = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse([u(-60), u(-120), u(220), u(130)], fill=(255, 255, 255, 46))
    hl = hl.filter(ImageFilter.GaussianBlur(u(24)))
    bg.alpha_composite(hl)
    tile_img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    tile_img.paste(bg, (0, 0), tile_mask)
    canvas.alpha_composite(tile_img)

    if small:
        front = (40, 56, 216, 200)
    else:
        front = (58, 78, 206, 196)
        # back cards peeking out, in format colours
        for box, colour, angle in [((66, 70, 202, 182), PINK, 14),
                                   ((62, 72, 206, 186), ORANGE, -9)]:
            card = tinted_card(box, colour, angle)
            canvas.alpha_composite(shadow_of(card.getchannel("A"), 60, 5, 3))
            canvas.alpha_composite(card)

    card = photo_card(front, small)
    canvas.alpha_composite(shadow_of(card.getchannel("A"), 90 if not small else 60, 6, 4))
    canvas.alpha_composite(card)
    return canvas.resize((256, 256), Image.LANCZOS)


def main(preview_dir=None):
    big, small = render(False), render(True)
    frames = [(small if s <= 24 else big).resize((s, s), Image.LANCZOS) for s in SIZES]
    frames[-1].save(OUT, format="ICO", sizes=[(s, s) for s in SIZES], append_images=frames[:-1])
    print("wrote", OUT)
    DOCS.mkdir(parents=True, exist_ok=True)
    big.save(DOCS / "icon.png", optimize=True)
    print("wrote", DOCS / "icon.png")
    if preview_dir:
        big.save(Path(preview_dir) / "app.png")
        small.save(Path(preview_dir) / "app_small.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
