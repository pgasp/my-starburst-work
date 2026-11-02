#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate the CNAM / Matis POC Validation PPTX from poc-spec.json,
using the Starburst brand template.

Scope override (vs. the generic povdocument-create-builder template):
  - No BI Clients slide (bi_clients is empty — out of scope for this POC).
  - Security slide = Passeport (CNAM IAM/SSO) -> Starburst BIAC 1:1 group/role
    mapping. Explicitly NOT LDAP/Kerberos.
  - Timeline spans 2 weeks (not 3 days).
  - All text is in English.
"""
import json
import math
import re

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

BASE = "/Users/pascal.gasp/Documents/Obsidian/Work"
SPEC_PATH = f"{BASE}/account/CNAM/MATIS/poc-spec.json"
TEMPLATE_PATH = f"{BASE}/template/2025_Starburst_Brand_Template.pptx"
TODAY = "2026-10-07"
OUT_PATH = f"{BASE}/account/CNAM/MATIS/{TODAY} - POC Validation CNAM Matis.pptx"

BADGE_TEXT = "Project: CNAM / Matis"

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
    """Simulate real greedy word-wrap (break only at spaces) instead of a naive
    total-char-count / chars-per-line division — the naive version under-counts
    whenever a line's last word doesn't fit evenly, which previously caused
    several cards/cartouches to be sized too short for their actual wrapped
    text. Char width factor and margin are intentionally conservative (slightly
    wider than Calibri's real average) so the computed height errs on the side
    of too tall rather than too short."""
    if not text:
        return 1
    char_w_in = size_pt * 0.0072
    usable_w = max(width_in - 0.15, 0.3)
    max_chars = max(int(usable_w / char_w_in), 10)
    words = text.split()
    if not words:
        return 1
    lines = 1
    cur_len = 0
    for w in words:
        wlen = len(w)
        add_len = wlen if cur_len == 0 else cur_len + 1 + wlen
        if add_len > max_chars:
            lines += 1
            cur_len = wlen
        else:
            cur_len = add_len
    return lines


def est_block_lines(items, width_in, size_pt=9):
    return sum(est_lines(item, width_in, size_pt) for item in items)


def est_card_content_h(items, width_in, size_pt=9, line_h=0.175, min_h=0.3, max_h=2.6):
    lines = est_block_lines(items, width_in, size_pt)
    h = lines * line_h + max(len(items) - 1, 0) * 0.03 + 0.1
    return max(min_h, min(max_h, h))


def split_numbered(text):
    parts = re.split(r'(?=\d+\.\s)', text.strip())
    parts = [p.strip() for p in parts if p.strip()]
    return parts if parts else [text]


def rgb(hexstr):
    return RGBColor.from_string(hexstr)


def add_table(slide, rows, cols, x, y, w, h):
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

print(f"Layouts resolved -> COVER: {COVER_LAYOUT.name} | TITLE: {TITLE_LAYOUT.name} | SECTION: {SECTION_LAYOUT.name}")

# Strip sample/example slides shipped with the brand template.
xml_slides = prs.slides._sldIdLst
for sld in list(xml_slides):
    prs.part.drop_rel(sld.rId)
    xml_slides.remove(sld)


# ---------------------------------------------------------------------------
# Slide helpers
# ---------------------------------------------------------------------------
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
        run.font.color.rgb = rgb(color)
    return tb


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


def add_dashboard_title(slide, title_text, subtitle_text, badge_text=BADGE_TEXT, badge_color=GREEN, title_size=22):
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


def add_flow_box(slide, cx, y, w, h, title, subtitle=None, bg=CARD_BLUE_BG, accent=NAVY):
    """A single stage of a flow diagram: a rounded, bordered box centered at cx,
    with a bold title and optional smaller subtitle line(s) below it. Used to
    build real native-shape architecture diagrams (boxes + arrows) instead of
    monospace ASCII art."""
    x = cx - w / 2
    box = _round_rect(slide, x, y, w, h, bg, radius=0.08)
    box.line.color.rgb = rgb(accent)
    box.line.width = Pt(1.25)
    box.shadow.inherit = False

    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.06)
    tf.margin_bottom = Inches(0.06)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    r0 = p0.add_run()
    r0.text = title
    r0.font.bold = True
    r0.font.size = Pt(13)
    r0.font.name = 'Calibri'
    r0.font.color.rgb = rgb(accent)

    for line in ([subtitle] if isinstance(subtitle, str) else (subtitle or [])):
        p = tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = line
        r.font.size = Pt(9)
        r.font.name = 'Calibri'
        r.font.color.rgb = rgb(GRAY_TEXT)
    return box


def add_flow_arrow(slide, cx, y, h=0.3, label=None, color=GRAY_TEXT, arrow_w=0.22,
                    label_color=None):
    """A small downward block-arrow shape connecting two stacked flow boxes,
    with an optional italic annotation label to its right."""
    shp = slide.shapes.add_shape(
        MSO_SHAPE.DOWN_ARROW, Inches(cx - arrow_w / 2), Inches(y), Inches(arrow_w), Inches(h)
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(color)
    shp.line.fill.background()
    shp.shadow.inherit = False
    if label:
        lbl = slide.shapes.add_textbox(
            Inches(cx + arrow_w / 2 + 0.12), Inches(y + h / 2 - 0.13), Inches(TABLE_W - 2.2), Inches(0.3)
        )
        tf = lbl.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = label
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.name = 'Calibri'
        r.font.color.rgb = rgb(label_color or GRAY_TEXT)
    return shp


# ===========================================================================
# SLIDE 1 — Cover
# ===========================================================================
slide = prs.slides.add_slide(COVER_LAYOUT)
title_ph = slide.placeholders[0]
title_ph.text = "Starburst POC Validation — CNAM / Matis Project"
subtitle_ph = slide.placeholders[1]
subtitle_ph.text = f"Version 1.0 — {TODAY}"

# ===========================================================================
# SLIDE 2 — Section: Technical Requirements
# ===========================================================================
add_section_slide("Technical Requirements")

# ===========================================================================
# SLIDE 3 — Pain Points / Current vs Future (4 quadrants)
# Content strictly reflects the scope the task gave: this POC validates the
# Passeport <-> Starburst BIAC group/role mapping and masking pattern, it is
# NOT a data-connector evaluation.
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(
    slide, "Pain Points & Scope",
    "This POC validates identity/entitlement mapping — it is NOT a data-connector evaluation",
)

quad_w = (TABLE_W - 0.25) / 2
quad_h = 2.4
row1_y = 1.15
row2_y = row1_y + quad_h + 0.15

add_dashboard_card(
    slide, TABLE_X, row1_y, quad_w, quad_h, "⚠️", "Current Challenge",
    ["Passeport (IAM CNAM, SSO) manages user/group identity, but there is no "
     "validated pattern mapping Passeport groups to fine-grained data entitlements "
     "on the Starburst platform (BIAC roles, RLS/CLS)."],
    bg=CARD_ORANGE_BG, accent=ORANGE,
)
add_dashboard_card(
    slide, TABLE_X + quad_w + 0.25, row1_y, quad_w, quad_h, "🎯", "POC Objective",
    ["Validate a strict 1:1 mapping between a Passeport group and a Starburst "
     "BIAC role — simple case and a representative multi-group / multi-domain / "
     "multi-caisse case."],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X, row2_y, quad_w, quad_h, "🔒", "Masking Pattern",
    ["Validate secure views joining on a cleartext technical ID while exposing "
     "only masked/encrypted output, with EXECUTE on the decrypt UDF restricted "
     "via BIAC to an authorized population only."],
    bg=CARD_GREEN_BG, accent=GREEN,
)
add_dashboard_card(
    slide, TABLE_X + quad_w + 0.25, row2_y, quad_w, quad_h, "🚫", "Out of Scope",
    ["This is NOT an evaluation of data-source connectors. EDSM/Oracle is used "
     "as a secondary, representative source only — the focus is entitlement "
     "mapping and masking, not source breadth or query performance."],
    bg=CARD_PURPLE_BG, accent=CARD_PURPLE_TXT,
)

def add_flow_row(slide, cx_center, y, labels, item_w, h, bg, accent, gap=0.22, subtitles=None):
    """A row of N flow boxes centered around cx_center — used to represent
    several parallel data sources (e.g. multiple Oracle databases)."""
    n = len(labels)
    total_w = n * item_w + (n - 1) * gap
    start_cx = cx_center - total_w / 2 + item_w / 2
    for i, label in enumerate(labels):
        cx = start_cx + i * (item_w + gap)
        sub = subtitles[i] if subtitles else None
        add_flow_box(slide, cx, y, item_w, h, label, sub, bg=bg, accent=accent)


# ===========================================================================
# SLIDE 4 — Current Architecture (native shape flow diagram — boxes + arrows,
# no ASCII art). Reflects the actual current process: separate authenticated
# connections to each Oracle database, manual/siloed extraction per source,
# then a batch job aggregates and makes the data available.
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Current Architecture",
                     "Separate connections to each Oracle database, aggregated by a batch job")

flow_cx = TABLE_X + TABLE_W / 2
box_w = 3.6
y = 1.3

add_flow_row(slide, flow_cx, y, ["Oracle DB 1", "Oracle DB 2", "Oracle DB 3"],
             item_w=2.0, h=0.55, bg=CARD_BLUE_BG, accent=NAVY)
y += 0.55
add_flow_arrow(slide, flow_cx, y, h=0.32, label="Separate, siloed extraction per source — one authenticated connection each")
y += 0.32
add_flow_box(slide, flow_cx, y, box_w, 0.62, "Batch Job", "Scheduled aggregation of extracted data",
             bg=CARD_BLUE_BG, accent=NAVY)
y += 0.62
add_flow_arrow(slide, flow_cx, y, h=0.3, label="Scheduled, batch-driven output")
y += 0.3
add_flow_box(slide, flow_cx, y, box_w, 0.55, "Data Made Available", bg=CARD_BLUE_BG, accent=NAVY)
y += 0.55

add_textbox(
    slide, TABLE_X, y + 0.2, TABLE_W, 0.5,
    ["Each source is extracted separately; cross-source reconciliation and availability "
     "depend on the batch job's schedule, not on-demand querying."],
    size=10, color=DARK, align=PP_ALIGN.CENTER, line_spacing=1.1,
)

# ===========================================================================
# SLIDE 5 — Future Architecture (native shape flow diagram — boxes + arrows,
# no ASCII art). Starburst federates all Oracle sources through a single
# connection, reconciles data via SQL, and publishes the result as Iceberg
# tables or CSV — constrained by RLS (user perimeter) and Groups (profiles).
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Future Architecture",
                     "Starburst federates all Oracle sources — governed by RLS and Groups")

y = 1.05

add_flow_row(slide, flow_cx, y, ["Oracle DB 1", "Oracle DB 2", "Oracle DB 3"],
             item_w=2.0, h=0.5, bg=CARD_GREEN_BG, accent=GREEN)
y += 0.5
add_flow_arrow(slide, flow_cx, y, h=0.28, label="Single federated connection to all sources", color=GREEN)
y += 0.28
add_flow_box(slide, flow_cx, y, box_w + 0.5, 0.85, "Starburst",
             ["SQL queries reconcile data across all Oracle sources",
              "Constrained by RLS (user perimeter) and Groups (profile management)"],
             bg=CARD_GREEN_BG, accent=GREEN)
y += 0.85
add_flow_arrow(slide, flow_cx, y, h=0.28, label="Query result published as", color=GREEN)
y += 0.28
add_flow_row(slide, flow_cx, y, ["Iceberg Tables", "CSV Export"],
             item_w=2.2, h=0.55, bg=CARD_GREEN_BG, accent=GREEN, gap=0.3)
y += 0.55

add_textbox(
    slide, TABLE_X, y + 0.2, TABLE_W, 0.5,
    ["A single SQL layer replaces per-source extraction and batch aggregation — "
     "data is reconciled on demand and shared under consistent RLS/Group governance."],
    size=10, color=DARK, align=PP_ALIGN.CENTER, line_spacing=1.1,
)

# ===========================================================================
# SLIDE 6 — Passeport Plugin: how it works (the actual focus of this POC)
# 4 cards in a 2x2 grid (consolidated from an earlier 6-card layout that
# overflowed its cartouches — each card now has room for its full bullet
# text at the actual wrap width).
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Passeport Plugin — How It Works",
                     "The actual focus of this POC: one plugin resolving both groups and data perimeter")

pp_card_w = (TABLE_W - 0.25) / 2
pp_row_h = 2.0
pp_gap = 0.15
pp_y0 = 1.1

pp_cards = [
    ("🔌", "Single Plugin, One JAR", [
        "GroupProvider + custom UDF registered from the same Plugin class, sharing one classloader",
        "No inter-plugin coordination needed — avoids creating ~400 dedicated AD groups (one per profile x organization)",
    ], CARD_BLUE_BG, NAVY),
    ("🌐", "Group Provider -> Passeport API", [
        "Calls habilitations/{UPN}/{code_application} on every login",
        "Returns the code_pa list as Trino groups; writes upn -> perimetre into a shared in-process singleton (no SQL catalog, not persisted across restarts)",
    ], CARD_BLUE_BG, NAVY),
    ("🔐", "BIAC UDF + Row Filter", [
        "Custom UDF (e.g. matis_perimetre(upn)) reads the singleton for the current user",
        "Row filter: caisse IN (matis_perimetre(current_user)) — EXECUTE grant required on the UDF",
    ], CARD_GREEN_BG, GREEN),
    ("⚙️", "Configuration & Fail-Safe Behavior", [
        "Config parameters: code_application, Passeport endpoint (qualif/prod), cache TTL + flush UDF (15-minute revocation SLA)",
        "If Passeport is unavailable: empty group set returned (same as native LDAPGroupProvider) — deny-by-default via BIAC, no hard session failure",
    ], CARD_ORANGE_BG, ORANGE),
]

for i, (icon, title, bullets, bg, accent) in enumerate(pp_cards):
    col = i % 2
    row = i // 2
    cx = TABLE_X + col * (pp_card_w + 0.25)
    cy = pp_y0 + row * (pp_row_h + pp_gap)
    add_dashboard_card(slide, cx, cy, pp_card_w, pp_row_h, icon, title, bullets, bg=bg, accent=accent)

# ===========================================================================
# SLIDE 7 — Hardware Requirements (2 pastel cards: deploy + sizing) — all TBD
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Hardware Requirements", "To be confirmed with CNAM — values not yet defined at this stage")
infra = spec["infra"]
sizing = spec["sizing"]

hw_card_w = (TABLE_W - 0.25) / 2
hw_y = 1.15
hw_h = 2.9

add_dashboard_card(
    slide, TABLE_X, hw_y, hw_card_w, hw_h, "🖥️", "Deployment & Infrastructure",
    [
        f'K8s version: {infra["k8s_version"]}',
        f'Namespace: {infra["namespace"]}',
        f'Container registry: {infra["registry"]}',
        f'Object storage: {infra["object_storage"]}',
        f'Air-gapped: {infra["air_gapped"]}',
        f'Deployment template: {infra.get("deployment_template", "TBD")}',
        f'Notes: {infra["notes"]}',
    ],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + hw_card_w + 0.25, hw_y, hw_card_w, hw_h, "⚙️", "Cluster Sizing",
    [
        f'Coordinator: {sizing["coordinator"]}',
        f'Workers: {sizing["workers"]}',
        f'SDC: {sizing["sdc"]}',
        f'SEP version: {spec["sep_version"]}',
    ],
    bg=CARD_GREEN_BG, accent=GREEN,
)

banner_y = hw_y + hw_h + 0.15
add_dashboard_banner(
    slide, banner_y, 0.5, "🧩",
    "Infrastructure and sizing remain TBD — to be confirmed with CNAM before the POC starts.",
)

# ===========================================================================
# SLIDE 8 — POV Security: Passeport / BIAC (explicitly NOT LDAP/Kerberos)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POC Security", "Passeport (CNAM IAM) maps to Starburst BIAC — no LDAP/Kerberos")
sec = spec["security"]
passeport = sec["passeport"]

sec_card_w = (TABLE_W - 0.25) / 2
sec_y = 1.15
sec_h = 2.5

add_dashboard_card(
    slide, TABLE_X, sec_y, sec_card_w, sec_h, "🪪", "Passeport (IAM CNAM)",
    [
        f'Enabled: {passeport["enabled"]}',
        passeport["description"],
    ],
    bg=CARD_BLUE_BG, accent=NAVY,
)
add_dashboard_card(
    slide, TABLE_X + sec_card_w + 0.25, sec_y, sec_card_w, sec_h, "🚫", "LDAP / Kerberos",
    [
        f'LDAP enabled: {sec["ldap"]["enabled"]}',
        f'Kerberos enabled: {sec["kerberos"]["enabled"]}',
        "Not used on this POC — authentication and group mapping go exclusively "
        "through Passeport.",
    ],
    bg=CARD_ORANGE_BG, accent=ORANGE,
)

# ===========================================================================
# SLIDE 9 — POV Source Catalogs
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POC Source Catalogs", "Secondary sources, outside the main focus of the test")
sources = spec["sources"]

src_y = 1.15
src_h = 3.3
if len(sources) <= 1:
    cols = 1
else:
    cols = 2
src_card_w = TABLE_W if cols == 1 else (TABLE_W - 0.25) / cols

for i, src in enumerate(sources):
    col = i % cols
    row = i // cols
    card_x = TABLE_X + col * (src_card_w + 0.25)
    card_y = src_y + row * (src_h + 0.2)
    add_dashboard_card(
        slide, card_x, card_y, src_card_w, src_h, "🗄️", src["name"],
        [
            f'Engine: {src["engine"]} (version: {src["version"]})',
            f'Connector: {src["connector"]}',
            f'Auth: {src["auth"]}',
            f'Port: {src["port"]}',
            f'Notes: {src["notes"]}',
        ],
        bg=CARD_BLUE_BG, accent=NAVY,
    )

# ===========================================================================
# SLIDE 10 — Section: Test Cases
# ===========================================================================
add_section_slide("Test Cases")

# ===========================================================================
# SLIDE 11 — TC Summary
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Test Case Summary", "POC scope — T01 to T07")
tests = spec["tests"]

row_top = 1.15
row_gap = 0.08
n_tests = len(tests)
table_bottom = 5.4
tc_row_h = (table_bottom - row_top - (n_tests - 1) * row_gap) / n_tests
for i, t in enumerate(tests):
    ry = row_top + i * (tc_row_h + row_gap)
    bg = CARD_BLUE_BG if i % 2 == 0 else WHITE
    _round_rect(slide, TABLE_X, ry, TABLE_W, tc_row_h, bg, radius=0.1)
    d = min(tc_row_h - 0.14, 0.36)
    add_ref_badge(slide, TABLE_X + 0.12, ry + (tc_row_h - d) / 2, d, t["ref"])
    domain_x = TABLE_X + 0.12 + d + 0.14
    domain_w = 1.9
    domain_tb = slide.shapes.add_textbox(Inches(domain_x), Inches(ry), Inches(domain_w), Inches(tc_row_h))
    dtf = domain_tb.text_frame
    dtf.auto_size = MSO_AUTO_SIZE.NONE
    dtf.word_wrap = True
    dtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    dtf.margin_left = dtf.margin_right = Inches(0.03)
    dtf.margin_top = dtf.margin_bottom = 0
    dp = dtf.paragraphs[0]
    dr = dp.add_run()
    dr.text = t["domain"]
    dr.font.bold = True
    dr.font.size = Pt(8.5)
    dr.font.name = 'Calibri'
    dr.font.color.rgb = rgb(NAVY)
    name_x = domain_x + domain_w + 0.1
    name_tb = slide.shapes.add_textbox(Inches(name_x), Inches(ry), Inches(TABLE_X + TABLE_W - name_x - 0.12), Inches(tc_row_h))
    ntf = name_tb.text_frame
    ntf.auto_size = MSO_AUTO_SIZE.NONE
    ntf.word_wrap = True
    ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ntf.margin_left = ntf.margin_right = Inches(0.03)
    ntf.margin_top = ntf.margin_bottom = 0
    np_ = ntf.paragraphs[0]
    nr = np_.add_run()
    nr.text = t["name"]
    nr.font.size = Pt(9.5)
    nr.font.name = 'Calibri'
    nr.font.color.rgb = rgb(DARK)

# ===========================================================================
# SLIDES 12-18 — TC detail slides T01-T07
# ===========================================================================
DOMAIN_STYLE = {
    "Security/GroupMapping": (NAVY, CARD_BLUE_BG),
    "Security/Masking": (ORANGE, CARD_ORANGE_BG),
    "Operations": (GREEN, CARD_GREEN_BG),
}

for t in tests:
    slide = prs.slides.add_slide(TITLE_LAYOUT)
    add_dashboard_title(slide, t["name"], None, title_size=16)

    domain_accent, domain_bg = DOMAIN_STYLE.get(t["domain"], (NAVY, CARD_BLUE_BG))

    y = 0.76
    header_h = 0.4
    d = 0.36
    add_ref_badge(slide, TABLE_X, y + (header_h - d) / 2, d, t["ref"])
    add_pill(slide, TABLE_X + d + 0.12, y + (header_h - 0.28) / 2, 2.2, 0.28, t["domain"], domain_accent, WHITE)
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

    criteria_text = t["criteria"]
    bullets = [criteria_text] if isinstance(criteria_text, str) else criteria_text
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
# Timeline slide (2 weeks, from kickoff to final review)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "POC Timeline", "2-week plan, from kickoff to final review")
tl = spec["timeline"]

add_dashboard_banner(
    slide, 1.12, 0.42, "📅",
    f'{tl["start_date"]}  ->  {tl["end_date"]}   ({tl["duration_weeks"]} weeks)',
)

milestones = [
    ("🚀", "Week 1 — Oct 21-23", tl["milestones"]["week_1"]),
    ("🏁", "Week 2 — Oct 26-30", tl["milestones"]["week_2"]),
]
milestone_bgs = [CARD_BLUE_BG, CARD_GREEN_BG]
milestone_accents = [NAVY, GREEN]
n_m = len(milestones)
mbox_w = (TABLE_W - (n_m - 1) * 0.15) / n_m
y_box = 1.7
box_h = 3.1
for i, (icon, label, text) in enumerate(milestones):
    x = TABLE_X + i * (mbox_w + 0.15)
    _round_rect(slide, x, y_box, mbox_w, box_h, milestone_bgs[i], radius=0.08)
    _icon_circle(slide, x + (mbox_w - 0.4) / 2, y_box + 0.14, 0.4, icon, size=16)
    label_tb = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y_box + 0.6), Inches(mbox_w - 0.2), Inches(0.4))
    ltf = label_tb.text_frame
    ltf.word_wrap = True
    lp = ltf.paragraphs[0]
    lp.alignment = PP_ALIGN.CENTER
    lr = lp.add_run()
    lr.text = label
    lr.font.bold = True
    lr.font.size = Pt(11)
    lr.font.name = 'Calibri'
    lr.font.color.rgb = rgb(milestone_accents[i])
    body_tb = slide.shapes.add_textbox(Inches(x + 0.14), Inches(y_box + 1.05), Inches(mbox_w - 0.28), Inches(box_h - 1.15))
    btf = body_tb.text_frame
    btf.word_wrap = True
    bp = btf.paragraphs[0]
    bp.line_spacing = 1.1
    br = bp.add_run()
    br.text = text
    br.font.size = Pt(9.5)
    br.font.name = 'Calibri'
    br.font.color.rgb = rgb(DARK)
    if i < n_m - 1:
        conn = slide.shapes.add_connector(1, Inches(x + mbox_w), Inches(y_box + box_h / 2),
                                           Inches(x + mbox_w + 0.15), Inches(y_box + box_h / 2))
        conn.line.color.rgb = rgb(ORANGE)
        conn.line.width = Pt(2)

# ===========================================================================
# Contacts slide (table) — no Integrator row (TBD, no third party on this POC)
# ===========================================================================
slide = prs.slides.add_slide(TITLE_LAYOUT)
add_dashboard_title(slide, "Contacts", "Starburst team and CNAM stakeholders")

contacts = spec["contacts"]
starburst_rows = [
    (contacts["starburst_se"]["name"], "Solutions Architect", contacts["starburst_se"]["email"]),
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
