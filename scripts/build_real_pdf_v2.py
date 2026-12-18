#!/usr/bin/env python3
"""
Builds v2 of the REAL, COMPLETE, ZERO-SHRINK, INTERLEAVED-Q&A Persian A4 PDF:
  public/fasl9-physics8.pdf
Key upgrades over v1:
  - NO shrinking large pages into 2x2 or 2x1 grids! Every teacher page, infographic,
    formula card, handwritten note, answer sheet, and test page gets its FULL A4 page.
  - Pure vector Persian typeset sections (Cairo + Pango + Noto Kufi/Sans Arabic) with:
      * 12 Core Formulas Cheat Sheet + source error corrections + Triboelectric Series
      * Complete extracted text & verified answers from ALL Telegram screenshots & photos
        (P11+P131, P132 [4241], P63+P136 [4442], P139+P137 [5e13], P64, P67, P62, P84)
      * ALL 145 Descriptive Questions interleaved as: Question -> Verified Answer right below
      * ALL 124 MCQs interleaved as: Question -> Options -> Verified Answer + Explanation right below
  - Dynamic multi-page Table of Contents with exact real page numbers.
  - Full audit confirming every single source page 1..190 is accounted for.
"""
import ctypes
import json
import math
import os
import subprocess

SRC_PDF = "public/assets/aistudio/ilovepdf_merged_42d94904.pdf"
OUT_PDF = "public/fasl9-physics8.pdf"
BOOK_JSON = "/tmp/book_data.json"
WORK = "/tmp/fasl9_v2"

A4_W = 595.28
A4_H = 841.89

os.makedirs(f"{WORK}/pages", exist_ok=True)
os.makedirs(f"{WORK}/imgs", exist_ok=True)

with open(BOOK_JSON, "r", encoding="utf-8") as f:
    DATA = json.load(f)

# ---------------------------------------------------------------------------
# Cairo + Pango pure-vector Persian RTL bindings
# ---------------------------------------------------------------------------
cairo = ctypes.CDLL("libcairo.so.2")
pango = ctypes.CDLL("libpango-1.0.so.0")
pc = ctypes.CDLL("libpangocairo-1.0.so.0")
gobj = ctypes.CDLL("libgobject-2.0.so.0")

cairo.cairo_pdf_surface_create.restype = ctypes.c_void_p
cairo.cairo_pdf_surface_create.argtypes = [ctypes.c_char_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_create.restype = ctypes.c_void_p
cairo.cairo_create.argtypes = [ctypes.c_void_p]
cairo.cairo_destroy.argtypes = [ctypes.c_void_p]
cairo.cairo_surface_destroy.argtypes = [ctypes.c_void_p]
cairo.cairo_show_page.argtypes = [ctypes.c_void_p]
cairo.cairo_save.argtypes = [ctypes.c_void_p]
cairo.cairo_restore.argtypes = [ctypes.c_void_p]
cairo.cairo_set_source_rgb.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double]
cairo.cairo_set_source_rgba.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double]
cairo.cairo_rectangle.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double]
cairo.cairo_fill.argtypes = [ctypes.c_void_p]
cairo.cairo_stroke.argtypes = [ctypes.c_void_p]
cairo.cairo_set_line_width.argtypes = [ctypes.c_void_p, ctypes.c_double]
cairo.cairo_move_to.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_line_to.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_arc.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double]
cairo.cairo_scale.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_translate.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_rotate.argtypes = [ctypes.c_void_p, ctypes.c_double]
cairo.cairo_new_path.argtypes = [ctypes.c_void_p]
cairo.cairo_image_surface_create_from_png.restype = ctypes.c_void_p
cairo.cairo_image_surface_create_from_png.argtypes = [ctypes.c_char_p]
cairo.cairo_image_surface_get_width.restype = ctypes.c_int
cairo.cairo_image_surface_get_width.argtypes = [ctypes.c_void_p]
cairo.cairo_image_surface_get_height.restype = ctypes.c_int
cairo.cairo_image_surface_get_height.argtypes = [ctypes.c_void_p]
cairo.cairo_set_source_surface.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
cairo.cairo_paint.argtypes = [ctypes.c_void_p]

pc.pango_cairo_create_layout.restype = ctypes.c_void_p
pc.pango_cairo_create_layout.argtypes = [ctypes.c_void_p]
pc.pango_cairo_show_layout.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
pango.pango_layout_get_context.restype = ctypes.c_void_p
pango.pango_layout_get_context.argtypes = [ctypes.c_void_p]
pango.pango_context_set_base_dir.argtypes = [ctypes.c_void_p, ctypes.c_int]
pango.pango_font_description_from_string.restype = ctypes.c_void_p
pango.pango_font_description_from_string.argtypes = [ctypes.c_char_p]
pango.pango_font_description_free.argtypes = [ctypes.c_void_p]
pango.pango_layout_set_font_description.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
pango.pango_layout_set_width.argtypes = [ctypes.c_void_p, ctypes.c_int]
pango.pango_layout_set_alignment.argtypes = [ctypes.c_void_p, ctypes.c_int]
pango.pango_layout_set_text.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
pango.pango_layout_set_line_spacing.argtypes = [ctypes.c_void_p, ctypes.c_float]
pango.pango_layout_get_pixel_size.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
gobj.g_object_unref.argtypes = [ctypes.c_void_p]

PANGO_SCALE = 1024
ALIGN_LEFT, ALIGN_CENTER, ALIGN_RIGHT = 0, 1, 2
DIR_LTR, DIR_RTL = 0, 1
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def to_fa(n):
    return str(n).translate(FA_DIGITS)

def hex_rgb(h):
    h = h.lstrip("#")
    return int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0

def set_rgb(cr, h, a=None):
    r, g, b = hex_rgb(h)
    if a is None:
        cairo.cairo_set_source_rgb(cr, r, g, b)
    else:
        cairo.cairo_set_source_rgba(cr, r, g, b, a)

def rounded_rect(cr, x, y, w, h, r):
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, x + w - r, y + r, r, -math.pi / 2, 0)
    cairo.cairo_arc(cr, x + w - r, y + h - r, r, 0, math.pi / 2)
    cairo.cairo_arc(cr, x + r, y + h - r, r, math.pi / 2, math.pi)
    cairo.cairo_arc(cr, x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cairo.cairo_arc(cr, x + w - r, y + r, r, -math.pi / 2, -math.pi / 2)

def measure_text(cr, text, width, font_str, align=ALIGN_RIGHT, direction=DIR_RTL, line_spacing=1.2):
    layout = pc.pango_cairo_create_layout(cr)
    ctx = pango.pango_layout_get_context(layout)
    pango.pango_context_set_base_dir(ctx, direction)
    fd = pango.pango_font_description_from_string(font_str.encode("utf-8"))
    pango.pango_layout_set_font_description(layout, fd)
    pango.pango_layout_set_width(layout, int(width * PANGO_SCALE))
    pango.pango_layout_set_alignment(layout, align)
    pango.pango_layout_set_line_spacing(layout, ctypes.c_float(line_spacing))
    pango.pango_layout_set_text(layout, text.encode("utf-8"), -1)
    w, h = ctypes.c_int(), ctypes.c_int()
    pango.pango_layout_get_pixel_size(layout, ctypes.byref(w), ctypes.byref(h))
    pango.pango_font_description_free(fd)
    gobj.g_object_unref(layout)
    return w.value, h.value

def draw_text(cr, text, x, y, width, font_str, color_hex, align=ALIGN_RIGHT, direction=DIR_RTL, line_spacing=1.2):
    layout = pc.pango_cairo_create_layout(cr)
    ctx = pango.pango_layout_get_context(layout)
    pango.pango_context_set_base_dir(ctx, direction)
    fd = pango.pango_font_description_from_string(font_str.encode("utf-8"))
    pango.pango_layout_set_font_description(layout, fd)
    pango.pango_layout_set_width(layout, int(width * PANGO_SCALE))
    pango.pango_layout_set_alignment(layout, align)
    pango.pango_layout_set_line_spacing(layout, ctypes.c_float(line_spacing))
    pango.pango_layout_set_text(layout, text.encode("utf-8"), -1)
    w, h = ctypes.c_int(), ctypes.c_int()
    pango.pango_layout_get_pixel_size(layout, ctypes.byref(w), ctypes.byref(h))
    set_rgb(cr, color_hex)
    cairo.cairo_move_to(cr, x, y)
    pc.pango_cairo_show_layout(cr, layout)
    pango.pango_font_description_free(fd)
    gobj.g_object_unref(layout)
    return w.value, h.value

def draw_running_chrome(cr, section_label, page_num, total_pages, subtitle=None):
    set_rgb(cr, "#1E3A8A")
    cairo.cairo_rectangle(cr, 26, 24, A4_W - 52, 1.3)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W - 92, 23.4, 66, 2.5)
    cairo.cairo_fill(cr)
    draw_text(cr, "فصل نه فیزیک هشتم", A4_W - 190, 6.5, 164, "Noto Kufi Arabic Bold 7.2", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.0)
    hdr_left = f"{section_label}" + (f" · {subtitle}" if subtitle else "")
    if len(hdr_left) > 80:
        hdr_left = hdr_left[:78] + "…"
    draw_text(cr, hdr_left, 26, 7.6, 378, "Noto Sans Arabic 6.2", "#57534E", ALIGN_LEFT, DIR_RTL, 1.0)
    set_rgb(cr, "#D6D3D1")
    cairo.cairo_rectangle(cr, 26, A4_H - 27, A4_W - 52, 0.7)
    cairo.cairo_fill(cr)
    draw_text(cr, f"صفحه {to_fa(page_num)} از {to_fa(total_pages)}", 26, A4_H - 22.5, 140, "Noto Sans Arabic Bold 7.2", "#1E3A8A", ALIGN_LEFT, DIR_RTL, 1.0)
    draw_text(cr, "ساخته شده توسط ماهان همتا (Mahan Hamta)  ·  فصل نه فیزیک هشتم",
              A4_W - 410, A4_H - 22, 384, "Noto Sans Arabic Bold 6.7", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.0)

