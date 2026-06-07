"""
Generate a Gru's Plan-style 4-panel meme for Open Source Capitalist posts.
Usage: python scripts/make_meme.py --out drafts/2026-06-07/meme_scorecard.png

Falls back to a clean text-panel layout (no external image assets needed).
"""
import argparse
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


# ── palette ────────────────────────────────────────────────────────────────
BG         = (255, 255, 255)   # white panels
PANEL_BG   = (30,  30,  30)   # dark panels (top strip)
TEXT_LIGHT = (255, 255, 255)
TEXT_DARK  = (20,  20,  20)
ACCENT     = (220, 50,  50)   # red for "twist" panels
BORDER     = (0,   0,   0)
LABEL_BG   = (245, 245, 245)


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/Arial Bold.ttf" if bold else "C:/Windows/Fonts/Arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_panel(
    draw: ImageDraw.ImageDraw,
    x: int, y: int, w: int, h: int,
    step_text: str,
    body_text: str,
    twist: bool = False,
) -> None:
    bg = ACCENT if twist else PANEL_BG
    draw.rectangle([x, y, x + w, y + h], fill=bg, outline=BORDER, width=3)

    # step label strip at top
    strip_h = 34
    draw.rectangle([x, y, x + w, y + strip_h], fill=(255, 255, 255, 0))
    step_font = load_font(16, bold=True)
    draw.text((x + 10, y + 8), step_text, font=step_font, fill=TEXT_LIGHT if twist else (180, 180, 180))

    # body text, word-wrapped
    body_font = load_font(22, bold=True)
    wrapped = textwrap.fill(body_text, width=22)
    lines = wrapped.split("\n")
    total_h = len(lines) * 30
    start_y = y + (h - total_h) // 2 + 10
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=body_font)
        lw = bbox[2] - bbox[0]
        draw.text((x + (w - lw) // 2, start_y + i * 30), line, font=body_font, fill=TEXT_LIGHT)


def make_meme(
    panels: list[dict],
    out_path: Path,
    title: str = "",
    cols: int = 2,
) -> None:
    pw, ph = 480, 320          # panel dimensions
    pad = 6
    cols = min(cols, len(panels))
    rows = (len(panels) + cols - 1) // cols
    W = cols * pw + (cols + 1) * pad
    H = rows * ph + (rows + 1) * pad + (60 if title else 0)

    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # optional title bar
    ty = 0
    if title:
        draw.rectangle([0, 0, W, 54], fill=PANEL_BG)
        tf = load_font(20, bold=True)
        bbox = draw.textbbox((0, 0), title, font=tf)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) // 2, 15), title, font=tf, fill=TEXT_LIGHT)
        ty = 54

    for i, panel in enumerate(panels):
        col = i % cols
        row = i // cols
        x = pad + col * (pw + pad)
        y = ty + pad + row * (ph + pad)
        draw_panel(
            draw, x, y, pw, ph,
            step_text=panel.get("step", f"Step {i+1}"),
            body_text=panel["text"],
            twist=panel.get("twist", False),
        )

    # outer border
    draw.rectangle([0, 0, W - 1, H - 1], outline=BORDER, width=4)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG")
    print(f"Saved: {out_path}")


# ── meme definitions ────────────────────────────────────────────────────────
MEMES = {
    "scorecard": {
        "title": "The Open Source Capitalist Setup  (Gru's Plan)",
        "panels": [
            {
                "step": "Step 1",
                "text": "Give Claude full autonomy to research and draft original market takes",
            },
            {
                "step": "Step 2",
                "text": "Every prediction goes on a public scorecard — hits AND misses",
            },
            {
                "step": "Step 3",
                "text": "Every wrong call lives on the scorecard. Permanently. In public.",
                "twist": True,
            },
            {
                "step": "Step 3",   # same label = the joke
                "text": "Every wrong call lives on the scorecard. Permanently. In public.",
                "twist": True,
            },
        ],
    },
    "approval": {
        "title": "The Approval Gate  (Gru's Plan)",
        "panels": [
            {
                "step": "Step 1",
                "text": "Claude researches, drafts a take, council stress-tests it",
            },
            {
                "step": "Step 2",
                "text": "Post is queued for human approval. One click to ship.",
            },
            {
                "step": "Step 3",
                "text": "I read it and decide it needs more nuance",
                "twist": True,
            },
            {
                "step": "Step 3",
                "text": "I read it and decide it needs more nuance",
                "twist": True,
            },
        ],
    },
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--meme", default="scorecard", choices=list(MEMES.keys()))
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    cfg = MEMES[args.meme]
    out = args.out or Path(f"drafts/2026-06-07/meme_{args.meme}.png")
    make_meme(cfg["panels"], out, title=cfg["title"])
