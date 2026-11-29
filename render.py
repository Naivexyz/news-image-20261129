#!/usr/bin/env python3
"""Render the front page for Sunday, 29 November 2026 as entry.png.

Reads news.json next to this file and draws a newspaper front page with
Pillow. Output is deterministic: same input bytes produce the same PNG.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
MARGIN = 44
PAPER = (253, 253, 248)
INK = (17, 17, 17)
RED = (160, 0, 0)
GREY = (90, 90, 90)
RULE = (120, 120, 120)

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    """Load a TTF font; fall back to Pillow's built-in bitmap font."""
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def font_bold(size):
    return load_font(FONT_BOLD, size)


def font_reg(size):
    return load_font(FONT_REG, size)


def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, font, max_width, max_lines):
    """Wrap text and truncate to max_lines, adding an ellipsis if cut."""
    lines = wrap(draw, text, font, max_width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + " ...", font=font) > max_width:
            last = last[:-1]
        lines[-1] = last + " ..."
    return lines


def load_news():
    with open(os.path.join(HERE, "news.json"), encoding="utf-8") as f:
        return json.load(f)


def draw_centered(draw, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 4


def draw_rule(draw, y, width=2):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=width)


def draw_story(draw, x, y, width, story, head_size, head_lines, sum_size):
    """Draw one story block; returns the y just below the block."""
    kicker = font_bold(17)
    draw.text((x, y), story["region"], font=kicker, fill=RED)
    y += 26
    head_font = font_bold(head_size)
    for line in fit_lines(draw, story["headline"], head_font, width, head_lines):
        draw.text((x, y), line, font=head_font, fill=INK)
        y += head_size + 6
    sum_font = font_reg(sum_size)
    for line in fit_lines(draw, story["summary"], sum_font, width, 2):
        draw.text((x, y), line, font=sum_font, fill=(40, 40, 40))
        y += sum_size + 5
    return y


def main():
    news = load_news()
    stories = news["stories"]
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead.
    y = draw_centered(draw, 30, "THE WORLD TODAY", font_bold(66), INK)
    y = draw_centered(draw, y + 2, "One day in one image — the world's news in brief",
                      font_reg(22), GREY)
    draw_rule(draw, y + 12, width=3)

    # Date line: the day this image sums up, named loud and clear.
    y = draw_centered(draw, y + 26, "SUNDAY, 29 NOVEMBER 2026", font_bold(44), RED)
    draw_rule(draw, y + 10, width=2)

    # Lead story, full width.
    y = draw_story(draw, MARGIN, y + 26, W - 2 * MARGIN, stories[0],
                   head_size=34, head_lines=2, sum_size=22)
    draw_rule(draw, y + 14, width=1)

    # Remaining six stories in a two-column grid.
    col_w = (W - 2 * MARGIN - 28) // 2
    col_x = [MARGIN, MARGIN + col_w + 28]
    row_y = y + 32
    row_h = 172
    for i, story in enumerate(stories[1:]):
        r, c = divmod(i, 2)
        draw_story(draw, col_x[c], row_y + r * row_h, col_w, story,
                   head_size=25, head_lines=3, sum_size=20)

    # Footer.
    foot = font_reg(16)
    note = "All events of Sunday, 29 November 2026  •  Sources: international wire reports"
    draw_centered(draw, H - 34, note, foot, GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