def place_png_fit(cr, png_path, x, y, box_w, box_h, border_color=None, pad=0, bg_hex=None):
    if bg_hex:
        set_rgb(cr, bg_hex)
        cairo.cairo_rectangle(cr, x, y, box_w, box_h)
        cairo.cairo_fill(cr)
    if border_color:
        set_rgb(cr, border_color)
        cairo.cairo_set_line_width(cr, 0.8)
        cairo.cairo_rectangle(cr, x, y, box_w, box_h)
        cairo.cairo_stroke(cr)
    surf = cairo.cairo_image_surface_create_from_png(png_path.encode("utf-8"))
    iw = cairo.cairo_image_surface_get_width(surf)
    ih = cairo.cairo_image_surface_get_height(surf)
    if iw > 0 and ih > 0:
        avail_w = max(1, box_w - 2 * pad)
        avail_h = max(1, box_h - 2 * pad)
        scale = min(avail_w / iw, avail_h / ih)
        dw, dh = iw * scale, ih * scale
        ox = x + (box_w - dw) / 2.0
        oy = y + (box_h - dh) / 2.0
        cairo.cairo_save(cr)
        cairo.cairo_translate(cr, ox, oy)
        cairo.cairo_scale(cr, scale, scale)
        cairo.cairo_set_source_surface(cr, surf, 0, 0)
        cairo.cairo_paint(cr)
        cairo.cairo_restore(cr)
    cairo.cairo_surface_destroy(surf)

# Helper: measure Cairo surface without outputting PDF (for dynamic pagination!)
_SCRATCH_SURF = cairo.cairo_pdf_surface_create(f"{WORK}/_scratch.pdf".encode("utf-8"), A4_W, A4_H)
_SCRATCH_CR = cairo.cairo_create(_SCRATCH_SURF)

def render_src_png(src_page, dpi=135, trim=False):
    out_png = f"{WORK}/imgs/p{src_page:03d}_{dpi}{'_t' if trim else ''}.png"
    if os.path.exists(out_png):
        return out_png
    raw = f"{WORK}/imgs/p{src_page:03d}_{dpi}.png"
    if not os.path.exists(raw):
        subprocess.run([
            "gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER",
            "-sDEVICE=png16m", f"-r{dpi}",
            f"-dFirstPage={src_page}", f"-dLastPage={src_page}",
            f"-sOutputFile={raw}", SRC_PDF
        ], check=True)
    if trim:
        subprocess.run([
            "convert", raw, "-fuzz", "6%", "-trim", "+repage",
            "-bordercolor", "#FFFFFF", "-border", "8x8", out_png
        ], check=True)
        return out_png
    return raw

