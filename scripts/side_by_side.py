#!/usr/bin/env python3
"""Compose a labeled before/after image from two screenshots.

    python3 scripts/side_by_side.py before.png after.png out.png [--title "Today"] [--notes "1. ..." "2. ..."]

Both images are scaled to the same height and placed on a neutral ground with BEFORE / AFTER labels.
Needs Pillow (pip install pillow).
"""
import argparse
from PIL import Image, ImageDraw, ImageFont


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", "Arial Bold.ttf" if bold else "Arial.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("before"); p.add_argument("after"); p.add_argument("out")
    p.add_argument("--title", default="")
    p.add_argument("--notes", nargs="*", default=[])
    p.add_argument("--height", type=int, default=844)
    a = p.parse_args()

    ims = []
    for path in (a.before, a.after):
        im = Image.open(path).convert("RGB")
        w = round(im.width * a.height / im.height)
        ims.append(im.resize((w, a.height), Image.LANCZOS))

    pad, gap, label_h = 48, 40, 44
    title_h = 64 if a.title else 0
    notes_w = 420 if a.notes else 0
    W = pad * 2 + ims[0].width + gap + ims[1].width + (gap + notes_w if notes_w else 0)
    H = pad * 2 + title_h + label_h + a.height
    canvas = Image.new("RGB", (W, H), (236, 236, 234))
    d = ImageDraw.Draw(canvas)

    y0 = pad
    if a.title:
        d.text((pad, y0), a.title, fill=(20, 20, 20), font=font(34, True))
        y0 += title_h
    x = pad
    for label, im in zip(("BEFORE", "AFTER"), ims):
        d.text((x, y0), label, fill=(110, 110, 110), font=font(18, True))
        canvas.paste(im, (x, y0 + label_h))
        x += im.width + gap
    if a.notes:
        ny = y0 + label_h
        for n in a.notes:
            d.multiline_text((x, ny), n, fill=(30, 30, 30), font=font(19), spacing=6)
            ny += 34 * (n.count("\n") + 1) + 14
    canvas.save(a.out, optimize=False)
    print(a.out, canvas.size)


if __name__ == "__main__":
    main()
