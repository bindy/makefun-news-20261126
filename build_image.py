#!/usr/bin/env python3
"""Render the 26 Nov 2026 world-news image: 30 stories in a 5 by 6 grid.

Pillow lays out the page so each headline stays readable. Every story gets
a card: a coloured region tag, a short headline and one detail line. The
stories are those reported on 26 Nov 2026, gathered from Reuters, AP and
other roundups on 27 Nov 2026. Nothing is carried over from the 20, 21, 22
or 25 Nov entries: the day's own news leads (Kuwait, the tariff plan,
the birthright ruling, the 2°C record).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EDGE = 1024
PAPER = (255, 255, 255)
TEXT_RGB = (17, 24, 39)
SUB_RGB = (75, 85, 99)
TOP_BAR = 88
BOTTOM_BAR = 28
OUTER = 12
SPACE = 8
COLUMNS = 5
LINES = 6
CARD_BG = (248, 250, 252)
CARD_RIM = (226, 232, 240)
FONT_FOLDER = Path("/usr/share/fonts/truetype/dejavu")


def rgb(r, g, b):
    return (r, g, b)


PALETTE_ENTRIES = [
    ("MIDDLE EAST", rgb(190, 24, 93)),
    ("UKRAINE", rgb(202, 138, 4)),
    ("WORLD", rgb(71, 85, 105)),
    ("EUROPE", rgb(37, 99, 235)),
    ("AMERICAS", rgb(220, 38, 38)),
    ("ASIA", rgb(5, 150, 105)),
    ("AFRICA", rgb(217, 119, 6)),
    ("TECH", rgb(2, 132, 199)),
    ("CLIMATE", rgb(22, 163, 74)),
    ("SPORTS", rgb(15, 118, 110)),
]
PALETTE = dict(PALETTE_ENTRIES)

STORIES = [
    ("MIDDLE EAST", "Iranian drones strike Kuwait", "Two Italians killed in attack on a military site"),
    ("MIDDLE EAST", "Oil tops $96 on Hormuz fears", "Brent settles at $96.57 after tanker incidents"),
    ("MIDDLE EAST", "US tells citizens to leave Iran", "Warning of rapid escalation after Gulf attacks"),
    ("MIDDLE EAST", "Saudi coalition stops Houthi missiles", "Two ballistic missiles bound for Riyadh intercepted"),
    ("MIDDLE EAST", "Gaza strikes kill 19 in a day", "19 dead and 48 injured despite the ceasefire"),
    ("MIDDLE EAST", "Iran claims tankers hit mines", "Two tankers said hit near Oman; claims unconfirmed"),
    ("UKRAINE", "Missiles hit Kyiv shopping centre", "At least seven people injured in the strike"),
    ("UKRAINE", "EU split over €45bn Ukraine loan", "Summit divided on the big loan for Kyiv"),
    ("WORLD", "Libya threatens reply to sea-drone", "Two officers killed at Benghazi Naval Base"),
    ("EUROPE", "Dutch seek halt to Meta glasses", "Privacy groups ask court to halt glasses sales"),
    ("EUROPE", "Depardieu must stand trial", "Paris court orders trial over 2018 rape allegation"),
    ("EUROPE", "Merz rejects EU budget cuts", "Chancellor turns down deeper cuts; Costa urges deal"),
    ("EUROPE", "Russian guards to leave Armenia", "Pashinyan announces full border guard withdrawal"),
    ("AMERICAS", "Judge blocks birthright order", "Federal judge halts Trump's citizenship order"),
    ("AMERICAS", "US proposes tariffs on 14 economies", "Rates from 15% to 35% for excess capacity"),
    ("AMERICAS", "Nor'easter hits Thanksgiving", "East Coast storm cuts power, delays Macy's parade"),
    ("AMERICAS", "Miami flights resume", "Airport reopens after FedEx plane veers off runway"),
    ("AMERICAS", "Colombia hostages all rescued", "Siege at Cartagena supermarket ends with rescue"),
    ("ASIA", "Kim wants more nuclear weapons", "North Korea to expand tactical nuclear deployment"),
    ("ASIA", "Hong Kong marks Wang Fui year", "A year since the fire that killed 168 people"),
    ("ASIA", "Bangkok refinery blast hurts 9", "Explosion and fire at Bangchak oil refinery"),
    ("ASIA", "Java mine flood kills 16", "Illegal gold mine floods; about 10 still missing"),
    ("ASIA", "Bangladesh raises garment pay 36%", "Wage hike for garment workers announced"),
    ("ASIA", "Lebanon plans second airport", "Country to open a second international airport"),
    ("AFRICA", "Nigeria militants kill at least 30", "Gunmen burn homes in Niger State attack"),
    ("AFRICA", "Ramaphosa cleared by court", "High Court overturns Phala Phala findings"),
    ("AFRICA", "Congo Ebola toll tops 12,000", "12,021 cases and 5,904 deaths recorded"),
    ("TECH", "FDA clears Neuralink trial", "First US trial of brain implant for ALS paralysis"),
    ("CLIMATE", "World tops 2°C for six days", "First time on record, Copernicus data shows"),
    ("SPORTS", "Milan rally to beat Olympiacos", "AC Milan come from two down to win 4-2"),
]


def load_typeface(size, bold=False):
    filename = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT_FOLDER / filename), size)


def break_lines(draw, text, face, width):
    parts = text.split()
    done = []
    current = ""
    for part in parts:
        trial = (current + " " + part).strip()
        if draw.textlength(trial, font=face) <= width:
            current = trial
            continue
        if current:
            done.append(current)
        current = part
    if current:
        done.append(current)
    return done


def render_card(draw, index, tag, head, detail, left, top, width, height):
    accent = PALETTE[tag]
    draw.rounded_rectangle((left, top, left + width, top + height), radius=8, fill=CARD_BG, outline=CARD_RIM)
    draw.rounded_rectangle((left, top, left + width, top + 5), radius=3, fill=accent)
    draw.text((left + 8, top + 11), tag, font=load_typeface(10, True), fill=accent)
    draw.text((left + width - 8, top + 11), "{:02d}".format(index), font=load_typeface(10, True), fill=accent, anchor="ra")
    draw.line((left + 8, top + 26, left + width - 8, top + 26), fill=CARD_RIM)
    head_rows = break_lines(draw, head, load_typeface(14, True), width - 16)[:3]
    y = top + 30
    for row in head_rows:
        draw.text((left + 8, y), row, font=load_typeface(14, True), fill=TEXT_RGB)
        y += 18
    detail_rows = break_lines(draw, detail, load_typeface(11), width - 16)[:2]
    for row in detail_rows:
        draw.text((left + 8, y + 2), row, font=load_typeface(11), fill=SUB_RGB)
        y += 14


def render():
    if len(STORIES) != 30:
        raise ValueError("expected 30 stories, got %d" % len(STORIES))
    page = Image.new("RGB", (EDGE, EDGE), PAPER)
    draw = ImageDraw.Draw(page)
    draw.rectangle((0, 0, EDGE, TOP_BAR), fill=rgb(15, 23, 42))
    draw.text((16, 12), "THE WORLD IN ONE PICTURE", font=load_typeface(30, True), fill=rgb(255, 255, 255))
    draw.text((16, 52), "THURSDAY, 26 NOVEMBER 2026  •  30 STORIES  •  10 SECTIONS", font=load_typeface(17), fill=rgb(191, 219, 254))
    draw.text((EDGE - 16, 52), "make.fun", font=load_typeface(17, True), fill=rgb(147, 197, 253), anchor="ra")
    cell_w = (EDGE - 2 * OUTER - (COLUMNS - 1) * SPACE) // COLUMNS
    cell_h = (EDGE - TOP_BAR - BOTTOM_BAR - OUTER - (LINES - 1) * SPACE) // LINES
    start_y = TOP_BAR + 10
    for pos, (tag, head, detail) in enumerate(STORIES, 1):
        row, col = divmod(pos - 1, COLUMNS)
        render_card(draw, pos, tag, head, detail,
                    OUTER + col * (cell_w + SPACE), start_y + row * (cell_h + SPACE),
                    cell_w, cell_h)
    draw.text((16, EDGE - 22), "Sources: Reuters, AP, AFP, Al Jazeera  •  Headlines as reported on 26 Nov 2026", font=load_typeface(11), fill=SUB_RGB)
    target = Path.home() / "workspace/makefun-news-20261126/entry.png"
    page.save(target, "PNG")
    print("wrote", target, page.size)


if __name__ == "__main__":
    render()