# ---------------------------------------------------------------------------
# Pure-vector flowing card-page builders (auto-paginated!)
# ---------------------------------------------------------------------------
def build_flow_pdf(cards, header_title, header_sub, sec_label, start_page_num, total_pages_holder, out_prefix):
    """
    cards: list of dicts with:
      - measure(cr, inner_w) -> total_h
      - draw(cr, x, y, inner_w, h)
    Returns list of generated PDF paths and page count.
    """
    left = 30
    w = A4_W - 2 * left
    top_cont = 56
    bottom = A4_H - 36
    gap = 9

    _, m_ht = measure_text(_SCRATCH_CR, header_title, w, "Noto Kufi Arabic Bold 10.6", ALIGN_RIGHT, DIR_RTL, 1.1)
    first_rule_y = 31 + m_ht + 6
    if header_sub:
        _, m_hs = measure_text(_SCRATCH_CR, header_sub, w, "Noto Sans Arabic 7.4", ALIGN_RIGHT, DIR_RTL, 1.15)
        first_rule_y = 31 + m_ht + 3 + m_hs + 6
    top_first = max(first_rule_y + 9, 76)

    pages_cards = []
    cur = []
    y = top_first
    for card in cards:
        ch = card["measure"](_SCRATCH_CR, w)
        if cur and y + ch > bottom:
            pages_cards.append(cur)
            cur = []
            y = top_cont
        cur.append((card, y, ch))
        y += ch + gap
    if cur:
        pages_cards.append(cur)

    out_paths = []
    for i, items in enumerate(pages_cards):
        pnum = start_page_num + i
        out_p = f"{out_prefix}_{i+1:02d}.pdf"
        surf = cairo.cairo_pdf_surface_create(out_p.encode("utf-8"), A4_W, A4_H)
        cr = cairo.cairo_create(surf)
        set_rgb(cr, "#FFFFFF")
        cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
        cairo.cairo_fill(cr)
        draw_running_chrome(cr, sec_label, pnum, total_pages_holder, header_title)

        if i == 0:
            _, hh_t = draw_text(cr, header_title, left, 31, w, "Noto Kufi Arabic Bold 10.6", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
            if header_sub:
                draw_text(cr, header_sub, left, 31 + hh_t + 3, w, "Noto Sans Arabic 7.4", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.15)
            set_rgb(cr, "#D9A441")
            cairo.cairo_rectangle(cr, left, first_rule_y, w, 1.2)
            cairo.cairo_fill(cr)
        else:
            draw_text(cr, f"{header_title} (ادامه)", left, 32, w, "Noto Kufi Arabic Bold 9.8", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.1)
            set_rgb(cr, "#E5E7EB")
            cairo.cairo_rectangle(cr, left, 49, w, 0.8)
            cairo.cairo_fill(cr)

        for card, cy, ch in items:
            card["draw"](cr, left, cy, w, ch)

        cairo.cairo_show_page(cr)
        cairo.cairo_destroy(cr)
        cairo.cairo_surface_destroy(surf)
        out_paths.append(out_p)
    return out_paths

# ---------------------------------------------------------------------------
# Card Factories
# ---------------------------------------------------------------------------
def make_group_banner_card(title, subtitle=None, accent="#0F2557"):
    def measure(cr, w):
        return 34 if subtitle else 24
    def draw(cr, x, y, w, h):
        set_rgb(cr, accent)
        rounded_rect(cr, x, y, w, h, 4)
        cairo.cairo_fill(cr)
        draw_text(cr, title, x + 10, y + 4.5, w - 20, "Noto Kufi Arabic Bold 9.0", "#FFFFFF", ALIGN_RIGHT, DIR_RTL, 1.05)
        if subtitle:
            draw_text(cr, subtitle, x + 10, y + 20, w - 20, "Noto Sans Arabic 6.8", "#FDE68A", ALIGN_RIGHT, DIR_RTL, 1.05)
    return {"measure": measure, "draw": draw}

def make_note_card(title, body, tone="info"):
    bg, border, title_c = {
        "info": ("#F0F9FF", "#7DD3FC", "#0369A1"),
        "tip": ("#ECFDF5", "#6EE7B7", "#047857"),
        "warn": ("#FFFBEB", "#FCD34D", "#92400E"),
        "slate": ("#F8F6F1", "#D6D3D1", "#1E3A8A"),
    }[tone]
    def measure(cr, w):
        _, th = measure_text(cr, title, w - 22, "Noto Kufi Arabic Bold 8.4", ALIGN_RIGHT, DIR_RTL, 1.1)
        _, bh = measure_text(cr, body, w - 22, "Noto Sans Arabic 7.7", ALIGN_RIGHT, DIR_RTL, 1.18)
        return 8 + th + 4 + bh + 9
    def draw(cr, x, y, w, h):
        set_rgb(cr, bg)
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_fill(cr)
        set_rgb(cr, border)
        cairo.cairo_set_line_width(cr, 0.9)
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_stroke(cr)
        _, th = draw_text(cr, title, x + 11, y + 7, w - 22, "Noto Kufi Arabic Bold 8.4", title_c, ALIGN_RIGHT, DIR_RTL, 1.1)
        draw_text(cr, body, x + 11, y + 7 + th + 4, w - 22, "Noto Sans Arabic 7.7", "#1C1917", ALIGN_RIGHT, DIR_RTL, 1.18)
    return {"measure": measure, "draw": draw}

def make_formula_card(idx, f):
    vars_txt = "  |  ".join(
        f"{v['symbol']}: {v['meaning']}" + (f" ({v['unit']})" if v.get("unit") else "")
        for v in f["variables"]
    )
    def measure(cr, w):
        _, vh = measure_text(cr, vars_txt, w - 180, "Noto Sans Arabic 7.4", ALIGN_RIGHT, DIR_RTL, 1.15)
        tip_h = 0
        if f.get("tip"):
            _, th = measure_text(cr, f"نکته: {f['tip']}", w - 22, "Noto Sans Arabic 7.0", ALIGN_RIGHT, DIR_RTL, 1.1)
            tip_h = th + 6
        return max(44, 22 + vh + tip_h + 10)
    def draw(cr, x, y, w, h):
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#CBD5E1")
        cairo.cairo_set_line_width(cr, 0.75)
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_stroke(cr)
        # Left expression pill box (pure LTR!)
        set_rgb(cr, "#EEF2FF")
        rounded_rect(cr, x + 8, y + 8, 152, 28, 4)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#93C5FD")
        cairo.cairo_set_line_width(cr, 0.7)
        rounded_rect(cr, x + 8, y + 8, 152, 28, 4)
        cairo.cairo_stroke(cr)
        draw_text(cr, f["expression"], x + 12, y + 14.5, 144, "DejaVu Sans Bold 9.2", "#1E3A8A", ALIGN_CENTER, DIR_LTR, 1.0)
        # Right title & variables
        draw_text(cr, f"{to_fa(idx)}.  {f['title']}", x + 170, y + 6, w - 180, "Noto Kufi Arabic Bold 8.3", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.08)
        _, vh = draw_text(cr, vars_txt, x + 170, y + 23, w - 180, "Noto Sans Arabic 7.3", "#44403C", ALIGN_RIGHT, DIR_RTL, 1.15)
        if f.get("tip"):
            draw_text(cr, f"نکته: {f['tip']}", x + 11, y + max(39, 24 + vh + 3), w - 22, "Noto Sans Arabic 7.0", "#92400E", ALIGN_RIGHT, DIR_RTL, 1.1)
    return {"measure": measure, "draw": draw}

def make_descriptive_qa_card(q):
    hdr = f"سوال {to_fa(q['number'])}  ·  {q['group']}  ·  {q['topic']}"
    if q.get("sourceRef"):
        hdr += f"  ({q['sourceRef']})"
    qtext = q["text"]
    if q.get("subParts"):
        qtext += "\n" + "\n".join(q["subParts"])
    ans = q.get("answer") or ""
    def measure(cr, w):
        _, hh = measure_text(cr, hdr, w - 18, "Noto Sans Arabic Bold 6.9", ALIGN_RIGHT, DIR_RTL, 1.05)
        _, qh = measure_text(cr, qtext, w - 18, "Noto Sans Arabic Bold 7.9", ALIGN_RIGHT, DIR_RTL, 1.16)
        ah = 0
        if ans:
            _, a_m = measure_text(cr, f"پاسخ: {ans}", w - 26, "Noto Sans Arabic 7.5", ALIGN_RIGHT, DIR_RTL, 1.16)
            ah = a_m + 12
        return 6 + hh + 3 + qh + 5 + ah + 6
    def draw(cr, x, y, w, h):
        set_rgb(cr, "#FFFFFF")
        rounded_rect(cr, x, y, w, h, 4)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#D6D3D1")
        cairo.cairo_set_line_width(cr, 0.7)
        rounded_rect(cr, x, y, w, h, 4)
        cairo.cairo_stroke(cr)
        # Right color accent stripe
        set_rgb(cr, "#0F766E")
        cairo.cairo_rectangle(cr, x + w - 3.2, y, 3.2, h)
        cairo.cairo_fill(cr)
        _, hh = draw_text(cr, hdr, x + 9, y + 5, w - 18, "Noto Sans Arabic Bold 6.9", "#0F766E", ALIGN_RIGHT, DIR_RTL, 1.05)
        _, qh = draw_text(cr, qtext, x + 9, y + 5 + hh + 3, w - 18, "Noto Sans Arabic Bold 7.9", "#18181B", ALIGN_RIGHT, DIR_RTL, 1.16)
        if ans:
            ay = y + 5 + hh + 3 + qh + 5
            _, a_m = measure_text(cr, f"پاسخ: {ans}", w - 26, "Noto Sans Arabic 7.5", ALIGN_RIGHT, DIR_RTL, 1.16)
            set_rgb(cr, "#ECFDF5")
            rounded_rect(cr, x + 8, ay, w - 16, a_m + 8, 3.5)
            cairo.cairo_fill(cr)
            draw_text(cr, f"پاسخ: {ans}", x + 13, ay + 4, w - 26, "Noto Sans Arabic 7.5", "#065F46", ALIGN_RIGHT, DIR_RTL, 1.16)
    return {"measure": measure, "draw": draw}

def make_mcq_qa_card(m):
    hdr = f"تست {to_fa(m['number'])}  ·  {m['bank']}  ·  {m['topic']}"
    if m.get("sourceRef"):
        hdr += f"  ({m['sourceRef']})"
    opts = m["options"]
    corr = m.get("correctOption")
    exp = m.get("explanation") or ""
    ans_line = f"پاسخ صحیح: گزینه {to_fa(corr)}" + (f"  —  {exp}" if exp else "")
    opt_row_1 = f"{to_fa(1)}) {opts[0]}"
    opt_row_2 = f"{to_fa(2)}) {opts[1]}"
    opt_row_3 = f"{to_fa(3)}) {opts[2]}"
    opt_row_4 = f"{to_fa(4)}) {opts[3]}"

    def measure(cr, w):
        col_w = (w - 28) / 2.0
        _, hh = measure_text(cr, hdr, w - 18, "Noto Sans Arabic Bold 6.8", ALIGN_RIGHT, DIR_RTL, 1.05)
        _, qh = measure_text(cr, m["question"], w - 18, "Noto Sans Arabic Bold 7.8", ALIGN_RIGHT, DIR_RTL, 1.15)
        _, h1 = measure_text(cr, opt_row_1, col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
        _, h2 = measure_text(cr, opt_row_2, col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
        _, h3 = measure_text(cr, opt_row_3, col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
        _, h4 = measure_text(cr, opt_row_4, col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
        r1 = max(h1, h2) + 8
        r2 = max(h3, h4) + 8
        _, ah = measure_text(cr, ans_line, w - 26, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.14)
        return 6 + hh + 3 + qh + 5 + r1 + 4 + r2 + 5 + ah + 14

    def draw(cr, x, y, w, h):
        col_w = (w - 28) / 2.0
        set_rgb(cr, "#FFFFFF")
        rounded_rect(cr, x, y, w, h, 4)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#CBD5E1")
        cairo.cairo_set_line_width(cr, 0.7)
        rounded_rect(cr, x, y, w, h, 4)
        cairo.cairo_stroke(cr)
        set_rgb(cr, "#1E3A8A")
        cairo.cairo_rectangle(cr, x + w - 3.2, y, 3.2, h)
        cairo.cairo_fill(cr)

        _, hh = draw_text(cr, hdr, x + 9, y + 5, w - 18, "Noto Sans Arabic Bold 6.8", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.05)
        _, qh = draw_text(cr, m["question"], x + 9, y + 5 + hh + 3, w - 18, "Noto Sans Arabic Bold 7.8", "#18181B", ALIGN_RIGHT, DIR_RTL, 1.15)
        oy = y + 5 + hh + 3 + qh + 5
        pairs = [((1, opt_row_1), (2, opt_row_2)), ((3, opt_row_3), (4, opt_row_4))]
        for pair in pairs:
            _, ha = measure_text(cr, pair[0][1], col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
            _, hb = measure_text(cr, pair[1][1], col_w - 10, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.12)
            rh = max(ha, hb) + 8
            # RTL order: option 1 & 3 on RIGHT, option 2 & 4 on LEFT
            for col_idx, (num, otxt) in enumerate(pair):
                ox = x + w - 10 - col_w if col_idx == 0 else x + 10
                is_ok = (corr == num)
                set_rgb(cr, "#ECFDF5" if is_ok else "#FAFAF9")
                rounded_rect(cr, ox, oy, col_w, rh, 3)
                cairo.cairo_fill(cr)
                set_rgb(cr, "#10B981" if is_ok else "#E7E5E4")
                cairo.cairo_set_line_width(cr, 0.8 if is_ok else 0.5)
                rounded_rect(cr, ox, oy, col_w, rh, 3)
                cairo.cairo_stroke(cr)
                draw_text(cr, otxt, ox + 5, oy + 4, col_w - 10,
                          "Noto Sans Arabic Bold 7.2" if is_ok else "Noto Sans Arabic 7.2",
                          "#065F46" if is_ok else "#292524", ALIGN_RIGHT, DIR_RTL, 1.12)
            oy += rh + 4

        _, ah = measure_text(cr, ans_line, w - 26, "Noto Sans Arabic 7.2", ALIGN_RIGHT, DIR_RTL, 1.14)
        set_rgb(cr, "#EFF6FF")
        rounded_rect(cr, x + 8, oy + 1, w - 16, ah + 7, 3)
        cairo.cairo_fill(cr)
        draw_text(cr, ans_line, x + 13, oy + 4.5, w - 26, "Noto Sans Arabic 7.2", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.14)

    return {"measure": measure, "draw": draw}

def make_key_grid_card(title, key_pairs, cols=7):
    rows = math.ceil(len(key_pairs) / cols)
    def measure(cr, w):
        return 22 + rows * 20 + 10
    def draw(cr, x, y, w, h):
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#CBD5E1")
        cairo.cairo_set_line_width(cr, 0.8)
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_stroke(cr)
        draw_text(cr, title, x + 10, y + 5, w - 20, "Noto Kufi Arabic Bold 8.3", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.05)
        cw = (w - 20) / cols
        for idx, (qn, ans) in enumerate(key_pairs):
            r = idx // cols
            c = idx % cols
            bx = x + w - 10 - (c + 1) * cw
            by = y + 23 + r * 20
            set_rgb(cr, "#FFFFFF")
            cairo.cairo_rectangle(cr, bx + 1.5, by + 1, cw - 3, 17)
            cairo.cairo_fill(cr)
            set_rgb(cr, "#E5E7EB")
            cairo.cairo_set_line_width(cr, 0.5)
            cairo.cairo_rectangle(cr, bx + 1.5, by + 1, cw - 3, 17)
            cairo.cairo_stroke(cr)
            draw_text(cr, f"{to_fa(qn)} : {to_fa(ans)}", bx + 2, by + 3.2, cw - 4,
                      "Noto Sans Arabic Bold 7.4", "#1E3A8A", ALIGN_CENTER, DIR_RTL, 1.0)
    return {"measure": measure, "draw": draw}

def make_tribo_card(tribo):
    rows = math.ceil(len(tribo) / 2)
    def measure(cr, w):
        return 26 + rows * 20 + 12
    def draw(cr, x, y, w, h):
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#CBD5E1")
        cairo.cairo_set_line_width(cr, 0.8)
        rounded_rect(cr, x, y, w, h, 5)
        cairo.cairo_stroke(cr)
        draw_text(cr, "سری تریبوالکتریک (بالاتر: تمایل بیشتر به مثبت شدن (+) · پایین‌تر: تمایل بیشتر به منفی شدن (−))",
                  x + 10, y + 6, w - 20, "Noto Kufi Arabic Bold 8.0", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.05)
        cw = (w - 26) / 2.0
        for i, item in enumerate(tribo):
            col = 0 if i < rows else 1
            r = i if i < rows else i - rows
            bx = x + w - 10 - cw if col == 0 else x + 10
            by = y + 26 + r * 20
            set_rgb(cr, "#FFFFFF" if r % 2 == 0 else "#F5F5F4")
            cairo.cairo_rectangle(cr, bx, by, cw, 18.5)
            cairo.cairo_fill(cr)
            draw_text(cr, f"{to_fa(item['rank'])}.  {item['material']}", bx + 6, by + 2.5, cw - 72,
                      "Noto Sans Arabic Bold 7.3", "#1C1917", ALIGN_RIGHT, DIR_RTL, 1.0)
            draw_text(cr, item["tendency"], bx + 4, by + 2.8, 66,
                      "Noto Sans Arabic 6.9", "#0369A1" if item["rank"] <= 8 else "#B45309", ALIGN_LEFT, DIR_RTL, 1.0)
    return {"measure": measure, "draw": draw}

# ---------------------------------------------------------------------------
# Full-page Raster Builders (ZERO shrinking!)
# ---------------------------------------------------------------------------
def build_single_page(out_path, src_page, section_label, subtitle, page_num, total_pages, trim=False, dpi=135, frame=False, note_banner=None):
    png = render_src_png(src_page, dpi=dpi, trim=trim)
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, section_label, page_num, total_pages, subtitle)
    top_y = 30
    if note_banner:
        set_rgb(cr, "#ECFDF5")
        rounded_rect(cr, 24, 30, A4_W - 48, 22, 4)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#10B981")
        cairo.cairo_set_line_width(cr, 0.8)
        rounded_rect(cr, 24, 30, A4_W - 48, 22, 4)
        cairo.cairo_stroke(cr)
        draw_text(cr, note_banner, 30, 34, A4_W - 60, "Noto Sans Arabic Bold 7.6", "#065F46", ALIGN_RIGHT, DIR_RTL, 1.0)
        top_y = 58
    place_png_fit(
        cr, png, 18, top_y, A4_W - 36, A4_H - top_y - 32,
        border_color="#CBD5E1" if frame else None,
        pad=5 if frame else 0,
        bg_hex="#FFFFFF"
    )
    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

def build_two_strips_page(out_path, items, section_label, page_title, page_num, total_pages, dpi=175):
    """Only used for tiny 1-question horizontal strips so each strip gets HALF an entire A4 page!"""
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, section_label, page_num, total_pages, page_title)
    draw_text(cr, page_title, 26, 32, A4_W - 52, "Noto Kufi Arabic Bold 10.5", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
    top = 56
    bottom = 34
    gap = 16
    box_h = (A4_H - top - bottom - gap) / 2.0
    for i, (sp, cap) in enumerate(items):
        y = top + i * (box_h + gap)
        png = render_src_png(sp, dpi=dpi, trim=True)
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, 22, y, A4_W - 44, box_h, 6)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#94A3B8")
        cairo.cairo_set_line_width(cr, 0.9)
        rounded_rect(cr, 22, y, A4_W - 44, box_h, 6)
        cairo.cairo_stroke(cr)
        set_rgb(cr, "#EEF2FF")
        cairo.cairo_rectangle(cr, 22.6, y + 0.6, A4_W - 45.2, 22)
        cairo.cairo_fill(cr)
        draw_text(cr, cap, 32, y + 4.5, A4_W - 64, "Noto Sans Arabic Bold 8.5", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.0)
        place_png_fit(cr, png, 28, y + 26, A4_W - 56, box_h - 32)
    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Cover, TOC, Divider Builders
# ---------------------------------------------------------------------------
def build_cover(out_path, total_pages, kept_count, removed_count):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#0F2557")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#163372", 0.55)
    cairo.cairo_new_path(cr)
    cairo.cairo_move_to(cr, 0, 0)
    cairo.cairo_line_to(cr, A4_W, 0)
    cairo.cairo_line_to(cr, A4_W, 300)
    cairo.cairo_line_to(cr, 0, 420)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_set_line_width(cr, 2.0)
    cairo.cairo_rectangle(cr, 24, 24, A4_W - 48, A4_H - 48)
    cairo.cairo_stroke(cr)
    set_rgb(cr, "#D9A441", 0.45)
    cairo.cairo_set_line_width(cr, 0.7)
    cairo.cairo_rectangle(cr, 32, 32, A4_W - 64, A4_H - 64)
    cairo.cairo_stroke(cr)
    set_rgb(cr, "#FFFFFF", 0.06)
    for gx in range(56, int(A4_W - 40), 28):
        for gy in range(56, 360, 28):
            cairo.cairo_new_path(cr)
            cairo.cairo_arc(cr, gx, gy, 1.0, 0, 2 * math.pi)
            cairo.cairo_fill(cr)

    _, top_lbl_h = draw_text(
        cr,
        "علوم تجربی پایه هشتم  ·  ویرایش دوم تمام‌صفحه با پاسخ زیر هر سوال",
        42, 62, A4_W - 84, "Noto Sans Arabic Bold 8.6", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.1
    )
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W / 2 - 48, 62 + top_lbl_h + 8, 96, 2.2)
    cairo.cairo_fill(cr)

    cx, cy = A4_W / 2, 226
    for ang in (0, 60, -60):
        cairo.cairo_save(cr)
        cairo.cairo_translate(cr, cx, cy)
        cairo.cairo_rotate(cr, math.radians(ang))
        cairo.cairo_scale(cr, 1.0, 0.36)
        cairo.cairo_new_path(cr)
        cairo.cairo_arc(cr, 0, 0, 105, 0, 2 * math.pi)
        set_rgb(cr, "#93C5FD", 0.55)
        cairo.cairo_set_line_width(cr, 2.2)
        cairo.cairo_stroke(cr)
        cairo.cairo_restore(cr)
    for ex, ey in [(cx + 105, cy), (cx - 52, cy + 75), (cx + 50, cy - 79)]:
        cairo.cairo_new_path(cr)
        cairo.cairo_arc(cr, ex, ey, 6.2, 0, 2 * math.pi)
        set_rgb(cr, "#FCD34D")
        cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, cx, cy, 33, 0, 2 * math.pi)
    set_rgb(cr, "#1E40AF", 0.85)
    cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, cx, cy, 33, 0, 2 * math.pi)
    set_rgb(cr, "#FCD34D")
    cairo.cairo_set_line_width(cr, 2.0)
    cairo.cairo_stroke(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_move_to(cr, cx + 6, cy - 19)
    cairo.cairo_line_to(cr, cx - 10, cy + 2)
    cairo.cairo_line_to(cr, cx + 1, cy + 2)
    cairo.cairo_line_to(cr, cx - 6, cy + 19)
    cairo.cairo_line_to(cr, cx + 11, cy - 3)
    cairo.cairo_line_to(cr, cx, cy - 3)
    set_rgb(cr, "#FCD34D")
    cairo.cairo_fill(cr)
    set_rgb(cr, "#93C5FD", 0.32)
    cairo.cairo_set_line_width(cr, 1.4)
    cairo.cairo_move_to(cr, 62, cy); cairo.cairo_line_to(cr, cx - 120, cy); cairo.cairo_stroke(cr)
    cairo.cairo_move_to(cr, cx + 120, cy); cairo.cairo_line_to(cr, A4_W - 62, cy); cairo.cairo_stroke(cr)

    _, th = draw_text(cr, "فصل نه فیزیک هشتم", 44, 358, A4_W - 88,
                      "Noto Kufi Arabic Bold 28", "#FFFFFF", ALIGN_CENTER, DIR_RTL, 1.15)
    sub_y = 358 + th + 10
    _, sh = draw_text(cr, "الکتریسیته ساکن · جریان الکتریکی · قانون اهم · مدارها و باتری‌ها",
                      48, sub_y, A4_W - 96, "Noto Sans Arabic Bold 10.2", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.2)
    rule_y = sub_y + sh + 14
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W / 2 - 115, rule_y, 230, 1.5)
    cairo.cairo_fill(cr)

    card_x = 48
    card_w = A4_W - 96
    card_inner_x = card_x + 14
    card_inner_w = card_w - 28
    card_y = rule_y + 18

    card_title = "ویژگی‌های نسخه کامل و اصلاح‌شده (مطابق بازخورد شما):"
    items = [
        "۱. تمام صفحات استاد، اینفوگرافیک‌ها و تست‌ها تمام‌صفحه A4 هستند (هیچ صفحه‌ای کوچک نشده است).",
        "۲. متن عکس‌ها و اسکرین‌شات‌های تلگرام (P11/P131، P132، P63/P136 و P137/P139) کامل استخراج و تایپ شد.",
        "۳. ۱۴۵ سوال تشریحی و ۱۲۴ تست به صورت «سوال ← پاسخ تاییدشده معلم بلافاصله زیر آن» تایپ شده‌اند.",
        "۴. کلیدها یک‌به‌یک با برگه معلم (P42، P64، P67، P83، ۴۴۴۲ و ۴۲۴۱) چک و تطبیق داده شدند.",
        "۵. تمامی برگ‌های اصلی استاد، تست‌های تصویری و پاسخنامه‌های چاپی نیز کامل در انتها پیوست هستند.",
    ]
    _, ch = measure_text(cr, card_title, card_inner_w, "Noto Kufi Arabic Bold 9.2", ALIGN_CENTER, DIR_RTL, 1.12)
    measured_items = [
        (it, max(measure_text(cr, it, card_inner_w, "Noto Sans Arabic 7.4", ALIGN_RIGHT, DIR_RTL, 1.15)[1], 13))
        for it in items
    ]
    item_gap = 8
    card_h = 13 + ch + 10 + sum(h for _, h in measured_items) + item_gap * (len(measured_items) - 1) + 15

    set_rgb(cr, "#F8F6F1")
    rounded_rect(cr, card_x, card_y, card_w, card_h, 10)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_set_line_width(cr, 1.4)
    rounded_rect(cr, card_x, card_y, card_w, card_h, 10)
    cairo.cairo_stroke(cr)

    draw_text(cr, card_title, card_inner_x, card_y + 13, card_inner_w,
              "Noto Kufi Arabic Bold 9.2", "#0F2557", ALIGN_CENTER, DIR_RTL, 1.12)
    yy = card_y + 13 + ch + 10
    for it, ih in measured_items:
        draw_text(cr, it, card_inner_x, yy, card_inner_w, "Noto Sans Arabic 7.4", "#292524", ALIGN_RIGHT, DIR_RTL, 1.15)
        yy += ih + item_gap

    stats_y = card_y + card_h + 18
    stats = [
        (f"{to_fa(total_pages)} صفحه", "نسخه کامل و تمام‌صفحه A4"),
        (f"{to_fa(145 + 124)} سوال", "تایپ‌شده با جواب زیر هر سوال"),
        (f"{to_fa(removed_count)} صفحه حذف", "تکراری، تبلیغاتی و صفحه سفید"),
    ]
    col_w = (A4_W - 100) / 3.0
    for i, (big, small) in enumerate(stats):
        bx = 50 + i * col_w
        _, bh = draw_text(cr, big, bx + 4, stats_y, col_w - 8, "Noto Kufi Arabic Bold 12.5", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.1)
        draw_text(cr, small, bx + 4, stats_y + bh + 4, col_w - 8, "Noto Sans Arabic 7.2", "#E0E7FF", ALIGN_CENTER, DIR_RTL, 1.15)
        if i < 2:
            set_rgb(cr, "#D9A441", 0.4)
            cairo.cairo_rectangle(cr, bx + col_w, stats_y + 4, 0.8, 34)
            cairo.cairo_fill(cr)

    draw_text(cr, f"ساخته شده توسط ماهان همتا (Mahan Hamta)  ·  تدوین کامل از {to_fa(kept_count)} برگ یکتا (چاپ استاندارد A4)",
              44, A4_H - 44, A4_W - 88, "Noto Sans Arabic Bold 7.3", "#FDE68A", ALIGN_CENTER, DIR_RTL, 1.1)

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

def build_toc(out_path, toc_rows, total_pages):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, "فهرست مطالب و گزارش تصفیه", 2, total_pages)

    _, th = draw_text(cr, "فهرست مطالب کتابچه", 36, 36, A4_W - 72,
                      "Noto Kufi Arabic Bold 15.0", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
    sub_y = 36 + th + 4
    _, sh = draw_text(cr, "همه برگ‌های اصلی استاد بدون کوچک‌شدن + بخش‌های تایپ‌شده وکتور با جواب تاییدشده بلافاصله زیر هر سوال:",
                      36, sub_y, A4_W - 72, "Noto Sans Arabic 7.4", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.12)
    rule_y = sub_y + sh + 8
    set_rgb(cr, "#1E3A8A")
    cairo.cairo_rectangle(cr, 36, rule_y, A4_W - 72, 1.6)
    cairo.cairo_fill(cr)

    y = rule_y + 12
    for row in toc_rows:
        if row["kind"] == "section":
            set_rgb(cr, "#EEF2FF")
            rounded_rect(cr, 36, y, A4_W - 72, 19.5, 3.5)
            cairo.cairo_fill(cr)
            set_rgb(cr, "#1E3A8A")
            cairo.cairo_rectangle(cr, A4_W - 40, y, 4, 19.5)
            cairo.cairo_fill(cr)
            draw_text(cr, row["title"], 120, y + 2.8, A4_W - 168, "Noto Kufi Arabic Bold 7.9", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.0)
            draw_text(cr, f"صفحه {to_fa(row['start'])}", 44, y + 3.4, 72, "Noto Sans Arabic Bold 7.2", "#1E3A8A", ALIGN_LEFT, DIR_RTL, 1.0)
            y += 22.5
        else:
            draw_text(cr, f"•  {row['title']}", 120, y + 0.5, A4_W - 164, "Noto Sans Arabic 7.1", "#292524", ALIGN_RIGHT, DIR_RTL, 1.0)
            pr = f"{to_fa(row['start'])}" if row["start"] == row["end"] else f"{to_fa(row['start'])} تا {to_fa(row['end'])}"
            draw_text(cr, pr, 44, y + 0.8, 72, "Noto Sans Arabic 6.9", "#57534E", ALIGN_LEFT, DIR_RTL, 1.0)
            set_rgb(cr, "#E7E5E4")
            cairo.cairo_rectangle(cr, 44, y + 14.5, A4_W - 88, 0.45)
            cairo.cairo_fill(cr)
            y += 15.8

    # Compact verified-audit box at bottom
    box_y = max(y + 10, 680)
    box_h = A4_H - 36 - box_y
    if box_h > 65:
        set_rgb(cr, "#FFFBEB")
        rounded_rect(cr, 36, box_y, A4_W - 72, box_h, 6)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#D9A441")
        cairo.cairo_set_line_width(cr, 0.9)
        rounded_rect(cr, 36, box_y, A4_W - 72, box_h, 6)
        cairo.cairo_stroke(cr)
        _, rh = draw_text(cr, "گزارش راستی‌آزمایی کلیدها و حذف صفحات تکراری (۱۹۰ صفحه مرجع)",
                          48, box_y + 7, A4_W - 96, "Noto Kufi Arabic Bold 7.7", "#92400E", ALIGN_RIGHT, DIR_RTL, 1.05)
        lines = [
            "—  تطبیق ۹۰ از ۹۰ کلید بانک ۹۰ تستی با برگه چاپی معلم (صفحه ۴۲)  ·  تطبیق کلیدهای P63 (۴۴۴۲)، P132 (۴۲۴۱)، P11/P131 و P137/P139.",
            "—  اصلاح ۲ خطای جزوه منبع: (۱) تعداد الکترون در q=±ne بدون یکا است؛ (۲) پاسخ R=ρL/A برابر 0.034 Ω است نه 34 Ω.",
            "—  اسکرین‌شات‌های تلگرامی (۱۳۱، ۱۳۲، ۱۳۴، ۱۳۵، ۱۳۶، ۱۳۷، ۱۳۹، ۱۴۱) کامل به متن تایپ‌شده تمیز تبدیل شدند.",
            "—  حذف صفحات تکراری/تبلیغاتی/سفید: ۲۹–۳۰، ۵۲، ۷۱–۷۲، ۷۳–۷۸، ۸۲، ۱۰۰، ۱۱۰، ۱۱۴، ۱۲۲–۱۳۰، ۱۳۳، ۱۳۸، ۱۴۰، ۱۴۳–۱۴۴، ۱۵۲–۱۵۳ و ۱۹۰.",
        ]
        ry = box_y + 7 + rh + 5
        for ln in lines:
            _, lh = draw_text(cr, ln, 48, ry, A4_W - 96, "Noto Sans Arabic 6.55", "#451A03", ALIGN_RIGHT, DIR_RTL, 1.08)
            ry += max(lh, 10.5) + 3

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

def build_divider(out_path, badge, title, subtitle, bullets, page_num, total_pages, accent="#1E3A8A"):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    set_rgb(cr, accent)
    cairo.cairo_rectangle(cr, 0, 0, A4_W, 232)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, 0, 232, A4_W, 6)
    cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, 90, 116, 92, 0, 2 * math.pi)
    set_rgb(cr, "#FFFFFF", 0.06); cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, 90, 116, 60, 0, 2 * math.pi)
    set_rgb(cr, "#FCD34D", 0.16); cairo.cairo_set_line_width(cr, 1.5); cairo.cairo_stroke(cr)

    _, bh = draw_text(cr, badge, 48, 58, A4_W - 96, "Noto Sans Arabic Bold 10.2", "#FCD34D", ALIGN_RIGHT, DIR_RTL, 1.1)
    ty = 58 + bh + 10
    _, th = draw_text(cr, title, 48, ty, A4_W - 96, "Noto Kufi Arabic Bold 20.5", "#FFFFFF", ALIGN_RIGHT, DIR_RTL, 1.15)
    draw_text(cr, subtitle, 48, ty + th + 11, A4_W - 96, "Noto Sans Arabic 9.4", "#E0E7FF", ALIGN_RIGHT, DIR_RTL, 1.25)

    draw_text(cr, "محتوای این بخش:", 52, 282, A4_W - 104, "Noto Kufi Arabic Bold 11.2", accent, ALIGN_RIGHT, DIR_RTL, 1.15)
    by = 318
    for idx, b in enumerate(bullets, 1):
        card_h = 56
        set_rgb(cr, "#F8F6F1")
        rounded_rect(cr, 52, by, A4_W - 104, card_h, 7); cairo.cairo_fill(cr)
        set_rgb(cr, "#E7E5E4"); cairo.cairo_set_line_width(cr, 0.8)
        rounded_rect(cr, 52, by, A4_W - 104, card_h, 7); cairo.cairo_stroke(cr)
        set_rgb(cr, accent); cairo.cairo_rectangle(cr, A4_W - 57.5, by, 5.5, card_h); cairo.cairo_fill(cr)
        draw_text(cr, f"{to_fa(idx)}.  {b}", 66, by + 16, A4_W - 134,
                  "Noto Sans Arabic Bold 8.6", "#1C1917", ALIGN_RIGHT, DIR_RTL, 1.2)
        by += card_h + 13

    set_rgb(cr, "#D6D3D1"); cairo.cairo_rectangle(cr, 26, A4_H - 27, A4_W - 52, 0.7); cairo.cairo_fill(cr)
    draw_text(cr, f"صفحه {to_fa(page_num)} از {to_fa(total_pages)}", 26, A4_H - 22.5, 140,
              "Noto Sans Arabic Bold 7.2", accent, ALIGN_LEFT, DIR_RTL, 1.0)
    draw_text(cr, "ساخته شده توسط ماهان همتا (Mahan Hamta)  ·  فصل نه فیزیک هشتم", A4_W - 390, A4_H - 22, 364,
              "Noto Sans Arabic Bold 6.8", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.0)
    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Extracted Telegram & Photo Verified Q&A Cards
