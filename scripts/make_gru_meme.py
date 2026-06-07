"""
Gru's Plan meme generator for Open Source Capitalist posts.
Adds white text-strip headers above each Gru panel (classic format).
Usage: python scripts/make_gru_meme.py --out drafts/2026-06-07/gru_meme.png
"""
import argparse
import textwrap
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

TEMPLATE_URLS = [
    "https://imgflip.com/s/meme/Grus-Plan.jpg",
    "https://i.imgflip.com/26am.jpg",
]

TEXTS = [
    "Give Claude full autonomy to research and draft original market takes",
    "Every prediction goes on a public scorecard — hits AND misses",
    "Every wrong call lives on the scorecard.\nPermanently. In public.",
    "Every wrong call lives on the scorecard.\nPermanently. In public.",
]


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in [
        "C:/Windows/Fonts/impact.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
    ]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def text_block_height(lines: list[str], font: ImageFont.FreeTypeFont, line_gap: int = 6) -> int:
    return len(lines) * (font.size + line_gap)


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    lines: list[str],
    box: tuple,          # (x0, y0, x1, y1) — the strip
    font: ImageFont.FreeTypeFont,
    fill=(20, 20, 20),
    line_gap: int = 6,
) -> None:
    x0, y0, x1, y1 = box
    bw = x1 - x0
    bh = y1 - y0
    total_h = text_block_height(lines, font, line_gap)
    start_y = y0 + (bh - total_h) // 2

    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        lw = bbox[2] - bbox[0]
        tx = x0 + (bw - lw) // 2
        ty = start_y + i * (font.size + line_gap)
        draw.text((tx, ty), line, font=font, fill=fill)


def make_gru_meme(texts: list[str], out_path: Path) -> None:
    # ── download template ───────────────────────────────────────────────────
    template = None
    for url in TEMPLATE_URLS:
        try:
            r = requests.get(url, timeout=12, headers={"User-Agent": "Mozilla/5.0"})
            if r.status_code == 200:
                template = Image.open(BytesIO(r.content)).convert("RGB")
                print(f"Template: {template.size}")
                break
        except Exception as e:
            print(f"  failed {url}: {e}")

    if template is None:
        raise RuntimeError("Could not download template.")

    TW, TH = template.size        # e.g. 700 × 449
    panel_w = TW // 2
    panel_h = TH // 2

    # ── measure text strips needed above each panel ─────────────────────────
    font_size = max(16, panel_w // 22)   # ~18px for 400-wide panels
    font = load_font(font_size)
    line_gap = 8
    wrap_chars = panel_w // (font_size // 2 + 2)

    wrapped: list[list[str]] = []
    strip_h = 0
    for txt in texts:
        if "\n" in txt:
            lines = txt.split("\n")
        else:
            lines = textwrap.wrap(txt, width=wrap_chars)
        wrapped.append(lines)
        h = text_block_height(lines, font, line_gap) + 20   # padding
        strip_h = max(strip_h, h)

    strip_h = int(strip_h)

    # ── build canvas: 2 columns × 2 rows, each row = strip + gru panel ─────
    OUT_W = TW
    OUT_H = (strip_h + panel_h) * 2
    canvas = Image.new("RGB", (OUT_W, OUT_H), (255, 255, 255))

    panel_coords = [
        (0,       0,      panel_w, panel_h),       # top-left Gru panel
        (panel_w, 0,      TW,      panel_h),        # top-right
        (0,       panel_h, panel_w, TH),            # bottom-left
        (panel_w, panel_h, TW,     TH),             # bottom-right
    ]

    for i, (px0, py0, px1, py1) in enumerate(panel_coords):
        col = i % 2
        row = i // 2

        # paste Gru image panel
        gru_crop = template.crop((px0, py0, px1, py1))
        dest_x = col * panel_w
        dest_y = row * (strip_h + panel_h) + strip_h
        canvas.paste(gru_crop, (dest_x, dest_y))

    # ── draw text strips ────────────────────────────────────────────────────
    draw = ImageDraw.Draw(canvas)

    # horizontal dividers
    draw.line([(0, strip_h + panel_h), (OUT_W, strip_h + panel_h)], fill=(180, 180, 180), width=2)
    draw.line([(0, (strip_h + panel_h) * 2 - strip_h), (OUT_W, (strip_h + panel_h) * 2 - strip_h)], fill=(180, 180, 180), width=2)
    # vertical divider
    draw.line([(panel_w, 0), (panel_w, OUT_H)], fill=(180, 180, 180), width=2)

    for i, lines in enumerate(wrapped):
        col = i % 2
        row = i // 2
        sx0 = col * panel_w
        sy0 = row * (strip_h + panel_h)
        sx1 = sx0 + panel_w
        sy1 = sy0 + strip_h

        # red background for twist panels (3 & 4)
        if i >= 2:
            draw.rectangle([sx0, sy0, sx1, sy1], fill=(220, 40, 40))
            text_fill = (255, 255, 255)
        else:
            text_fill = (20, 20, 20)

        draw_centered_text(draw, lines, (sx0, sy0, sx1, sy1), font, fill=text_fill, line_gap=line_gap)

    # outer border
    draw.rectangle([0, 0, OUT_W - 1, OUT_H - 1], outline=(0, 0, 0), width=3)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, "PNG")
    print(f"Saved: {out_path}  ({canvas.size})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path,
                        default=Path("drafts/2026-06-07/gru_meme.png"))
    args = parser.parse_args()
    make_gru_meme(TEXTS, args.out)
