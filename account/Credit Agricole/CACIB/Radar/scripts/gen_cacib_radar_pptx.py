#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate the CACIB / Project RADAR POV Validation PPTX from poc-spec.json,
using the Starburst brand template.
"""
import json
import math
import re

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

BASE = "/Users/pascal.gasp/Documents/Obsidian/Work"
SPEC_PATH = f"{BASE}/account/Credit Agricole/CACIB/Radar/poc-spec.json"
TEMPLATE_PATH = f"{BASE}/template/2025_Starburst_Brand_Template.pptx"
OUT_PATH = f"{BASE}/account/Credit Agricole/CACIB/Radar/2026-09-02 - POC Validation CACIB RADAR.pptx"

TODAY = "2026-09-02"

# ---------------------------------------------------------------------------
# Style constants (mandatory Starburst template style)
# ---------------------------------------------------------------------------
NAVY = '073763'
GREEN = '1A7A3C'
ORANGE = 'E87D1E'
WHITE = 'FFFFFF'
DARK = '1A1A1A'
LIGHT_BLUE_BG = 'D8E8FF'
LIGHTER_BLUE_BG = 'E8F0FB'

# Dashboard-card palette (BofA AIDA reference deck): pastel rounded cards,
# icon-in-circle badges, a colored pill badge, a bold serif display title,
# dark navy summary banner. Used consistently across every content slide.
DEEP_NAVY = '141B41'
GRAY_TEXT = '5A5A5A'
CARD_BLUE_BG = 'EAF1FB'
CARD_GREEN_BG = 'E6F4EA'
CARD_ORANGE_BG = 'FDECDD'
CARD_PURPLE_BG = 'EDEAFB'
CARD_PURPLE_TXT = '6B46C1'

TABLE_X = 0.52
TABLE_W = 9.01


def est_lines(text, width_in, size_pt=9):
    """Rough estimate of number of wrapped lines for a text block."""
    if not text:
        return 1
    avg_char_w_in = size_pt * 0.0068  # heuristic average glyph width for Calibri
    usable_w = max(width_in - 0.1, 0.5)
    chars_per_line = max(int(usable_w / avg_char_w_in), 20)
    n = max(1, math.ceil(len(text) / chars_per_line))
    return n


def est_block_lines(items, width_in, size_pt=9):
    """Total wrapped-line count for a block rendered as one paragraph PER
    item (each item forces its own line break, on top of its own wrapping)."""
    return sum(est_lines(item, width_in, size_pt) for item in items)


def est_card_content_h(items, width_in, size_pt=9, line_h=0.155, min_h=0.3, max_h=2.3):
    lines = est_block_lines(items, width_in, size_pt)
    h = lines * line_h + max(len(items) - 1, 0) * 0.02 + 0.06
    return max(min_h, min(max_h, h))


def split_numbered(text):
    """Split a '1. ... 2. ... 3. ...' style description into a list of steps."""
    parts = re.split(r'(?=\d+\.\s)', text.strip())
    parts = [p.strip() for p in parts if p.strip()]
    return parts if parts else [text]


def add_table(slide, rows, cols, x, y, w, h):
    """A plain table with the default themed style stripped, so only our
    explicit per-cell fills/colors show — used for the Contacts slide."""
    gframe = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    table = gframe.table
    table.first_row = False
    table.horz_banding = False
    tbl = table._tbl
    tblPr = tbl.find(qn('a:tblPr'))
    if tblPr is None:
        tblPr = tbl.makeelement(qn('a:tblPr'), {})
        tbl.insert(0, tblPr)
    for child in list(tblPr):
        if child.tag == qn('a:tableStyleId'):
            tblPr.remove(child)
    style_id = etree.SubElement(tblPr, qn('a:tableStyleId'))
    style_id.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'  # "No Style, No Grid"
    return table


def set_col_widths(table, widths_in):
    for i, w in enumerate(widths_in):
        table.columns[i].width = Inches(w)


def set_row_height(table, r, height_in):
    table.rows[r].height = Inches(height_in)


def set_cell(table, r, c, text, bold=False, color=DARK, bg=None, align=PP_ALIGN.LEFT, size=10):
    cell = table.cell(r, c)
    if bg:
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(bg)
    else:
        cell.fill.background()
    cell.margin_left = Inches(0.08)
    cell.margin_right = Inches(0.08)
    cell.margin_top = Inches(0.02)
    cell.margin_bottom = Inches(0.02)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = 'Calibri'
    run.font.color.rgb = rgb(color)


# ---------------------------------------------------------------------------
# Load spec
# ---------------------------------------------------------------------------
with open(SPEC_PATH, encoding='utf-8') as f:
    spec = json.load(f)

prs = Presentation(TEMPLATE_PATH)

# ---------------------------------------------------------------------------
# Layout discovery
# ---------------------------------------------------------------------------
layout_names = [l.name for l in prs.slide_layouts]

try:
    COVER_LAYOUT = next(l for l in prs.slide_layouts if l.name == 'TITLE')
except StopIteration:
    print("COVER layout 'TITLE' not found. Available layouts:", layout_names)
    raise SystemExit(1)

try:
    TITLE_LAYOUT = next(l for l in prs.slide_layouts if l.name == 'TITLE_ONLY')
except StopIteration:
    candidates = [l for l in prs.slide_layouts if 'title' in l.name.lower() and 'section' not in l.name.lower() and l.name != 'TITLE']
    if not candidates:
        print("TITLE_ONLY layout not found. Available layouts:", layout_names)
        raise SystemExit(1)
    TITLE_LAYOUT = candidates[0]

try:
    SECTION_LAYOUT = next(l for l in prs.slide_layouts if 'SECTION_HEADER' in l.name.upper())
except StopIteration:
    candidates = [l for l in prs.slide_layouts if 'section' in l.name.lower() or 'divider' in l.name.lower()]
    if not candidates:
        print("SECTION layout not found. Available layouts:", layout_names)
        raise SystemExit(1)
    SECTION_LAYOUT = candidates[0]

try:
    BODY_LAYOUT = next(l for l in prs.slide_layouts if l.name == 'TITLE_AND_BODY')
except StopIteration:
    BODY_LAYOUT = TITLE_LAYOUT

print(f"Layouts resolved -> COVER: {COVER_LAYOUT.name} | TITLE: {TITLE_LAYOUT.name} | SECTION: {SECTION_LAYOUT.name}")

# The brand template ships with sample/example slides — strip them, keep only
# masters/layouts, before building the real deck. Drop both the sldId entry
# AND the relationship/part so slide part-names aren't reused/duplicated.
xml_slides = prs.slides._sldIdLst
for sld in list(xml_slides):
    prs.part.drop_rel(sld.rId)
    xml_slides.remove(sld)


# ---------------------------------------------------------------------------
# Slide helpers
# ---------------------------------------------------------------------------
def add_content_slide(title_text):
    slide = prs.slides.add_slide(TITLE_LAYOUT)
    title_ph = slide.placeholders[0]
    title_ph.text = title_text
    return slide


def add_section_slide(title_text, subtitle_text=None):
    slide = prs.slides.add_slide(SECTION_LAYOUT)
    title_ph = slide.placeholders[0]
    title_ph.text = title_text
    if subtitle_text:
        for ph in slide.placeholders:
            if ph.placeholder_format.idx != 0:
                ph.text = subtitle_text
                break
    return slide


def add_textbox(slide, x, y, w, h, text_lines, size=11, bold=False, color=DARK,
                 font='Calibri', align=PP_ALIGN.LEFT, line_spacing=1.15, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(text_lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = font
        run.font.color.rgb = RGBColor.from_string(color)
    return tb


def rgb(hexstr):
    return RGBColor.from_string(hexstr)


def add_box(slide, x, y, w, h, lines, fill=NAVY, line_color=None, text_color=WHITE,
            bold_first=True, size=9, align=PP_ALIGN.CENTER, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    """A single autoshape box with one or more lines of centered text."""
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.fill.solid()
    sp.fill.fore_color.rgb = rgb(fill)
    if line_color:
        sp.line.color.rgb = rgb(line_color)
        sp.line.width = Pt(1.25)
    else:
        sp.line.fill.background()
    tf = sp.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = 1.05
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold_first and i == 0
        run.font.name = 'Calibri'
        run.font.color.rgb = rgb(text_color)
    return sp


def add_arrow(slide, cx, y, w, h, fill=NAVY):
    """A small centered down-pointing block arrow at horizontal center cx."""
    sp = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(cx - w / 2), Inches(y), Inches(w), Inches(h))
    sp.fill.solid()
    sp.fill.fore_color.rgb = rgb(fill)
    sp.line.fill.background()
    return sp


def add_bar(slide, x1, x2, y, color=NAVY):
    """A thin horizontal connector bar between two x positions."""
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x1), Inches(y), Inches(x2 - x1), Inches(0.025))
    sp.fill.solid()
    sp.fill.fore_color.rgb = rgb(color)
    sp.line.fill.background()
    return sp


CONSUMER_LABELS = ["ETL", "PRISM", "SAP BI", "APL / LIB", "PB3", "MAIA"]


def add_consumer_row(slide, y=1.12, box_h=0.42):
    """The shared row of 6 consumer boxes + connecting bar, used by both
    architecture slides so the before/after visual stays directly comparable."""
    n = len(CONSUMER_LABELS)
    box_w, gap = 1.30, 0.16
    total_w = n * box_w + (n - 1) * gap
    x0 = TABLE_X + (TABLE_W - total_w) / 2
    centers = []
    for i, label in enumerate(CONSUMER_LABELS):
        bx = x0 + i * (box_w + gap)
        add_box(slide, bx, y, box_w, box_h, [label], fill=LIGHT_BLUE_BG,
                text_color=NAVY, size=9, bold_first=True)
        centers.append(bx + box_w / 2)
    bar_y = y + box_h + 0.08
    add_bar(slide, centers[0], centers[-1], bar_y, color=NAVY)
    return bar_y


# ---------------------------------------------------------------------------
# Dashboard-card helpers — used consistently across every content slide
# ---------------------------------------------------------------------------
def _round_rect(slide, x, y, w, h, fill, radius=0.08):
    sp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.fill.solid()
    sp.fill.fore_color.rgb = rgb(fill)
    sp.line.fill.background()
    try:
        sp.adjustments[0] = radius
    except (IndexError, AttributeError):
        pass
    return sp


def _icon_circle(slide, x, y, d, icon, size=14):
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    circ.fill.solid()
    circ.fill.fore_color.rgb = rgb(WHITE)
    circ.line.fill.background()
    tf = circ.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = icon
    r.font.size = Pt(size)
    return circ


def add_dashboard_title(slide, title_text, subtitle_text, badge_text=None, badge_color=GREEN, title_size=22):
    """Bold serif navy title + italic gray subtitle + optional top-right pill badge.
    Applied to every content slide for a consistent header across the deck."""
    title_ph = slide.placeholders[0]
    title_ph.left = Inches(0.34)
    title_ph.top = Inches(0.16)
    title_ph.width = Inches(6.6)
    title_ph.height = Inches(0.55)
    title_ph.text = title_text
    run = title_ph.text_frame.paragraphs[0].runs[0]
    run.font.name = 'Georgia'
    run.font.bold = True
    run.font.size = Pt(title_size)
    run.font.color.rgb = rgb(DEEP_NAVY)

    if subtitle_text:
        add_textbox(slide, 0.36, 0.62, 7.5, 0.3, [subtitle_text], size=11,
                    color=GRAY_TEXT, font='Calibri', italic=True)

    if badge_text:
        w = min(max(0.09 * len(badge_text) + 0.35, 2.0), 3.4)
        x = TABLE_X + TABLE_W - w
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(0.22), Inches(w), Inches(0.34))
        badge.fill.solid()
        badge.fill.fore_color.rgb = rgb(WHITE)
        badge.line.color.rgb = rgb(badge_color)
        badge.line.width = Pt(1.25)
        try:
            badge.adjustments[0] = 0.5
        except (IndexError, AttributeError):
            pass
        tf = badge.text_frame
        tf.margin_left = tf.margin_right = Inches(0.05)
        tf.margin_top = tf.margin_bottom = Inches(0.02)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = badge_text.upper()
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.name = 'Calibri'
        r.font.color.rgb = rgb(badge_color)


def add_dashboard_card(slide, x, y, w, h, icon, title, bullets, bg, accent):
    """A pastel rounded card: icon-in-circle + bold colored caps title + bullets."""
    _round_rect(slide, x, y, w, h, bg, radius=0.08)
    d = 0.42
    _icon_circle(slide, x + 0.18, y + 0.16, d, icon, size=16)

    title_tb = slide.shapes.add_textbox(Inches(x + 0.18 + d + 0.12), Inches(y + 0.16),
                                         Inches(w - 0.18 - d - 0.12 - 0.15), Inches(d))
    ttf = title_tb.text_frame
    ttf.word_wrap = True
    ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tp = ttf.paragraphs[0]
    tr = tp.add_run()
    tr.text = title.upper()
    tr.font.bold = True
    tr.font.size = Pt(11)
    tr.font.name = 'Calibri'
    tr.font.color.rgb = rgb(accent)

    body_y = y + 0.16 + d + 0.10
    body_tb = slide.shapes.add_textbox(Inches(x + 0.18), Inches(body_y),
                                        Inches(w - 0.36), Inches(h - (body_y - y) - 0.12))
    btf = body_tb.text_frame
    btf.word_wrap = True
    for i, bullet in enumerate(bullets):
        p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        p.line_spacing = 1.08
        p.space_after = Pt(4)
        r = p.add_run()
        r.text = f"•  {bullet}"
        r.font.size = Pt(9.5)
        r.font.name = 'Calibri'
        r.font.color.rgb = rgb(DARK)


def add_dashboard_banner(slide, y, h, icon, text, fill=DEEP_NAVY):
    """Full-width dark rounded banner: icon-in-circle + bold white summary line."""
    _round_rect(slide, TABLE_X, y, TABLE_W, h, fill, radius=0.25)
    d = h - 0.2
    _icon_circle(slide, TABLE_X + 0.15, y + 0.1, d, icon, size=13)
    tb = slide.shapes.add_textbox(Inches(TABLE_X + 0.15 + d + 0.15), Inches(y),
                                   Inches(TABLE_W - 0.15 - d - 0.15 - 0.2), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = text
    r.font.bold = True
    r.font.size = Pt(11)
    r.font.name = 'Calibri'
    r.font.color.rgb = rgb(WHITE)


def add_column_header(slide, x, y, w, h, icon, title, accent, bg):
    """Small pastel header bar with icon-in-circle + bold colored caps title."""
    _round_rect(slide, x, y, w, h, bg, radius=0.15)
    d = h - 0.12
    _icon_circle(slide, x + 0.1, y + 0.06, d, icon, size=13)
    tb = slide.shapes.add_textbox(Inches(x + 0.1 + d + 0.1), Inches(y), Inches(w - 0.1 - d - 0.1 - 0.1), Inches(h))
    tf = tb.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title.upper()
    r.font.bold = True
    r.font.size = Pt(11)
    r.font.name = 'Calibri'
    r.font.color.rgb = rgb(accent)


def add_pastel_row_card(slide, x, y, w, h, text, bg, text_color=DARK):
    """A single pastel rounded row card holding one wrapped line of body text."""
    card = _round_rect(slide, x, y, w, h, bg, radius=0.12)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.06)
    tf.margin_bottom = Inches(0.06)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.line_spacing = 1.05
    r = p.add_run()
    r.text = text
    r.font.size = Pt(9.5)
    r.font.name = 'Calibri'
    r.font.color.rgb = rgb(text_color)


def add_pill(slide, x, y, w, h, text, accent, bg=WHITE):
    """A small rounded outline pill — used for domain tags and pass/fail toggles."""
    sp = _round_rect(slide, x, y, w, h, bg, radius=0.5)
    sp.line.color.rgb = rgb(accent)
    sp.line.width = Pt(1)
    tf = sp.text_frame
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text.upper()
    r.font.bold = True
    r.font.size = Pt(9)
    r.font.name = 'Calibri'
    r.font.color.rgb = rgb(accent)
    return sp


def add_ref_badge(slide, x, y, d, ref, fill=ORANGE):
    """A small filled circle badge holding a test-case reference (e.g. T04)."""
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    circ.fill.solid()
    circ.fill.fore_color.rgb = rgb(fill)
    circ.line.fill.background()
    tf = circ.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = ref
    r.font.bold = True
    r.font.size = Pt(11)
    r.font.name = 'Calibri'
    r.font.color.rgb = rgb(WHITE)
    return circ


def add_section_card(slide, x, y, w, h, label, accent, bg, lines, bullet_prefix=None, size=9):
    """A pastel card with a small bold caps label at top and body text/bullets below —
    used for the TC detail slides (Description / Value / Criteria)."""
    _round_rect(slide, x, y, w, h, bg, radius=0.08)
    lbl_tb = slide.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.05), Inches(w - 0.3), Inches(0.22))
    ltf = lbl_tb.text_frame
    lp = ltf.paragraphs[0]
    lr = lp.add_run()
    lr.text = label.upper()
    lr.font.bold = True
    lr.font.size = Pt(9.5)
    lr.font.name = 'Calibri'
    lr.font.color.rgb = rgb(accent)

    body_y = y + 0.05 + 0.24
    body_tb = slide.shapes.add_textbox(Inches(x + 0.15), Inches(body_y),
                                        Inches(w - 0.3), Inches(max(h - (body_y - y) - 0.06, 0.15)))
    btf = body_tb.text_frame
    btf.word_wrap = True
    for i, line in enumerate(lines):
        p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        p.line_spacing = 1.05
        p.space_after = Pt(2)
        r = p.add_run()
        r.text = f"{bullet_prefix}{line}" if bullet_prefix else line
        r.font.size = Pt(size)
        r.font.name = 'Calibri'
        r.font.color.rgb = rgb(DARK)


# ===========================================================================
# SLIDE 1 — Cover
# ===========================================================================
slide = prs.slides.add_slide(COVER_LAYOUT)
title_ph = slide.placeholders[0]
title_ph.text = "Starburst POV Validation — CACIB / Project RADAR"
subtitle_ph = slide.placeholders[1]
subtitle_ph.text = f"Version 1.0 — {TODAY}"

# ===========================================================================
# SLIDE 2 — Executive Summary
# Dashboard-card design: bold serif navy title + italic subtitle + pill badge,
# a 2x2 grid of pastel icon cards, and a dark navy summary banner. Content is
# drawn verbatim from spec["executive_summary"]'s clauses — no new facts, just
# a scannable visual restructuring of the same sentences.
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(
    slide, "Executive Summary",
    "RADAR hot/cold federation — from July 29 demo to a formal Q4 2026 Proof of Value",
    badge_text="Project: RADAR / CACIB", badge_color=GREEN,
)

card_w = (TABLE_W - 0.25) / 2
card_h = 1.55
row1_y = 1.15
row2_y = row1_y + card_h + 0.15

add_dashboard_card(
    slide, TABLE_X, row1_y, card_w, card_h, "🏦", "Business Context",
    ["RADAR is CACIB's central credit risk platform (Risk Analytics & Data "
     "Reporting) — 3,000+ users across risk, finance, business lines and "
     "general inspection."],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + card_w + 0.25, row1_y, card_w, card_h, "⚠️", "Current Challenge",
    ["Monolithic SQL Server (~44 TB, +2-3% / month).",
     "The recent 4-database split improved recovery time but not structural "
     "growth — RADAR DB alone projected to ~30 TB by end 2028."],
    bg=CARD_ORANGE_BG, accent=ORANGE,
)
add_dashboard_card(
    slide, TABLE_X, row2_y, card_w, card_h, "✅", "Validated Approach",
    ["Demonstrated July 29, 2026 to CACIB ISAP architects in Singapore — "
     "very well received.",
     "Christophe Jourdan (Enterprise Data Architect, CACIB) requested a "
     "formal Proof of Value, targeted for Q4 2026."],
    bg=CARD_GREEN_BG, accent=GREEN,
)
add_dashboard_card(
    slide, TABLE_X + card_w + 0.25, row2_y, card_w, card_h, "🎯", "PoV Objective",
    ["Validate a Unified Data Access Layer: Starburst federates hot SQL "
     "Server data with cold/archived data on Apache Iceberg (MinIO, CAGIP FLH), "
     "through a view fully transparent to PRISM, SAP BI and other consumers."],
    bg=CARD_PURPLE_BG, accent=CARD_PURPLE_TXT,
)

banner_y = row2_y + card_h + 0.15
add_dashboard_banner(
    slide, banner_y, 0.55, "📊",
    "Central objective: prove the viability, performance and transparency of this "
    "tiering pattern (Test T04) ahead of a Go/No-Go decision on broader RADAR migration.",
)

# ===========================================================================
# SLIDE 3 — Section: Technical Requirements
# ===========================================================================
add_section_slide("Technical Requirements")

# ===========================================================================
# SLIDE 4 — Current State vs Future State  (dashboard-card before/after)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(
    slide, "Current State vs. Future State",
    "What changes for RADAR with a Starburst-federated tiering layer",
    badge_text="Project: RADAR / CACIB", badge_color=GREEN,
)

challenges = spec["current_state_challenges"]
value = spec["future_state_value"]
n = max(len(challenges), len(value))

col_w = (TABLE_W - 0.3) / 2
left_x = TABLE_X
right_x = TABLE_X + col_w + 0.3
header_y = 1.15
header_h = 0.42
add_column_header(slide, left_x, header_y, col_w, header_h, "⚠️", "Current State", ORANGE, CARD_ORANGE_BG)
add_column_header(slide, right_x, header_y, col_w, header_h, "✅", "Future State", GREEN, CARD_GREEN_BG)

row_top = header_y + header_h + 0.12
row_gap = 0.08
row_h = (5.15 - row_top - (n - 1) * row_gap) / n
for i in range(n):
    ry = row_top + i * (row_h + row_gap)
    if i < len(challenges):
        add_pastel_row_card(slide, left_x, ry, col_w, row_h, challenges[i], CARD_ORANGE_BG)
    if i < len(value):
        add_pastel_row_card(slide, right_x, ry, col_w, row_h, value[i], CARD_GREEN_BG)

# ===========================================================================
# SLIDE 5 — Current Architecture (native shapes: consumers -> monolith)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Current Architecture", "A single RDBMS tier serves every consumer, regardless of data age",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
bar_y = add_consumer_row(slide)

arrow_y = bar_y + 0.06
add_arrow(slide, TABLE_X + TABLE_W / 2, arrow_y, 0.5, 0.26, fill=NAVY)

box_y = arrow_y + 0.26 + 0.06
add_box(
    slide, TABLE_X, box_y, TABLE_W, 1.45,
    [
        "SQL SERVER MONOLITH (single tier)",
        "RADAR DB (dbo) ~31 TB   |   ing ~13 TB",
        "pb3 ~12 GB   |   esg ~1 GB   |   TEC ~5 GB",
        "Total: ~44 TB, growing 2-3% / month",
        "Physical server: ~1.5 TB RAM, ~100 physical cores",
        "Hosted at CACIB DC — Clichy Markosic (CliMar)",
    ],
    fill=NAVY, text_color=WHITE, size=10, bold_first=True,
)

caption_y = box_y + 1.45 + 0.12
add_textbox(
    slide, TABLE_X, caption_y, TABLE_W, 0.7,
    ["No tiering, no cost-efficient storage for historical data. "
     "Every consumer query — regardless of data age — hits the same RDBMS tier."],
    size=10, color=DARK, font='Calibri', align=PP_ALIGN.CENTER, line_spacing=1.15,
)

# ===========================================================================
# SLIDE 6 — Future Architecture (native shapes: consumers -> Starburst -> hot/cold)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Future Architecture", "Starburst federates hot and cold tiers behind a single unified view",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
bar_y = add_consumer_row(slide)

arrow_y = bar_y + 0.06
add_arrow(slide, TABLE_X + TABLE_W / 2, arrow_y, 0.5, 0.24, fill=NAVY)

layer_y = arrow_y + 0.24 + 0.05
layer_h = 0.95
add_box(
    slide, TABLE_X, layer_y, TABLE_W, layer_h,
    [
        "UNIFIED DATA ACCESS LAYER",
        "STARBURST / TRINO (federated reads)",
        "Data Abstraction · Data Contracts · Catalog · Governance",
        "(hosted on CAGIP Flexible Lake House)",
    ],
    fill=NAVY, text_color=WHITE, size=10, bold_first=True,
)

tier_w = (TABLE_W - 0.3) / 2
hot_cx = TABLE_X + tier_w / 2
cold_cx = TABLE_X + tier_w + 0.3 + tier_w / 2

arrow2_y = layer_y + layer_h + 0.05
add_arrow(slide, hot_cx, arrow2_y, 0.4, 0.22, fill=GREEN)
add_arrow(slide, cold_cx, arrow2_y, 0.4, 0.22, fill=ORANGE)

tier_y = arrow2_y + 0.22 + 0.04
tier_h = 1.0
add_box(
    slide, TABLE_X, tier_y, tier_w, tier_h,
    [
        "HOT TIER (RDBMS)",
        "SQL Server",
        "ASOF ≥ today − 2y",
        "RADAR DB, APL DB, PB3, MAIA",
    ],
    fill=CARD_GREEN_BG, line_color=GREEN, text_color=DARK, size=9.5, bold_first=True,
    shape=MSO_SHAPE.ROUNDED_RECTANGLE,
)
add_box(
    slide, TABLE_X + tier_w + 0.3, tier_y, tier_w, tier_h,
    [
        "WARM / COLD TIER",
        "Apache Iceberg on MinIO",
        "(S3-compatible, CAGIP)  ·  ASOF < today − 2y",
        "~1/10th storage cost",
    ],
    fill=CARD_ORANGE_BG, line_color=ORANGE, text_color=DARK, size=9.5, bold_first=True,
    shape=MSO_SHAPE.ROUNDED_RECTANGLE,
)

caption_y = tier_y + tier_h + 0.08
add_textbox(
    slide, TABLE_X, caption_y, TABLE_W, 0.55,
    ["Goal: hot stays transactional on SQL Server, cold is offloaded to Iceberg/S3 at a "
     "fraction of the cost — decoupled compute/storage, zero impact on consumers via the "
     "ASOF-partitioned unified view."],
    size=10, color=DARK, font='Calibri', align=PP_ALIGN.CENTER, line_spacing=1.1,
)

# ===========================================================================
# SLIDE 7 — Hardware Requirements (2 pastel cards: deployment + sizing)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Hardware Requirements", "Recommended defaults for the Phase 1 PoV cluster",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
infra = spec["infra"]
sizing = spec["sizing"]

hw_card_w = (TABLE_W - 0.25) / 2
hw_y = 1.15
hw_h = 2.7

add_dashboard_card(
    slide, TABLE_X, hw_y, hw_card_w, hw_h, "🖥️", "Deployment & Infrastructure",
    [
        f'K8s version: {infra["k8s_version"]}',
        f'Namespace: {infra["namespace"]}',
        f'Container registry: {infra["registry"]}',
        f'Object storage: {infra["object_storage"]}',
        f'Air-gapped: {infra["air_gapped"]}',
    ],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + hw_card_w + 0.25, hw_y, hw_card_w, hw_h, "⚙️", "Cluster Sizing",
    [
        f'Coordinator: {sizing["coordinator"]["vcpu"]} vCPU / {sizing["coordinator"]["ram_gb"]} GB RAM x{sizing["coordinator"]["count"]}',
        f'Worker: {sizing["workers"]["vcpu"]} vCPU / {sizing["workers"]["ram_gb"]} GB RAM x{sizing["workers"]["count"]}',
        f'SDC: {sizing["sdc"]["vcpu"]} vCPU / {sizing["sdc"]["ram_gb"]} GB RAM x{sizing["sdc"]["count"]}',
        f'SEP version: {spec["sep_version"]}',
    ],
    bg=CARD_GREEN_BG, accent=GREEN,
)

banner_y = hw_y + hw_h + 0.15
add_dashboard_banner(
    slide, banner_y, 0.5, "🧩",
    "Sizing and SEP version above are recommended defaults — confirm against production "
    "constraints during Week 0-1 of the PoV.",
)

# ===========================================================================
# SLIDE 8 — POV Security (3 pastel cards: LDAP, Kerberos, platform note)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POV Security", "Authentication and platform security — to be confirmed with CACIB",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
sec = spec["security"]

sec_card_w = (TABLE_W - 0.4) / 3
sec_y = 1.15
sec_h = 2.5

add_dashboard_card(
    slide, TABLE_X, sec_y, sec_card_w, sec_h, "🔐", "LDAP",
    [
        f'Enabled: {sec["ldap"]["enabled"]}',
        f'URL: {sec["ldap"]["url"]}',
        f'Bind DN: {sec["ldap"]["bind_dn"]}',
        f'Group base DN: {sec["ldap"]["group_base_dn"]}',
    ],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + sec_card_w + 0.2, sec_y, sec_card_w, sec_h, "🎫", "Kerberos",
    [
        f'Enabled: {sec["kerberos"]["enabled"]}',
        f'Realm: {sec["kerberos"]["realm"]}',
        f'KDC: {sec["kerberos"]["kdc"]}',
    ],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + 2 * (sec_card_w + 0.2), sec_y, sec_card_w, sec_h, "ℹ️", "Platform Note",
    [sec["notes"]],
    bg=CARD_ORANGE_BG, accent=ORANGE,
)

# ===========================================================================
# SLIDE 9 — POV Source Catalogs (2 pastel cards: HOT / COLD)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POV Source Catalogs", "The two catalogs federated by the PoV — SQL Server (hot) and Iceberg (cold)",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
sources = spec["sources"]

src_card_w = (TABLE_W - 0.25) / 2
src_y = 1.15
src_h = 2.3
src_icons = ["🔥", "❄️"]
src_bgs = [CARD_BLUE_BG, CARD_GREEN_BG]
src_accents = [NAVY, GREEN]
for i, src in enumerate(sources):
    x = TABLE_X + i * (src_card_w + 0.25)
    add_dashboard_card(
        slide, x, src_y, src_card_w, src_h, src_icons[i % 2], src["name"],
        [
            f'Engine: {src["engine"]} (v{src["version"]})',
            f'Connector: {src["connector"]}',
            f'Auth: {src["auth"]}',
            'Status: TBD',
        ],
        bg=src_bgs[i % 2], accent=src_accents[i % 2],
    )

# ===========================================================================
# SLIDE 10 — POV Client Applications (2 pastel cards: PRISM / SAP BI)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POV Client Applications", "BI consumers connecting to the unified view via Starburst JDBC",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
bi_clients = spec["bi_clients"]

bi_card_w = (TABLE_W - 0.25) / 2
bi_y = 1.15
bi_h = 2.1
bi_icons = ["📊", "📈"]
bi_bgs = [CARD_BLUE_BG, CARD_PURPLE_BG]
bi_accents = [NAVY, CARD_PURPLE_TXT]
for i, bic in enumerate(bi_clients):
    protocol = bic["protocol"]
    protocol_disp = "JDBC (TBD)" if protocol == "TBD/JDBC" else protocol
    x = TABLE_X + i * (bi_card_w + 0.25)
    add_dashboard_card(
        slide, x, bi_y, bi_card_w, bi_h, bi_icons[i % 2], bic["name"],
        [
            f'Protocol: {protocol_disp}',
            f'Driver: {bic["driver"]}',
            'Security: TBD',
            'Status: TBD',
        ],
        bg=bi_bgs[i % 2], accent=bi_accents[i % 2],
    )

# ===========================================================================
# SLIDE 11 — Section: Test Cases
# ===========================================================================
add_section_slide("Test Cases")

# ===========================================================================
# SLIDE 12 — TC Summary (7 pastel row-cards: ref badge + domain + scenario)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Test Case Summary", "Phase 1 scope — T01 through T07",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
tests = spec["tests"]

row_top = 1.15
row_gap = 0.06
n_tests = len(tests)
tc_row_h = (5.2 - row_top - (n_tests - 1) * row_gap) / n_tests
for i, t in enumerate(tests):
    ry = row_top + i * (tc_row_h + row_gap)
    bg = CARD_BLUE_BG if i % 2 == 0 else WHITE
    _round_rect(slide, TABLE_X, ry, TABLE_W, tc_row_h, bg, radius=0.15)
    d = min(tc_row_h - 0.1, 0.4)
    add_ref_badge(slide, TABLE_X + 0.12, ry + (tc_row_h - d) / 2, d, t["ref"])
    domain_x = TABLE_X + 0.12 + d + 0.14
    domain_w = 1.5
    domain_tb = slide.shapes.add_textbox(Inches(domain_x), Inches(ry), Inches(domain_w), Inches(tc_row_h))
    dtf = domain_tb.text_frame
    dtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    dp = dtf.paragraphs[0]
    dr = dp.add_run()
    dr.text = t["domain"]
    dr.font.bold = True
    dr.font.size = Pt(9.5)
    dr.font.name = 'Calibri'
    dr.font.color.rgb = rgb(NAVY)
    name_x = domain_x + domain_w + 0.1
    name_tb = slide.shapes.add_textbox(Inches(name_x), Inches(ry), Inches(TABLE_X + TABLE_W - name_x - 0.12), Inches(tc_row_h))
    ntf = name_tb.text_frame
    ntf.word_wrap = True
    ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
    np_ = ntf.paragraphs[0]
    nr = np_.add_run()
    nr.text = t["name"]
    nr.font.size = Pt(9.5)
    nr.font.name = 'Calibri'
    nr.font.color.rgb = rgb(DARK)

# ===========================================================================
# SLIDES 13-19 — TC detail slides T01-T07
# One unified card layout per test: header (ref badge + domain pill + name),
# then three pastel section cards (Description, Value, Criteria), then a
# small pass/fail pill row.
# ===========================================================================
DOMAIN_STYLE = {
    "Installation": (NAVY, CARD_BLUE_BG),
    "Connectivity": (GREEN, CARD_GREEN_BG),
    "Catalog": (CARD_PURPLE_TXT, CARD_PURPLE_BG),
    "Federation": (ORANGE, CARD_ORANGE_BG),
    "BI Client": (NAVY, CARD_BLUE_BG),
}

for t in tests:
    slide = prs.slides.add_slide(TITLE_LAYOUT)
    add_dashboard_title(slide, t["name"], None,
                         badge_text="Project: RADAR / CACIB", badge_color=GREEN, title_size=16)

    domain_accent, domain_bg = DOMAIN_STYLE.get(t["domain"], (NAVY, CARD_BLUE_BG))

    y = 0.76
    header_h = 0.4
    d = 0.36
    add_ref_badge(slide, TABLE_X, y + (header_h - d) / 2, d, t["ref"])
    add_pill(slide, TABLE_X + d + 0.12, y + (header_h - 0.28) / 2, 1.5, 0.28, t["domain"], domain_accent, WHITE)
    y += header_h + 0.08

    usable_w = TABLE_W - 0.3
    steps = split_numbered(t["description"])
    desc_h = 0.29 + est_card_content_h(steps, usable_w)
    add_section_card(slide, TABLE_X, y, TABLE_W, desc_h, "Test Description / Instructions",
                      NAVY, CARD_BLUE_BG, steps, size=9)
    y += desc_h + 0.08

    value_h = 0.29 + est_card_content_h([t["value"]], usable_w)
    add_section_card(slide, TABLE_X, y, TABLE_W, value_h, "Value Statement",
                      CARD_PURPLE_TXT, CARD_PURPLE_BG, [t["value"]], size=9)
    y += value_h + 0.08

    bullets = t["criteria"]
    criteria_h = 0.29 + est_card_content_h(bullets, usable_w)
    add_section_card(slide, TABLE_X, y, TABLE_W, criteria_h, "Success Criteria",
                      GREEN, CARD_GREEN_BG, bullets, bullet_prefix="✓  ", size=9)
    y += criteria_h + 0.1

    footer_h = 0.3
    add_textbox(slide, TABLE_X, y, 3.0, footer_h, ["Criteria Passed?"], size=10, bold=True, color=NAVY)
    pill_w = 1.2
    add_pill(slide, TABLE_X + TABLE_W - 2 * pill_w - 0.15, y, pill_w, footer_h, "☐ Yes", GREEN, WHITE)
    add_pill(slide, TABLE_X + TABLE_W - pill_w, y, pill_w, footer_h, "☐ No", GRAY_TEXT, WHITE)

# ===========================================================================
# SECTION: Timeline
# ===========================================================================
add_section_slide("Timeline")

# ===========================================================================
# Timeline slide
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "PoV Timeline", "5-week Phase 1 plan, from kick-off to Go/No-Go",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)
tl = spec["timeline"]

add_dashboard_banner(
    slide, 1.12, 0.42, "📅",
    f'{tl["start_date"]}  →  {tl["end_date"]}   ({tl["duration_weeks"]} weeks)',
)

milestones = [
    ("🚀", "Week 0", tl["milestones"]["week_0"]),
    ("⚙️", "Week 1", tl["milestones"]["week_1"]),
    ("▶️", "Weeks 2-N", tl["milestones"]["weeks_2_N"]),
    ("🏁", "End (Wk 5)", tl["milestones"]["end"]),
]
milestone_bgs = [CARD_BLUE_BG, CARD_GREEN_BG, CARD_ORANGE_BG, CARD_PURPLE_BG]
milestone_accents = [NAVY, GREEN, ORANGE, CARD_PURPLE_TXT]
n_m = len(milestones)
mbox_w = (TABLE_W - (n_m - 1) * 0.15) / n_m
y_box = 1.7
box_h = 2.7
for i, (icon, label, text) in enumerate(milestones):
    x = TABLE_X + i * (mbox_w + 0.15)
    _round_rect(slide, x, y_box, mbox_w, box_h, milestone_bgs[i], radius=0.08)
    _icon_circle(slide, x + (mbox_w - 0.4) / 2, y_box + 0.14, 0.4, icon, size=16)
    label_tb = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y_box + 0.6), Inches(mbox_w - 0.2), Inches(0.3))
    ltf = label_tb.text_frame
    lp = ltf.paragraphs[0]
    lp.alignment = PP_ALIGN.CENTER
    lr = lp.add_run()
    lr.text = label
    lr.font.bold = True
    lr.font.size = Pt(11)
    lr.font.name = 'Calibri'
    lr.font.color.rgb = rgb(milestone_accents[i])
    body_tb = slide.shapes.add_textbox(Inches(x + 0.14), Inches(y_box + 0.95), Inches(mbox_w - 0.28), Inches(box_h - 1.05))
    btf = body_tb.text_frame
    btf.word_wrap = True
    bp = btf.paragraphs[0]
    bp.line_spacing = 1.1
    br = bp.add_run()
    br.text = text
    br.font.size = Pt(8.5)
    br.font.name = 'Calibri'
    br.font.color.rgb = rgb(DARK)
    if i < n_m - 1:
        conn = slide.shapes.add_connector(1, Inches(x + mbox_w), Inches(y_box + box_h / 2),
                                           Inches(x + mbox_w + 0.15), Inches(y_box + box_h / 2))
        conn.line.color.rgb = rgb(ORANGE)
        conn.line.width = Pt(2)

# ===========================================================================
# Contacts slide (table)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Contacts", "Starburst team and CACIB / CAGIP stakeholders",
                     badge_text="Project: RADAR / CACIB", badge_color=GREEN)

contacts = spec["contacts"]
starburst_rows = [
    ("Pascal Gasp", "Solutions Architect", contacts["starburst_se"]["email"]),
    (contacts["starburst_ae"]["name"], "Account Executive", contacts["starburst_ae"]["email"]),
]
client_rows = [(c["name"], c["role"], c.get("email", "—")) for c in contacts["client"]]

y = 1.15
total_rows = 1 + len(starburst_rows) + len(client_rows)
table = add_table(slide, total_rows, 3, TABLE_X, y, TABLE_W, 0.32 + total_rows * 0.4)
set_col_widths(table, [2.6, 3.5, 2.91])
set_row_height(table, 0, 0.32)
for c, label in enumerate(["Name", "Role", "Email"]):
    set_cell(table, 0, c, label, bold=True, color=WHITE, bg=NAVY, align=PP_ALIGN.CENTER)

r = 1
for name, role, email in starburst_rows:
    set_row_height(table, r, 0.38)
    set_cell(table, r, 0, name, bold=True, color=NAVY, bg=LIGHT_BLUE_BG)
    set_cell(table, r, 1, role, color=NAVY, bg=LIGHT_BLUE_BG)
    set_cell(table, r, 2, email, color=NAVY, bg=LIGHT_BLUE_BG, size=9)
    r += 1

for i, (name, role, email) in enumerate(client_rows):
    set_row_height(table, r, 0.38)
    bg = LIGHTER_BLUE_BG if i % 2 == 0 else None
    set_cell(table, r, 0, name, bg=bg)
    set_cell(table, r, 1, role, bg=bg, size=9)
    set_cell(table, r, 2, email, bg=bg, size=8.5)
    r += 1

# ===========================================================================
# Save
# ===========================================================================
slide_count = len(prs.slides._sldIdLst)
prs.save(OUT_PATH)
print(f"Saved: {OUT_PATH}")
print(f"Total slides: {slide_count}")