# ---------------------------------------------------------------------------
def get_extracted_notes_cards():
    return [
        make_group_banner_card(
            "۱) اصلاح دو اشتباه علمی کشف‌شده در جزوه/اینفوگرافیک منبع",
            "با بررسی دقیق ریاضی و فیزیک در تمام برگه‌های منبع اصلاح شده‌اند"
        ),
        make_note_card(
            "اصلاح اول: فرمول کوانتیده بودن بار (برگه دست‌نویس ص ۶۲)",
            "فرمول صحیح: q = ±n × e  که در آن e = 1.6 × 10⁻¹⁹ C است.\n"
            "تعداد الکترون (n) یک عدد صحیح و بدون یکا است (در دست‌نویس منبع اشتباهاً کنار n یکای کولن یا بار نوشته شده بود).\n"
            "مثال ۱: اگر بار جسمی 32 nC باشد: n = (32×10⁻⁹) ÷ (1.6×10⁻¹⁹) = 2×10¹¹ الکترون.\n"
            "مثال ۲: اگر جسمی 400 الکترون بگیرد: q = −400 × 1.6×10⁻¹⁹ = −6.4×10⁻¹⁷ C.",
            tone="warn",
        ),
        make_note_card(
            "اصلاح دوم: مسئله مقاومت سیم در اینفوگرافیک (R = ρL/A)",
            "برای سیم مسی با L = 2 m، سطح مقطع A = 1 mm² = 10⁻⁶ m² و ρ = 1.7×10⁻⁸ Ω·m:\n"
            "R = (1.7×10⁻⁸ × 2) ÷ 10⁻⁶ = 0.034 Ω  (در اینفوگرافیک منبع به‌اشتباه ۳۴ اهم درج شده بود!).",
            tone="warn",
        ),
        make_group_banner_card(
            "۲) تمرین‌های صفحه ۱۱ همراه پاسخ دقیق تاییدشده آقای حسینی (اسکرین‌شات ص ۱۳۱)",
            "هر سوال دقیقاً با جواب عددی معلم و راه‌حل کامل تطبیق داده شده است"
        ),
        make_note_card(
            "سوال ۱ (صفحه ۱۱): جریان ثابت 4 A به مدت 8 s از رسانا می‌گذرد. تعداد الکترون‌های عبوری؟",
            "راه‌حل: q = I × t = 4 × 8 = 32 C  ⇒  n = 32 ÷ (1.6×10⁻¹⁹) = 2×10²⁰ الکترون.\n"
            "پاسخ معلم (ص ۱۳۱): 2 ضربدر 10 به توان 20  (تأیید‌شده ✓).",
            tone="tip",
        ),
        make_note_card(
            "سوال ۲ (صفحه ۱۱): دو کره مشابه با بارهای +8 μC و −10 μC در 0.001 s هم‌پتانسیل می‌شوند. جریان متوسط؟",
            "راه‌حل: بار نهایی هر کره q′ = (8 − 10)/2 = −1 μC  ⇒  بار جابه‌جاشده Δq = 9 μC = 9×10⁻⁶ C.\n"
            "I = Δq / t = (9×10⁻⁶) ÷ 0.001 = 9×10⁻³ A = 9 mA.\n"
            "پاسخ معلم (ص ۱۳۱): 9 میلی‌آمپر (mA)  (تأیید‌شده ✓).",
            tone="tip",
        ),
        make_note_card(
            "سوال ۳ (صفحه ۱۱): بار کره رسانا 0.5 C است و در مدت 0.02 s تخلیه می‌شود. شدت جریان و جهت؟",
            "راه‌حل: I = 0.5 ÷ 0.02 = 25 A  |  جهت قراردادی جریان: از A به سمت B (طبق شکل ص ۱۱).\n"
            "پاسخ معلم (ص ۱۳۱): 25 آمپر (A)  (تأیید‌شده ✓).",
            tone="tip",
        ),
        make_group_banner_card(
            "۳) نمونه سوال مهم آزمون کانال کلاس (اسکرین‌شات ص ۱۳۹ + جواب دست‌نویس ص ۱۳۷)",
            "تاریخ پیام معلم: ۸ اکتبر ۲۰۲۶"
        ),
        make_note_card(
            "سوال مهم آزمون: در ۸ میکروکولن (8 μC)، چه تعداد الکترون وجود دارد؟",
            "راه‌حل: q = 8×10⁻⁶ C  ⇒  n = (8×10⁻⁶) ÷ (1.6×10⁻¹⁹) = 5×10¹³ الکترون.\n"
            "پاسخ دست‌نویس آقای حسینی (ص ۱۳۷): 5 × 10¹³  (تأیید‌شده ✓).",
            tone="tip",
        ),
        make_group_banner_card(
            "۴) آزمون ۴ تستی الکتریسیته ساکن — صفحه ۶۳ (تطبیق‌شده با کلید ۴۴۴۲ معلم در ص ۱۳۶)",
            "تصویر اصلی صفحه ۶۳ نیز تمام‌صفحه در بخش تست‌ها پیوست شده است"
        ),
        make_note_card(
            "تست ۱ (ص ۶۳): علت جذب خرده‌های کاغذ توسط شانه مالش‌داده‌شده با مو؟",
            "گزینه‌ها: ۱) بار هم‌نام در کاغذ و شانه  |  ۲) بار ناهم‌نام در کاغذ و شانه  |  ۳) بار در کاغذ و خنثی بودن شانه  |  ۴) وجود بار در شانه و خنثی بودن کاغذ.\n"
            "پاسخ معلم (کلید ۴۴۴۲): گزینه ۴ ✓ — شانه باردار است و کاغذ خنثی را با القا جذب می‌کند.",
            tone="info",
        ),
        make_note_card(
            "تست ۲ (ص ۶۳): مالش میله پلاستیکی با پارچه پشمی چه اتفاقی ایجاد می‌کند؟",
            "گزینه‌ها: ۱) میله منفی، پارچه خنثی  |  ۲) میله مثبت، پارچه خنثی  |  ۳) میله مثبت، پارچه منفی  |  ۴) میله منفی و پارچه مثبت می‌شود.\n"
            "پاسخ معلم (کلید ۴۴۴۲): گزینه ۴ ✓ — الکترون‌ها از پشم به پلاستیک منتقل می‌شوند.",
            tone="info",
        ),
        make_note_card(
            "تست ۳ (ص ۶۳): بادکنک مالش‌داده با مو را آویزان کرده و پشم مالش‌داده با خودکار را نزدیک می‌کنیم:",
            "گزینه‌ها: ۱) ابتدا دور سپس نزدیک  |  ۲) از هم دور  |  ۳) ابتدا نزدیک سپس دور  |  ۴) به هم نزدیک می‌شوند.\n"
            "پاسخ معلم (کلید ۴۴۴۲): گزینه ۴ ✓ — بادکنک منفی و پشم مثبت است، پس یکدیگر را جذب می‌کنند.",
            tone="info",
        ),
        make_note_card(
            "تست ۴ (ص ۶۳): شانه پلاستیکی باردار را به یک آهن‌ربا نزدیک می‌کنیم:",
            "گزینه‌ها: ۱) فقط جذب آهن‌ربا می‌شود  |  ۲) شانه باردار جذب آهن‌ربا نمی‌شود  |  ۳) جذب سپس دفع  |  ۴) فقط دفع می‌شود.\n"
            "پاسخ معلم (کلید ۴۴۴۲): گزینه ۲ ✓ — نیروی الکتریکی و مغناطیسی یکی نیستند و پلاستیک مغناطیسی نیست.",
            tone="info",
        ),
        make_group_banner_card(
            "۵) آزمون ۴ تستی جریان الکتریکی و سرعت سوق (اسکرین‌شات ص ۱۳۲ + کلید ۴۲۴۱ معلم)",
            "تاریخ پیام معلم: ۱۹ نوامبر ۲۰۲۶ · همراه با لینک جزوه ۴ صفحه‌ای جریان الکتریکی (ص ۷ تا ۱۰)"
        ),
        make_note_card(
            "تست ۱ (ص ۱۳۲): الکترون آزاد در رسانا به‌گونه‌ای ........ سوق می‌یابد که جهت قراردادی جریان ........ سرعت سوق الکترون‌ها است.",
            "گزینه‌ها: ۱) مستقیم – درجهت  |  ۲) مستقیم – در خلاف جهت  |  ۳) زیگزاگ – درجهت  |  ۴) زیگزاگ – در خلاف جهت.\n"
            "پاسخ معلم (کلید ۴۲۴۱): گزینه ۴ ✓",
            tone="info",
        ),
        make_note_card(
            "تست ۲ (ص ۱۳۲): جهت جریان الکتریکی درون رسانا در ........ سرعت سوق الکترون‌ها و در ........ میدان الکتریکی است.",
            "گزینه‌ها: ۱) جهت – خلاف جهت  |  ۲) خلاف جهت – جهت  |  ۳) جهت – جهت  |  ۴) خلاف جهت – خلاف جهت.\n"
            "پاسخ معلم (کلید ۴۲۴۱): گزینه ۲ ✓",
            tone="info",
        ),
        make_note_card(
            "تست ۳ (ص ۱۳۲): وقتی میدان الکتریکی ایجاد می‌شود، الکترون‌ها با سرعت ........ در ........ به‌طور بسیار ........ حرکت می‌کنند.",
            "گزینه‌ها: ۱) متوسط – خلاف جهت میدان – سریع  |  ۲) متوسط – هم‌جهت – سریع  |  ۳) سوق – هم‌جهت – آهسته  |  ۴) سوق – خلاف جهت میدان – آهسته.\n"
            "پاسخ معلم (کلید ۴۲۴۱): گزینه ۴ ✓",
            tone="info",
        ),
        make_note_card(
            "تست ۴ (ص ۱۳۲): اگر شدت جریان 14 A باشد، در نیم ثانیه (0.5 s) چند کولن بار از مقطع سیم عبور می‌کند؟",
            "گزینه‌ها: ۱) 7 C  |  ۲) 28 C  |  ۳) 14 C  |  ۴) 10 C.\n"
            "پاسخ معلم (کلید ۴۲۴۱): گزینه ۱ ✓ — q = I × t = 14 × 0.5 = 7 C.",
            tone="info",
        ),
        make_group_banner_card(
            "۶) کلیدهای دست‌نویس تاییدشده معلم (برگ‌های اصلی ۶۴ و ۶۷ در بخش پنجم پیوست شده‌اند)",
            "خوانش کامل ارقام دست‌نویس برای جلوگیری از هرگونه خطای چشمی"
        ),
        make_key_grid_card(
            "کلید دست‌نویس برگ ۶۴ (۲۱ تست):",
            [(1,1),(2,2),(3,4),(4,2),(5,4),(6,2),(7,2),(8,1),(9,3),(10,2),(11,1),(12,4),(13,1),(14,3),(15,3),(16,1),(17,1),(18,1),(19,3),(20,3),(21,1)],
            cols=7,
        ),
        make_key_grid_card(
            "کلید دست‌نویس برگ ۶۷ (۱۱ تست):",
            [(1,3),(2,3),(3,4),(4,2),(5,2),(6,3),(7,4),(8,2),(9,3),(10,4),(11,4)],
            cols=6,
        ),
    ]

