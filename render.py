"""Render a one-page world-news summary image for Friday 4 December 2026.

Reads nothing from disk except the fonts it needs; the six stories are
declared below in STORIES. Output is a deterministic 1024x1024 PNG.
"""

from PIL import Image, ImageDraw, ImageFont

CANVAS_W = 1024
CANVAS_H = 1024
EDGE = 52                      # side margin
GAP_BETWEEN_ROWS = 14

INK = (13, 18, 30)             # page background
PANEL = (22, 30, 46)           # story row background
PANEL_EDGE = (52, 66, 92)      # row outline
PAPER = (240, 241, 244)        # headline text
MUTED = (168, 178, 193)        # summary text
AMBER = (245, 176, 65)         # accent: numbers, tags, rules
FAINT = (120, 130, 148)        # footer text

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(size, bold=False):
    """Load a DejaVu face at the requested pixel size."""
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


STORIES = [
    {
        "tag": "RUSSIA",
        "headline": "Blast kills five at nuclear centre",
        "summary": "Explosion at the Federal Nuclear Centre in Sarov kills five "
                   "staff; officials say there is no radiation leak.",
    },
    {
        "tag": "YEMEN",
        "headline": "Houthis strike Saudi base",
        "summary": "Houthi attack on a Saudi military base kills Syria's navy "
                   "commander and three other Syrian officers.",
    },
    {
        "tag": "DISINFORMATION",
        "headline": "Kremlin reads out fake call transcript",
        "summary": "Moscow airs a bogus Burnham\u2013Macron call transcript; "
                   "London and Paris denounce it as fake.",
    },
    {
        "tag": "NORTH KOREA",
        "headline": "Kim wraps up China visit",
        "summary": "Kim Jong-un ends a state visit to China and returns "
                   "to Pyongyang.",
    },
    {
        "tag": "VENEZUELA",
        "headline": "Gonz\u00e1lez returns from exile",
        "summary": "Venezuela's Edmundo Gonz\u00e1lez returns home after "
                   "years in exile.",
    },
    {
        "tag": "EUROPE",
        "headline": "EU sends \u20ac1.8bn more to Ukraine",
        "summary": "The EU releases nearly \u20ac1.8 billion in additional "
                   "defence funding for Ukraine.",
    },
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_header(draw):
    """Masthead: kicker, title, date line and a rule."""
    kicker = load(24, bold=True)
    title = load(62, bold=True)
    date = load(26)
    y = 36
    draw.text((EDGE, y), "T H E   W O R L D   I N   O N E   D A Y", font=kicker, fill=AMBER)
    y += 34
    draw.text((EDGE, y), "WORLD NEWS", font=title, fill=PAPER)
    y += 76
    draw.text((EDGE, y), "Friday, 4 December 2026", font=date, fill=MUTED)
    y += 38
    draw.line([(EDGE, y), (CANVAS_W - EDGE, y)], fill=AMBER, width=3)
    return y + 18


def draw_row(draw, story, index, top, row_h):
    """One story panel: big index number, tag + headline, wrapped summary."""
    left = EDGE
    right = CANVAS_W - EDGE
    draw.rounded_rectangle([left, top, right, top + row_h], radius=10,
                           fill=PANEL, outline=PANEL_EDGE, width=1)
    number_font = load(38, bold=True)
    tag_font = load(19, bold=True)
    head_font = load(26, bold=True)
    body_font = load(20)

    text_x = left + 88
    text_w = right - text_x - 24
    draw.text((left + 26, top + 22), f"{index + 1:02d}", font=number_font, fill=AMBER)

    # Tag in amber, then an em dash and the headline on the same line.
    tag = story["tag"]
    draw.text((text_x, top + 18), tag, font=tag_font, fill=AMBER)
    tag_w = draw.textlength(tag, font=tag_font)
    head_x = text_x + tag_w + draw.textlength(" \u2014 ", font=head_font)
    draw.text((text_x + tag_w, top + 18), " \u2014 ", font=head_font, fill=MUTED)
    draw.text((head_x, top + 18), story["headline"], font=head_font, fill=PAPER)

    y = top + 56
    for line in wrap(draw, story["summary"], body_font, text_w):
        draw.text((text_x, y), line, font=body_font, fill=MUTED)
        y += 26
    return top + row_h


def draw_footer(draw):
    """Small print at the bottom of the page."""
    foot = load(18)
    note = "Compiled from wire and press reporting published 4 December 2026."
    draw.text((EDGE, CANVAS_H - 40), note, font=foot, fill=FAINT)


def render_image():
    """Build the full 1024x1024 news image and return it."""
    image = Image.new("RGB", (CANVAS_W, CANVAS_H), INK)
    draw = ImageDraw.Draw(image)
    y = draw_header(draw)
    row_h = 116
    for i, story in enumerate(STORIES):
        y = draw_row(draw, story, i, y, row_h)
        if i < len(STORIES) - 1:
            y += 12
    if y > CANVAS_H - 56:
        raise ValueError(f"content overflows the page: ends at y={y}")
    draw_footer(draw)
    return image


def build(out_path):
    """Render and save the image to out_path; return the path."""
    render_image().save(out_path, format="PNG")
    return out_path


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, "assets", "entry.png")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    build(target)
    print(f"wrote {target}")