# ---------------------------------------------------------------------------
# Build Sequence (two-pass: calculate exact page count, then render with real page numbers!)
# ---------------------------------------------------------------------------
# Pages intentionally removed (duplicates, ads, blank, or extracted cleanly into vector text):
REMOVED_DUPLICATES_AND_ADS = {
    29, 30,                                 # dupes of 50-51 (50-51 have red answer circles)
    52,                                     # dup answer grid of 42
    71, 72, 74, 75, 76, 78, 82,             # shadowy phone photos of classic 90 MCQs (31-41)
    73,                                     # dup photo of 79
    77,                                     # dup photo of 60-61
    100,                                    # exact dup of 99
    110,                                    # exact dup of 109
    114, 122,                               # 20shoo purple promo ads
    123, 124, 125, 126, 127, 128, 129, 130, # watermarked 20shoo dupes of 52-59
    133, 138, 140,                          # Telegram dupes of 84, 62, 141
    143, 144,                               # blurred dupes of 183-184
    152, 153,                               # exact dupes of 150-151
    190,                                    # blank page
}
TELEGRAM_EXTRACTED_TO_TEXT = {131, 132, 134, 135, 136, 137, 139, 141}

# Verify every single page 1..190 is covered!
PLAN_ITEMS = [
    # ---- SECTION 1: FULL-PAGE TEACHER HANDOUTS ----
    {"kind": "divider", "toc_title": "بخش اول: درسنامه جامع استاد (۴۰ برگ تمام‌صفحه)", "badge": "بخش اول از پنج بخش",
     "title": "درسنامه جامع استاد", "subtitle": "تمام برگ‌های اصلی درسنامه به صورت تمام‌صفحه A4 بدون کوچک‌سازی", "accent": "#0F2557",
     "bullets": [
         "الکتریسیته ساکن، اتم، الکتروسکوپ و قانون کولن (۱۶ برگ تمام‌صفحه)",
         "جریان الکتریکی، اختلاف پتانسیل و ظرفیت باتری (۶ برگ تمام‌صفحه)",
         "مقاومت الکتریکی، قانون اهم و مدارهای سری و موازی (۱۱ برگ تمام‌صفحه)",
         "انواع باتری‌های یک‌بارمصرف، قابل شارژ و نمادها (۷ برگ تمام‌صفحه)",
     ]},
    *[{"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "الکتریسیته ساکن", "toc_sub": "الکتریسیته ساکن و الکتروسکوپ (۱۶ برگ)" if p == 159 else None} for p in range(159, 175)],
    *[{"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "جریان الکتریکی و پتانسیل", "toc_sub": "جریان الکتریکی و اختلاف پتانسیل (۶ برگ)" if p == 7 else None} for p in range(7, 13)],
    *[{"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "مقاومت، قانون اهم و مدارها", "toc_sub": "مقاومت، قانون اهم و مدارها (۱۱ برگ)" if p == 13 else None} for p in range(13, 24)],
    *[{"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "انواع باتری‌ها", "toc_sub": "انواع باتری‌ها و نماد باتری (۷ برگ)" if p == 43 else None} for p in range(43, 50)],

    # ---- SECTION 2: FORMULAS, EXTRACTED NOTES & FULL-PAGE INFOGRAPHICS ----
    {"kind": "divider", "toc_title": "بخش دوم: فرمول‌ها، نکات استخراج‌شده و اینفوگرافیک‌ها", "badge": "بخش دوم از پنج بخش",
     "title": "فرمول‌ها، نکات عکس‌ها و اینفوگرافیک‌ها", "subtitle": "متن استخراج‌شده از تمام عکس‌ها + کل ۱۶ اینفوگرافیک و کارت فرمول تمام‌صفحه A4", "accent": "#9A3412",
     "bullets": [
         "تقلب‌نامه وکتور ۱۲ فرمول اصلی + جدول سری تریبوالکتریک (۱۶ ماده)",
         "متن و جواب‌های تاییدشده تمام عکس‌ها و اسکرین‌شات‌های تلگرام (ص ۱۱، ۶۲، ۶۳، ۸۴، ۱۳۱ تا ۱۴۱)",
         "اصلاح ۲ اشتباه علمی موجود در جزوه و اینفوگرافیک منبع",
         "تمامی ۱۶ برگ اینفوگرافیک، جدول نمادها و کارت‌های فرمول به صورت تمام‌صفحه A4",
     ]},
    {"kind": "flow", "id": "formulas", "sec": "بخش ۲ · فرمول‌ها و جداول", "title": "تقلب‌نامه طلایی: ۱۲ فرمول اصلی و سری تریبوالکتریک",
     "sub": "تمامی روابط فیزیک هشتم همراه متغیرها، یکاها و نکات امتحانی (وکتور خوانا)", "toc_sub": "تقلب‌نامه ۱۲ فرمول و جدول تریبوالکتریک"},
    {"kind": "flow", "id": "extracted", "sec": "بخش ۲ · نکات استخراج‌شده", "title": "متن استخراج‌شده از عکس‌ها و اسکرین‌شات‌های تلگرام معلم",
     "sub": "همه سوالات عکس‌گرفته‌شده همراه جواب تاییدشده آقای حسینی بلافاصله زیر هر سوال", "toc_sub": "نکات، سوالات و کلیدهای استخراج‌شده از تلگرام"},
    *[{"kind": "single", "src": p, "sec": "بخش ۲ · اینفوگرافیک‌ها", "sub": f"برگ اصلی تمام‌صفحه (منبع ص {to_fa(p)})", "trim": True, "frame": True,
       "toc_sub": "۱۶ اینفوگرافیک، نماد و کارت فرمول (تمام‌صفحه)" if p == 86 else None}
      for p in [86, 87, 88, 89, 90, 96, 105, 108, 103, 104, 113, 154, 155, 156, 157, 158]],

    # ---- SECTION 3: INTERLEAVED DESCRIPTIVE Q&As + FULL-PAGE ORIGINALS ----
    {"kind": "divider", "toc_title": "بخش سوم: سوالات تشریحی (سوال ← پاسخ) + برگ‌های اصلی", "badge": "بخش سوم از پنج بخش",
     "title": "سوالات تشریحی، مسائل و ۲۰شو", "subtitle": "۱۴۵ سوال تشریحی تایپ‌شده با پاسخ بلافاصله زیر هر سوال + تمام برگ‌های اصلی تمام‌صفحه", "accent": "#0F766E",
     "bullets": [
         "۱۴۵ سوال تشریحی تایپ‌شده: هر سوال بلافاصله همراه پاسخ تاییدشده زیر آن",
         "شامل آزمون کاویان، مسائل مدارها، جریان و بار، ۱۰ سوال مهم الکتروسکوپ و کل ۹۰ سوال ۲۰شو",
         "۱۷ تمرین کتاب درسی (با اصلاح دقیق q₁/q₂/q₃) و ۳ کاربرگ جای‌خالی/صحیح‌غلط",
         "تمامی برگ‌های اصلی (مدارها، کاویان، کاربرگ‌ها، ۶۲، ۸۴، ۶۶، ۶۵، ۲۰شو و کتاب) تمام‌صفحه",
     ]},
    {"kind": "flow", "id": "descriptive", "sec": "بخش ۳ · تشریحی (سوال ← پاسخ)", "title": "بانک جامع ۱۴۵ سوال تشریحی همراه پاسخ تشریحی بلافاصله زیر هر سوال",
     "sub": "تمامی سوالات یک‌به‌یک با پاسخنامه معلم تطبیق و مرتب شده‌اند", "toc_sub": "۱۴۵ سوال تشریحی تایپ‌شده (سوال ← پاسخ)"},
    *[{"kind": "single", "src": p, "sec": "بخش ۳ · برگ‌های اصلی تشریحی", "sub": f"برگ تمام‌صفحه (منبع ص {to_fa(p)})", "frame": p in (62, 84, 66, 65), "trim": p in (66, 65),
       "toc_sub": "برگ‌های اصلی مدارها، کاویان، ۲۰شو و کتاب" if p == 24 else None}
      for p in [24, 25, 26, 27, 28, 5, 6, 60, 61, 62, 84, 66, 65, 115, 116, 117, 118, 119, 120, 121, 79, 80, 81, 83]],

    # ---- SECTION 4: INTERLEAVED MCQs + FULL-PAGE ORIGINAL TESTS & IMAGE TESTS ----
    {"kind": "divider", "toc_title": "بخش چهارم: بانک تست (تست ← پاسخ) + برگ‌های اصلی و تصویری", "badge": "بخش چهارم از پنج بخش",
     "title": "بانک جامع تست‌ها و سوالات تصویری", "subtitle": "۱۲۴ تست تایپ‌شده با گزینه صحیح و توضیح زیر هر تست + تمام برگ‌های اصلی بدون کوچک‌سازی", "accent": "#1E3A8A",
     "bullets": [
         "کل ۹۰ تست اصلی تایپ‌شده: هر تست همراه ۴ گزینه، پاسخ تاییدشده (تطبیق با ص ۴۲) و توضیح بلافاصله زیر آن",
         "۱۹ تست تیزهوشان/خیلی سبز + ۱۵ تست تکمیلی الکتریسیته ساکن همراه پاسخ و توضیح",
         "تمام برگ‌های اصلی تست‌ها (بانک ۹۰ تستی سفید، الکتریسیته ساکن، خیلی سبز و تست‌های تصویری) تمام‌صفحه A4",
         "۴ نوار تست تصویری (۱۰۷، ۱۰۹، ۱۱۱، ۱۴۸) به‌صورت بزرگ تمام‌عرض (۲ عدد در هر صفحه A4)",
     ]},
    {"kind": "flow", "id": "mcq", "sec": "بخش ۴ · تست‌ها (سوال ← پاسخ)", "title": "بانک جامع ۱۲۴ تست همراه پاسخ تاییدشده و توضیح تشریحی زیر هر تست",
     "sub": "تمامی کلیدهای بانک ۹۰ تستی با برگه چاپی معلم (صفحه ۴۲) یک‌به‌یک تطبیق داده شده‌اند", "toc_sub": "۱۲۴ تست تایپ‌شده (تست ← پاسخ ← توضیح)"},
    *[{"kind": "single", "src": p, "sec": "بخش ۴ · نمونه تست‌ها", "sub": f"برگ تمام‌صفحه (منبع ص {to_fa(p)})",
       "toc_sub": "نمونه تست‌ها و تست‌های تصویری تمام‌صفحه" if p == 1 else None}
      for p in [1, 2, 3, 4]],
    {"kind": "single", "src": 63, "sec": "بخش ۴ · تست‌های تصویری", "sub": "عکس صفحه ۴ تست الکتریسیته ساکن", "trim": True, "frame": True,
     "note_banner": "کلید تاییدشده معلم (استخراج‌شده از پیام تلگرام ص ۱۳۶):  ۱ ← ۴  |  ۲ ← ۴  |  ۳ ← ۴  |  ۴ ← ۲  (عدد چهاررقمی: ۴۴۴۲)"},
    {"kind": "two_strips", "sec": "بخش ۴ · تست‌های تصویری", "title": "تست‌های تصویری مداری و نموداری (بخش اول — اندازه بزرگ)",
     "items": [(107, "تست‌های ۶۴ تا ۶۶: نقش باتری، جریان و نمودار V-I"), (109, "تست ۱۱۹: آمپرسنج و مقاومت‌های موازی")]},
    {"kind": "two_strips", "sec": "بخش ۴ · تست‌های تصویری", "title": "تست‌های تصویری مداری و الکتروسکوپ (بخش دوم — اندازه بزرگ)",
     "items": [(111, "تست‌های ۱۲۲ و ۱۲۳: ولت‌سنج و مقاومت معادل"), (148, "تست‌های ۲۱ تا ۲۴: الکتروسکوپ و دو کره A و B")]},
    {"kind": "single", "src": 85, "sec": "بخش ۴ · تست‌های تصویری", "sub": "برگ تست تکمیلی", "trim": True, "frame": True},
    {"kind": "single", "src": 106, "sec": "بخش ۴ · تست‌های تصویری", "sub": "تست‌های تصویری مداری", "trim": True, "frame": True},
    *[{"kind": "single", "src": p, "sec": "بخش ۴ · بانک اصلی ۹۰ تستی", "sub": f"نسخه سفید و شفاف (برگ {to_fa(p-30)})",
       "toc_sub": "بانک اصلی ۹۰ تستی سفید (۱۱ برگ تمام‌صفحه)" if p == 31 else None}
      for p in range(31, 42)],
    *[{"kind": "single", "src": p, "sec": "بخش ۴ · تست‌های الکتریسیته ساکن", "sub": f"جزوه استاد (برگ {to_fa(p-174)})",
       "toc_sub": "تست‌های الکتریسیته ساکن و تکمیلی (۲۲ برگ)" if p == 175 else None}
      for p in list(range(175, 190)) + [142, 145, 146, 147, 149, 150, 151]],
    *[{"kind": "single", "src": p, "sec": "بخش ۴ · تیزهوشان و خیلی سبز", "sub": f"برگ تمام‌صفحه (منبع ص {to_fa(p)})", "frame": p in (50, 51),
       "toc_sub": "تست‌های تیزهوشان و خیلی سبز (۹ برگ)" if p == 50 else None}
      for p in [50, 51, 91, 97, 98, 99, 101, 102, 112]],

    # ---- SECTION 5: FULL-PAGE TEACHER ANSWER KEYS ----
    {"kind": "divider", "toc_title": "بخش پنجم: کلیدها و پاسخنامه‌های اصلی معلم (تمام‌صفحه)", "badge": "بخش پنجم از پنج بخش",
     "title": "پاسخنامه‌ها و کلیدهای اصلی معلم", "subtitle": "تمام کلیدهای چاپی و دست‌نویس به صورت تمام‌صفحه A4 برای مرجع و تطبیق", "accent": "#7C2D12",
     "bullets": [
         "پاسخنامه کلیدی چاپی بانک ۹۰ تستی (صفحه ۴۲) و ۷ صفحه پاسخنامه تشریحی (صفحات ۵۳ تا ۵۹)",
         "کلیدهای دست‌نویس معلم (صفحات ۶۴ و ۶۷) هر کدام تمام‌صفحه با رونویسی خوانا در بالای صفحه",
         "پاسخنامه‌های تشریحی چاپی الکتریسیته ساکن (صفحات ۶۸ تا ۷۰)",
         "پاسخنامه تشریحی کامل تست‌های تیزهوشان و خیلی سبز (صفحات ۹۲ تا ۹۵)",
     ]},
    {"kind": "single", "src": 42, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "کلید چاپی ۹۰ تست اصلی", "toc_sub": "کلید و پاسخنامه تشریحی ۹۰ تست (۸ برگ)"},
    *[{"kind": "single", "src": p, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه تشریحی ۹۰ تست اصلی"} for p in range(53, 60)],
    {"kind": "single", "src": 64, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "کلید دست‌نویس ۲۱ سوال", "frame": True, "toc_sub": "کلیدهای دست‌نویس ۶۴ و ۶۷ (تمام‌صفحه)",
     "note_banner": "رونویسی خوانا: ۱:۱، ۲:۲، ۳:۴، ۴:۲، ۵:۴، ۶:۲، ۷:۲، ۸:۱، ۹:۳، ۱۰:۲، ۱۱:۱، ۱۲:۴، ۱۳:۱، ۱۴:۳، ۱۵:۳، ۱۶:۱، ۱۷:۱، ۱۸:۱، ۱۹:۳، ۲۰:۳، ۲۱:۱"},
    {"kind": "single", "src": 67, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "کلید دست‌نویس ۱۱ سوال", "frame": True,
     "note_banner": "رونویسی خوانا: ۱:۳، ۲:۳، ۳:۴ (چهار)، ۴:۲، ۵:۲، ۶:۳، ۷:۴، ۸:۲، ۹:۳، ۱۰:۴، ۱۱:۴"},
    *[{"kind": "single", "src": p, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه تشریحی چاپی", "toc_sub": "پاسخنامه چاپی (۶۸–۷۰) و خیلی سبز (۹۲–۹۵)" if p == 68 else None}
      for p in [68, 69, 70, 92, 93, 94, 95]],
]

# Audit coverage 1..190
kept_raster = set()
for it in PLAN_ITEMS:
    if it["kind"] == "single":
        assert it["src"] not in kept_raster, f"dup {it['src']}"
        kept_raster.add(it["src"])
    elif it["kind"] == "two_strips":
        for sp, _ in it["items"]:
            assert sp not in kept_raster, f"dup {sp}"
            kept_raster.add(sp)

accounted = kept_raster | TELEGRAM_EXTRACTED_TO_TEXT | REMOVED_DUPLICATES_AND_ADS
missing = set(range(1, 191)) - accounted
overlap = (kept_raster & REMOVED_DUPLICATES_AND_ADS) | (kept_raster & TELEGRAM_EXTRACTED_TO_TEXT)
assert not missing, f"Missing pages: {sorted(missing)}"
assert not overlap, f"Overlap: {sorted(overlap)}"
print(f"AUDIT 100% OK: {len(kept_raster)} full-page originals + {len(TELEGRAM_EXTRACTED_TO_TEXT)} Telegram pages extracted to vector text + {len(REMOVED_DUPLICATES_AND_ADS)} duplicates/ads/blank removed = 190")

# Build card lists for flow sections
formula_cards = [make_formula_card(i, f) for i, f in enumerate(DATA["formulas"], 1)]
formula_cards.append(make_tribo_card(DATA["tribo"]))

extracted_cards = get_extracted_notes_cards()

descriptive_cards = []
last_grp = None
for q in DATA["descriptive"]:
    if q["group"] != last_grp:
        last_grp = q["group"]
        descriptive_cards.append(make_group_banner_card(f"دسته سوالات تشریحی: {last_grp}"))
    descriptive_cards.append(make_descriptive_qa_card(q))

mcq_cards = []
last_bank = None
for m in DATA["mcq"]:
    if m["bank"] != last_bank:
        last_bank = m["bank"]
        extra = " (تطبیق کامل ۹۰ از ۹۰ با کلید معلم ص ۴۲)" if "۹۰" in last_bank else ""
        mcq_cards.append(make_group_banner_card(f"{last_bank}{extra}"))
    mcq_cards.append(make_mcq_qa_card(m))

FLOW_MAP = {
    "formulas": formula_cards,
    "extracted": extracted_cards,
    "descriptive": descriptive_cards,
    "mcq": mcq_cards,
}

# PASS 1: Measure exact page counts for flow sections
print("Pass 1: measuring exact pagination...")
flow_counts = {}
for k, cards in FLOW_MAP.items():
    tmp_paths = build_flow_pdf(cards, "موقت", "", "موقت", 1, 999, f"{WORK}/_pass1_{k}")
    flow_counts[k] = len(tmp_paths)
    print(f"  flow[{k}] = {len(tmp_paths)} pages")

TOTAL_PAGES = 2  # cover + TOC
for it in PLAN_ITEMS:
    TOTAL_PAGES += flow_counts[it["id"]] if it["kind"] == "flow" else 1

print(f"Total final A4 PDF pages: {TOTAL_PAGES}")

# Compute exact TOC & section jumps
toc_rows = []
section_jumps = [{"label": "جلد", "page": 1}, {"label": "فهرست", "page": 2}]
cur_p = 3
last_sub_idx = None
for it in PLAN_ITEMS:
    span = flow_counts[it["id"]] if it["kind"] == "flow" else 1
    if it["kind"] == "divider":
        toc_rows.append({"kind": "section", "title": it["toc_title"], "start": cur_p, "end": cur_p})
        short = it["title"]
        if "پاسخنامه" in short: short = "پاسخنامه‌ها"
        elif "درسنامه" in short: short = "درسنامه استاد"
        elif "فرمول" in short: short = "فرمول و نکات"
        elif "تشریحی" in short: short = "تشریحی (سوال←جواب)"
        elif "تست" in short: short = "تست‌ها (سوال←جواب)"
        section_jumps.append({"label": short, "page": cur_p})
        last_sub_idx = None
    elif it.get("toc_sub"):
        toc_rows.append({"kind": "sub", "title": it["toc_sub"], "start": cur_p, "end": cur_p + span - 1})
        last_sub_idx = len(toc_rows) - 1
    else:
        if last_sub_idx is not None:
            toc_rows[last_sub_idx]["end"] = cur_p + span - 1
    cur_p += span

# PASS 2: Render all final PDF pages with exact real page numbers!
print("Pass 2: rendering all pages...")
pdf_parts = []
cover_p = f"{WORK}/pages/0001_cover.pdf"
build_cover(cover_p, TOTAL_PAGES, len(kept_raster) + len(TELEGRAM_EXTRACTED_TO_TEXT), len(REMOVED_DUPLICATES_AND_ADS))
pdf_parts.append(cover_p)

toc_p = f"{WORK}/pages/0002_toc.pdf"
build_toc(toc_p, toc_rows, TOTAL_PAGES)
pdf_parts.append(toc_p)

cur_p = 3
for it in PLAN_ITEMS:
    if it["kind"] == "divider":
        out_p = f"{WORK}/pages/{cur_p:04d}_div.pdf"
        build_divider(out_p, it["badge"], it["title"], it["subtitle"], it["bullets"], cur_p, TOTAL_PAGES, it["accent"])
        pdf_parts.append(out_p)
        cur_p += 1
    elif it["kind"] == "flow":
        out_paths = build_flow_pdf(
            FLOW_MAP[it["id"]], it["title"], it.get("sub"), it["sec"],
            cur_p, TOTAL_PAGES, f"{WORK}/pages/{cur_p:04d}_flow_{it['id']}"
        )
        pdf_parts.extend(out_paths)
        cur_p += len(out_paths)
    elif it["kind"] == "single":
        out_p = f"{WORK}/pages/{cur_p:04d}_s{it['src']:03d}.pdf"
        build_single_page(
            out_p, it["src"], it["sec"], it.get("sub", ""), cur_p, TOTAL_PAGES,
            trim=it.get("trim", False), dpi=130, frame=it.get("frame", False),
            note_banner=it.get("note_banner")
        )
        pdf_parts.append(out_p)
        cur_p += 1
    elif it["kind"] == "two_strips":
        out_p = f"{WORK}/pages/{cur_p:04d}_strips.pdf"
        build_two_strips_page(out_p, it["items"], it["sec"], it["title"], cur_p, TOTAL_PAGES, dpi=165)
        pdf_parts.append(out_p)
        cur_p += 1
    if cur_p % 30 < 2:
        print(f"  progress: {min(cur_p, TOTAL_PAGES)}/{TOTAL_PAGES}")

# Clean up scratch surface
cairo.cairo_destroy(_SCRATCH_CR)
cairo.cairo_surface_destroy(_SCRATCH_SURF)

# Merge into one clean print-ready PDF via Ghostscript
print("Merging final PDF via Ghostscript...")
list_file = f"{WORK}/merge_list.txt"
with open(list_file, "w") as f:
    for p in pdf_parts:
        f.write(p + "\n")

subprocess.run([
    "gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER",
    "-sDEVICE=pdfwrite",
    "-dCompatibilityLevel=1.5",
    "-dPDFSETTINGS=/ebook",
    "-dColorImageResolution=130",
    "-dGrayImageResolution=130",
    "-dAutoRotatePages=/None",
    f"-sOutputFile={OUT_PDF}",
    f"@{list_file}",
], check=True)

meta = {
    "pdfUrl": "/fasl9-physics8.pdf",
    "fileName": "fasl9-physics8.pdf",
    "downloadName": "فصل-نه-فیزیک-هشتم.pdf",
    "totalPages": TOTAL_PAGES,
    "sourcePages": 190,
    "keptUniqueSourcePages": len(kept_raster) + len(TELEGRAM_EXTRACTED_TO_TEXT),
    "removedDuplicatePages": len(REMOVED_DUPLICATES_AND_ADS),
    "typedDescriptiveCount": len(DATA["descriptive"]),
    "typedMcqCount": len(DATA["mcq"]),
    "fileSizeMB": round(os.path.getsize(OUT_PDF) / (1024 * 1024), 2),
    "sectionJumps": section_jumps,
}
with open("src/data/generatedPdfMeta.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("SUCCESS:", json.dumps(meta, ensure_ascii=False, indent=2))
