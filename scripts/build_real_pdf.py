#!/usr/bin/env python3
"""
Builds the REAL, print-ready A4 Persian PDF booklet:
  public/fasl9-physics8.pdf
Uses:
  - Ghostscript to render crisp selected pages from public/assets/aistudio/ilovepdf_merged_42d94904.pdf
  - ImageMagick trim/resize for clean image-test crops & grid layouts
  - Cairo + Pango (HarfBuzz + FriBidi + Noto Kufi/Sans Arabic) for pure vector Persian cover,
    table of contents, section dividers, running headers/footers, and framed composite pages
  - Ghostscript merge to emit one clean, compressed, downloadable A4 PDF.
"""
import ctypes
import math
import os
import subprocess
import sys

SRC_PDF = "public/assets/aistudio/ilovepdf_merged_42d94904.pdf"
OUT_PDF = "public/fasl9-physics8.pdf"
WORK = "/tmp/fasl9_build"

A4_W = 595.28
A4_H = 841.89

os.makedirs(WORK, exist_ok=True)
os.makedirs(f"{WORK}/pages", exist_ok=True)
os.makedirs(f"{WORK}/imgs", exist_ok=True)
os.makedirs(f"{WORK}/vecs", exist_ok=True)

# ---------------------------------------------------------------------------
# Cairo + Pango bindings (pure vector Persian RTL rendering)
# ---------------------------------------------------------------------------
cairo = ctypes.CDLL("libcairo.so.2")
pango = ctypes.CDLL("libpango-1.0.so.0")
pc = ctypes.CDLL("libpangocairo-1.0.so.0")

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
cairo.cairo_set_dash.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double]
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
gobj = ctypes.CDLL("libgobject-2.0.so.0")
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

def draw_text(cr, text, x, y, width, font_str, color_hex, align=ALIGN_RIGHT, direction=DIR_RTL, line_spacing=1.25):
    layout = pc.pango_cairo_create_layout(cr)
    ctx = pango.pango_layout_get_context(layout)
    pango.pango_context_set_base_dir(ctx, direction)
    fd = pango.pango_font_description_from_string(font_str.encode("utf-8"))
    pango.pango_layout_set_font_description(layout, fd)
    pango.pango_layout_set_width(layout, int(width * PANGO_SCALE))
    pango.pango_layout_set_alignment(layout, align)
    pango.pango_layout_set_line_spacing(layout, ctypes.c_float(line_spacing))
    pango.pango_layout_set_text(layout, text.encode("utf-8"), -1)
    w = ctypes.c_int()
    h = ctypes.c_int()
    pango.pango_layout_get_pixel_size(layout, ctypes.byref(w), ctypes.byref(h))
    set_rgb(cr, color_hex)
    cairo.cairo_move_to(cr, x, y)
    pc.pango_cairo_show_layout(cr, layout)
    pango.pango_font_description_free(fd)
    gobj.g_object_unref(layout)
    return w.value, h.value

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
        dw = iw * scale
        dh = ih * scale
        ox = x + (box_w - dw) / 2.0
        oy = y + (box_h - dh) / 2.0
        cairo.cairo_save(cr)
        cairo.cairo_translate(cr, ox, oy)
        cairo.cairo_scale(cr, scale, scale)
        cairo.cairo_set_source_surface(cr, surf, 0, 0)
        cairo.cairo_paint(cr)
        cairo.cairo_restore(cr)
    cairo.cairo_surface_destroy(surf)

def draw_running_chrome(cr, section_label, page_num, total_pages, subtitle=None):
    # Subtle top bar with generous clearance above the rule
    set_rgb(cr, "#1E3A8A")
    cairo.cairo_rectangle(cr, 26, 24, A4_W - 52, 1.3)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W - 92, 23.4, 66, 2.5)
    cairo.cairo_fill(cr)
    draw_text(cr, "فصل نه فیزیک هشتم", A4_W - 190, 6.5, 164, "Noto Kufi Arabic Bold 7.2", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.0)
    hdr_left = f"{section_label}" + (f" · {subtitle}" if subtitle else "")
    if len(hdr_left) > 58:
        hdr_left = hdr_left[:56] + "…"
    draw_text(cr, hdr_left, 26, 7.2, 360, "Noto Sans Arabic 6.8", "#57534E", ALIGN_LEFT, DIR_RTL, 1.0)
    # Subtle bottom bar
    set_rgb(cr, "#D6D3D1")
    cairo.cairo_rectangle(cr, 26, A4_H - 27, A4_W - 52, 0.7)
    cairo.cairo_fill(cr)
    draw_text(cr, f"صفحه {to_fa(page_num)} از {to_fa(total_pages)}", 26, A4_H - 22.5, 140, "Noto Sans Arabic Bold 7.2", "#1E3A8A", ALIGN_LEFT, DIR_RTL, 1.0)
    draw_text(cr, "الکتریسیته ساکن · جریان الکتریکی · قانون اهم · مدارها و بانک تست", A4_W - 380, A4_H - 22, 354, "Noto Sans Arabic 6.5", "#78716C", ALIGN_RIGHT, DIR_RTL, 1.0)

# ---------------------------------------------------------------------------
# Draw Cover Page (Pure Vector)
# ---------------------------------------------------------------------------
def build_cover(out_path, total_pages, kept_count, removed_count):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)

    # Cream paper outer border + deep royal navy cover body
    set_rgb(cr, "#0F2557")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)

    # Subtle diagonal architectural bands
    set_rgb(cr, "#163372", 0.55)
    cairo.cairo_new_path(cr)
    cairo.cairo_move_to(cr, 0, 0)
    cairo.cairo_line_to(cr, A4_W, 0)
    cairo.cairo_line_to(cr, A4_W, 300)
    cairo.cairo_line_to(cr, 0, 420)
    cairo.cairo_fill(cr)

    # Gold outer editorial frame
    set_rgb(cr, "#D9A441")
    cairo.cairo_set_line_width(cr, 2.0)
    cairo.cairo_rectangle(cr, 24, 24, A4_W - 48, A4_H - 48)
    cairo.cairo_stroke(cr)
    set_rgb(cr, "#D9A441", 0.45)
    cairo.cairo_set_line_width(cr, 0.7)
    cairo.cairo_rectangle(cr, 32, 32, A4_W - 64, A4_H - 64)
    cairo.cairo_stroke(cr)

    # Subtle grid dots inside top zone
    set_rgb(cr, "#FFFFFF", 0.06)
    for gx in range(56, int(A4_W - 40), 28):
        for gy in range(56, 360, 28):
            cairo.cairo_new_path(cr)
            cairo.cairo_arc(cr, gx, gy, 1.0, 0, 2 * math.pi)
            cairo.cairo_fill(cr)

    # Top label
    draw_text(cr, "علوم تجربی پایه هشتم  ·  جزوه جامع چاپی و بانک تست", 60, 62, A4_W - 120,
              "Noto Sans Arabic Bold 11.5", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.2)
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W / 2 - 48, 92, 96, 2.2)
    cairo.cairo_fill(cr)

    # Geometric Atom + Electric Circuit Art (center upper)
    cx, cy = A4_W / 2, 232
    for ang in (0, 60, -60):
        cairo.cairo_save(cr)
        cairo.cairo_translate(cr, cx, cy)
        cairo.cairo_rotate(cr, math.radians(ang))
        cairo.cairo_scale(cr, 1.0, 0.36)
        cairo.cairo_new_path(cr)
        cairo.cairo_arc(cr, 0, 0, 108, 0, 2 * math.pi)
        set_rgb(cr, "#93C5FD", 0.55)
        cairo.cairo_set_line_width(cr, 2.2)
        cairo.cairo_stroke(cr)
        cairo.cairo_restore(cr)
    # Electrons on orbits
    for ex, ey in [(cx + 108, cy), (cx - 54, cy + 78), (cx + 52, cy - 82)]:
        cairo.cairo_new_path(cr)
        cairo.cairo_arc(cr, ex, ey, 6.5, 0, 2 * math.pi)
        set_rgb(cr, "#FCD34D")
        cairo.cairo_fill(cr)
    # Outer charge ring
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, cx, cy, 34, 0, 2 * math.pi)
    set_rgb(cr, "#1E40AF", 0.85)
    cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, cx, cy, 34, 0, 2 * math.pi)
    set_rgb(cr, "#FCD34D")
    cairo.cairo_set_line_width(cr, 2.0)
    cairo.cairo_stroke(cr)
    # Crisp lightning bolt in center
    cairo.cairo_new_path(cr)
    cairo.cairo_move_to(cr, cx + 6, cy - 20)
    cairo.cairo_line_to(cr, cx - 10, cy + 2)
    cairo.cairo_line_to(cr, cx + 1, cy + 2)
    cairo.cairo_line_to(cr, cx - 6, cy + 20)
    cairo.cairo_line_to(cr, cx + 11, cy - 3)
    cairo.cairo_line_to(cr, cx, cy - 3)
    set_rgb(cr, "#FCD34D")
    cairo.cairo_fill(cr)

    # Subtle circuit trace flanking horizontally
    set_rgb(cr, "#93C5FD", 0.32)
    cairo.cairo_set_line_width(cr, 1.4)
    cairo.cairo_move_to(cr, 62, cy)
    cairo.cairo_line_to(cr, cx - 122, cy)
    cairo.cairo_stroke(cr)
    cairo.cairo_move_to(cr, cx + 122, cy)
    cairo.cairo_line_to(cr, A4_W - 62, cy)
    cairo.cairo_stroke(cr)
    for dx in (62, cx - 122, cx + 122, A4_W - 62):
        cairo.cairo_new_path(cr)
        cairo.cairo_arc(cr, dx, cy, 3.8, 0, 2 * math.pi)
        set_rgb(cr, "#93C5FD", 0.6)
        cairo.cairo_fill(cr)

    # Main Title Banner (1 single crisp grand line!)
    _, th = draw_text(cr, "فصل نه فیزیک هشتم", 44, 378, A4_W - 88,
                      "Noto Kufi Arabic Bold 28", "#FFFFFF", ALIGN_CENTER, DIR_RTL, 1.15)
    sub_y = 378 + th + 12
    _, sh = draw_text(cr, "الکتریسیته ساکن · جریان الکتریکی · قانون اهم · مدارها و باتری‌ها",
                      48, sub_y, A4_W - 96, "Noto Sans Arabic Bold 10.5", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.2)

    rule_y = sub_y + sh + 16
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, A4_W / 2 - 115, rule_y, 230, 1.5)
    cairo.cairo_fill(cr)

    # Light cream inset card listing exactly what is inside this real printed booklet
    card_y = rule_y + 22
    card_h = 178
    set_rgb(cr, "#F8F6F1")
    rounded_rect(cr, 52, card_y, A4_W - 104, card_h, 10)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_set_line_width(cr, 1.4)
    rounded_rect(cr, 52, card_y, A4_W - 104, card_h, 10)
    cairo.cairo_stroke(cr)

    _, ch = draw_text(cr, "آنچه عیناً و بدون کم‌و‌کاست در این کتابچه گردآوری شده است:",
                      68, card_y + 14, A4_W - 136, "Noto Kufi Arabic Bold 10", "#0F2557", ALIGN_CENTER, DIR_RTL, 1.15)
    items = [
        "۱. درسنامه کامل استاد با تمام شکل‌ها (الکتریسیته ساکن، جریان، مقاومت، مدارها و باتری‌ها)",
        "۲. اینفوگرافیک‌ها، کارت‌های فرمول (q=±ne, I=q/t, V=IR, R=ρL/A) و ۱۱ نماد مداری",
        "۳. مسائل مدارها، آزمون کاویان، کاربرگ‌ها، ۹۰ سوال تشریحی ۲۰شو و تمرین‌های کتاب",
        "۴. تمام تست‌های اصلی، بانک الکتریسیته ساکن، تست‌های تصویری و تیزهوشان + پاسخنامه‌ها",
    ]
    yy = card_y + 14 + ch + 14
    for it in items:
        _, ih = draw_text(cr, it, 68, yy, A4_W - 136, "Noto Sans Arabic 8.4", "#292524", ALIGN_RIGHT, DIR_RTL, 1.2)
        yy += max(ih, 16) + 11

    # Bottom Stats Strip
    stats_y = card_y + card_h + 18
    stats = [
        (f"{to_fa(total_pages)} صفحه", "نسخه نهایی آماده چاپ A4"),
        (f"{to_fa(kept_count)} برگ اصلی", "تمام صفحات یکتای استاد و تست‌ها"),
        (f"{to_fa(removed_count)} صفحه حذف", "موارد تکراری، تبلیغات و صفحه سفید"),
    ]
    col_w = (A4_W - 104) / 3.0
    for i, (big, small) in enumerate(stats):
        bx = 52 + i * col_w
        _, bh = draw_text(cr, big, bx + 4, stats_y, col_w - 8, "Noto Kufi Arabic Bold 13", "#FCD34D", ALIGN_CENTER, DIR_RTL, 1.1)
        draw_text(cr, small, bx + 4, stats_y + bh + 4, col_w - 8, "Noto Sans Arabic 7.2", "#E0E7FF", ALIGN_CENTER, DIR_RTL, 1.15)
        if i < 2:
            set_rgb(cr, "#D9A441", 0.4)
            cairo.cairo_rectangle(cr, bx + col_w, stats_y + 4, 0.8, 36)
            cairo.cairo_fill(cr)

    draw_text(cr, "تدوین، مرتب‌سازی و حذف کامل تکرارها از فایل مرجع ۱۹۰ صفحه‌ای  ·  چاپ استاندارد A4",
              48, A4_H - 46, A4_W - 96, "Noto Sans Arabic 7.4", "#CBD5E1", ALIGN_CENTER, DIR_RTL, 1.1)

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Draw Table of Contents Page (Pure Vector with real page numbers)
# ---------------------------------------------------------------------------
def build_toc(out_path, toc_rows, removed_summary, total_pages):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)

    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)

    draw_running_chrome(cr, "فهرست مطالب و گزارش تصفیه", 2, total_pages)

    draw_text(cr, "فهرست مطالب کتابچه", 40, 38, A4_W - 80,
              "Noto Kufi Arabic Bold 17.5", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
    draw_text(cr, "تمامی صفحات یکتای جزوه استاد، تصاویر تست‌ها و پاسخنامه‌ها بدون کم‌و‌کاست و بدون تکرار در ۵ بخش:",
              40, 72, A4_W - 80, "Noto Sans Arabic 8.2", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.15)

    set_rgb(cr, "#1E3A8A")
    cairo.cairo_rectangle(cr, 40, 94, A4_W - 80, 1.8)
    cairo.cairo_fill(cr)

    y = 102
    for row in toc_rows:
        if row["kind"] == "section":
            set_rgb(cr, "#EEF2FF")
            rounded_rect(cr, 40, y, A4_W - 80, 21, 4)
            cairo.cairo_fill(cr)
            set_rgb(cr, "#1E3A8A")
            cairo.cairo_rectangle(cr, A4_W - 44.5, y, 4.5, 21)
            cairo.cairo_fill(cr)
            draw_text(cr, row["title"], 124, y + 3, A4_W - 178,
                      "Noto Kufi Arabic Bold 8.4", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.0)
            draw_text(cr, f"صفحه {to_fa(row['start'])}", 48, y + 4, 76,
                      "Noto Sans Arabic Bold 7.6", "#1E3A8A", ALIGN_LEFT, DIR_RTL, 1.0)
            y += 24
        else:
            draw_text(cr, f"•  {row['title']}", 124, y + 0.5, A4_W - 172,
                      "Noto Sans Arabic 7.5", "#292524", ALIGN_RIGHT, DIR_RTL, 1.0)
            prange = f"{to_fa(row['start'])}" if row["start"] == row["end"] else f"{to_fa(row['start'])} تا {to_fa(row['end'])}"
            draw_text(cr, prange, 48, y + 1, 76,
                      "Noto Sans Arabic 7.2", "#57534E", ALIGN_LEFT, DIR_RTL, 1.0)
            set_rgb(cr, "#E7E5E4")
            cairo.cairo_rectangle(cr, 48, y + 15.5, A4_W - 96, 0.5)
            cairo.cairo_fill(cr)
            y += 17.2

    # Deduplication audit box neatly above the footer with zero overflow
    box_y = y + 14
    box_h = A4_H - 38 - box_y
    set_rgb(cr, "#FFFBEB")
    rounded_rect(cr, 40, box_y, A4_W - 80, box_h, 7)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_set_line_width(cr, 1.0)
    rounded_rect(cr, 40, box_y, A4_W - 80, box_h, 7)
    cairo.cairo_stroke(cr)

    _, rh = draw_text(cr, "گزارش دقیق حذف صفحات تکراری و تبلیغاتی از فایل مرجع ۱۹۰ صفحه‌ای",
                      54, box_y + 8, A4_W - 108, "Noto Kufi Arabic Bold 8.2", "#92400E", ALIGN_RIGHT, DIR_RTL, 1.05)
    ry = box_y + 8 + rh + 7
    for line in removed_summary:
        _, lh = draw_text(cr, f"—  {line}", 54, ry, A4_W - 108,
                          "Noto Sans Arabic 7.0", "#451A03", ALIGN_RIGHT, DIR_RTL, 1.08)
        ry += max(lh, 11.5) + 4

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Draw Section Divider Page (Pure Vector, Print-Friendly)
# ---------------------------------------------------------------------------
def build_divider(out_path, badge, title, subtitle, bullets, page_num, total_pages, accent="#1E3A8A"):
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)

    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)

    # Top accent band (ink-friendly!)
    set_rgb(cr, accent)
    cairo.cairo_rectangle(cr, 0, 0, A4_W, 240)
    cairo.cairo_fill(cr)
    set_rgb(cr, "#D9A441")
    cairo.cairo_rectangle(cr, 0, 240, A4_W, 6)
    cairo.cairo_fill(cr)

    # Subtle decorative circle on left
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, 90, 120, 95, 0, 2 * math.pi)
    set_rgb(cr, "#FFFFFF", 0.06)
    cairo.cairo_fill(cr)
    cairo.cairo_new_path(cr)
    cairo.cairo_arc(cr, 90, 120, 62, 0, 2 * math.pi)
    set_rgb(cr, "#FCD34D", 0.16)
    cairo.cairo_set_line_width(cr, 1.6)
    cairo.cairo_stroke(cr)

    _, bh = draw_text(cr, badge, 48, 62, A4_W - 96, "Noto Sans Arabic Bold 10.5", "#FCD34D", ALIGN_RIGHT, DIR_RTL, 1.15)
    ty = 62 + bh + 10
    _, th = draw_text(cr, title, 48, ty, A4_W - 96, "Noto Kufi Arabic Bold 22", "#FFFFFF", ALIGN_RIGHT, DIR_RTL, 1.15)
    draw_text(cr, subtitle, 48, ty + th + 12, A4_W - 96, "Noto Sans Arabic 9.8", "#E0E7FF", ALIGN_RIGHT, DIR_RTL, 1.25)

    # Sub-items card with auto-fitted single/double line padding
    draw_text(cr, "محتوای این بخش:", 52, 290, A4_W - 104,
              "Noto Kufi Arabic Bold 11.5", accent, ALIGN_RIGHT, DIR_RTL, 1.15)
    by = 326
    for idx, b in enumerate(bullets, 1):
        card_h = 56
        set_rgb(cr, "#F8F6F1")
        rounded_rect(cr, 52, by, A4_W - 104, card_h, 7)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#E7E5E4")
        cairo.cairo_set_line_width(cr, 0.8)
        rounded_rect(cr, 52, by, A4_W - 104, card_h, 7)
        cairo.cairo_stroke(cr)
        set_rgb(cr, accent)
        cairo.cairo_rectangle(cr, A4_W - 57.5, by, 5.5, card_h)
        cairo.cairo_fill(cr)
        draw_text(cr, f"{to_fa(idx)}.  {b}", 66, by + 18, A4_W - 134,
                  "Noto Sans Arabic Bold 8.8", "#1C1917", ALIGN_RIGHT, DIR_RTL, 1.2)
        by += card_h + 14

    # Minimal footer
    set_rgb(cr, "#D6D3D1")
    cairo.cairo_rectangle(cr, 28, A4_H - 28, A4_W - 56, 0.7)
    cairo.cairo_fill(cr)
    draw_text(cr, f"صفحه {to_fa(page_num)} از {to_fa(total_pages)}", 28, A4_H - 24, 150,
              "Noto Sans Arabic Bold 8", accent, ALIGN_LEFT, DIR_RTL, 1.0)
    draw_text(cr, "فصل نه فیزیک هشتم  ·  کتابچه جامع چاپ‌شده", A4_W - 330, A4_H - 23.5, 302,
              "Noto Sans Arabic 7.5", "#78716C", ALIGN_RIGHT, DIR_RTL, 1.0)

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Render source page to PNG (crisp 145 DPI for readable print & fast PDF)
# ---------------------------------------------------------------------------
def render_src_png(src_page, dpi=145, trim=False):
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
            "-bordercolor", "#FFFFFF", "-border", "10x10", out_png
        ], check=True)
        return out_png
    return raw

# ---------------------------------------------------------------------------
# Draw Single / Composite A4 Content Page with crisp header/footer & frames
# ---------------------------------------------------------------------------
def build_single_page(out_path, src_page, section_label, subtitle, page_num, total_pages, trim=False, dpi=135, frame=False):
    png = render_src_png(src_page, dpi=dpi, trim=trim)
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, section_label, page_num, total_pages, subtitle)
    place_png_fit(
        cr, png, 22, 30, A4_W - 44, A4_H - 64,
        border_color="#CBD5E1" if frame else None,
        pad=6 if frame else 0,
        bg_hex="#FFFFFF"
    )
    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

def build_grid_page(out_path, items, cols, rows, section_label, page_title, page_num, total_pages, dpi=140, trim=True, caption_prefix=None):
    """items: list of (src_page, caption)"""
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, section_label, page_num, total_pages, page_title)

    draw_text(cr, page_title, 28, 32, A4_W - 56,
              "Noto Kufi Arabic Bold 10.5", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
    top = 56
    bottom = 38
    left = 26
    gap = 12
    grid_w = A4_W - 2 * left
    grid_h = A4_H - top - bottom
    cell_w = (grid_w - (cols - 1) * gap) / cols
    cell_h = (grid_h - (rows - 1) * gap) / rows

    for idx, (sp, cap) in enumerate(items):
        r = idx // cols
        c = idx % cols
        # RTL visual order for 2-column grids (first item on right!)
        draw_c = (cols - 1 - c) if cols > 1 else 0
        x = left + draw_c * (cell_w + gap)
        y = top + r * (cell_h + gap)
        png = render_src_png(sp, dpi=dpi, trim=trim)
        # Card frame
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, x, y, cell_w, cell_h, 5)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#CBD5E1")
        cairo.cairo_set_line_width(cr, 0.9)
        rounded_rect(cr, x, y, cell_w, cell_h, 5)
        cairo.cairo_stroke(cr)
        # Header label inside frame
        cap_h = 20 if cap else 0
        if cap:
            set_rgb(cr, "#EEF2FF")
            cairo.cairo_rectangle(cr, x + 0.6, y + 0.6, cell_w - 1.2, cap_h)
            cairo.cairo_fill(cr)
            draw_text(cr, cap, x + 8, y + 3.2, cell_w - 16,
                      "Noto Sans Arabic Bold 8", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.0)
        place_png_fit(cr, png, x + 4, y + cap_h + 3, cell_w - 8, cell_h - cap_h - 7)

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

def build_stacked_strips_page(out_path, items, section_label, page_title, page_num, total_pages, dpi=165):
    """Stacks cropped horizontal test-strip images cleanly so every diagram/question prints BIG and sharp."""
    surf = cairo.cairo_pdf_surface_create(out_path.encode("utf-8"), A4_W, A4_H)
    cr = cairo.cairo_create(surf)
    set_rgb(cr, "#FFFFFF")
    cairo.cairo_rectangle(cr, 0, 0, A4_W, A4_H)
    cairo.cairo_fill(cr)
    draw_running_chrome(cr, section_label, page_num, total_pages, page_title)

    draw_text(cr, page_title, 28, 32, A4_W - 56,
              "Noto Kufi Arabic Bold 10.5", "#0F2557", ALIGN_RIGHT, DIR_RTL, 1.1)
    draw_text(cr, "سوالات تصویری و نموداری برش‌خورده از عکس‌های ارسالی (بدون حذف حتی یک تست)",
              28, 52, A4_W - 56, "Noto Sans Arabic 7.8", "#57534E", ALIGN_RIGHT, DIR_RTL, 1.1)

    top = 72
    bottom = 36
    gap = 12
    # Allocate proportional vertical height by item weight
    weights = [w for _, _, w in items]
    total_w = sum(weights)
    avail = A4_H - top - bottom - gap * (len(items) - 1)
    y = top
    for sp, cap, wt in items:
        h = avail * (wt / total_w)
        png = render_src_png(sp, dpi=dpi, trim=True)
        set_rgb(cr, "#FAFAF9")
        rounded_rect(cr, 28, y, A4_W - 56, h, 6)
        cairo.cairo_fill(cr)
        set_rgb(cr, "#94A3B8")
        cairo.cairo_set_line_width(cr, 0.9)
        rounded_rect(cr, 28, y, A4_W - 56, h, 6)
        cairo.cairo_stroke(cr)
        set_rgb(cr, "#EFF6FF")
        cairo.cairo_rectangle(cr, 28.6, y + 0.6, A4_W - 57.2, 20)
        cairo.cairo_fill(cr)
        draw_text(cr, cap, 38, y + 3, A4_W - 76, "Noto Sans Arabic Bold 8.5", "#1E3A8A", ALIGN_RIGHT, DIR_RTL, 1.0)
        place_png_fit(cr, png, 34, y + 23, A4_W - 68, h - 28)
        y += h + gap

    cairo.cairo_show_page(cr)
    cairo.cairo_destroy(cr)
    cairo.cairo_surface_destroy(surf)

# ---------------------------------------------------------------------------
# Book Page Plan (EVERY unique page 1..190 accounted for!)
# ---------------------------------------------------------------------------
REMOVED_PAGES = {
    29, 30,                                 # blank dupes of 50, 51 (50-51 have red answer circles)
    52,                                     # dup answer grid of 42 (42 is cleaner)
    71, 72, 74, 75, 76, 78, 82,             # shadowy phone photos of classic 90 MCQs (31-41)
    73,                                     # dup photo of 79
    77,                                     # dup photo of 60-61
    100,                                    # exact dup of 99
    110,                                    # exact dup of 109
    114, 122,                               # 20shoo purple promo ads
    123, 124, 125, 126, 127, 128, 129, 130, # watermarked 20shoo dupes of 52-59
    133,                                    # dup Telegram screenshot of 84
    138,                                    # dup Telegram screenshot of 62
    140,                                    # dup Telegram screenshot of 141
    143, 144,                               # blurred dupes of 183, 184
    152, 153,                               # exact dupes of 150, 151
    190,                                    # blank page
}

REMOVED_SUMMARY = [
    "صفحات ۷۱، ۷۲، ۷۴، ۷۵، ۷۶، ۷۸ و ۸۲: عکس‌های سایه‌دار از بانک اصلی ۹۰ تستی (نسخه سفید و شفاف ۳۱ تا ۴۱ حفظ شد).",
    "صفحات ۱۲۳ تا ۱۳۰ و ۵۲: نسخه واترمارک‌دار تکراری پاسخنامه تشریحی (نسخه تمیز ۴۲ و ۵۳ تا ۵۹ حفظ شد).",
    "صفحات ۲۹ و ۳۰: نسخه تکراری تست‌های خیلی سبز (نسخه علامت‌دار ۵۰ و ۵۱ حفظ شد).",
    "صفحات ۱۴۳ و ۱۴۴، ۱۵۲ و ۱۵۳، ۱۰۰ و ۱۱۰: کپی‌های کاملاً تکراری صفحات ۱۸۳–۱۸۴، ۱۵۰–۱۵۱، ۹۹ و ۱۰۹.",
    "صفحات ۷۳، ۷۷، ۱۳۳، ۱۳۸ و ۱۴۰: عکس‌های تکراری صفحات ۷۹، ۶۰–۶۱، ۸۴، ۶۲ و ۱۴۱.",
    "صفحات ۱۱۴ و ۱۲۲: کاورهای تبلیغاتی سایت ۲۰شو  ·  صفحه ۱۹۰: صفحه کاملاً سفید.",
]

# Define structured plan of output pages
# Each entry is a dict with kind: divider | single | grid | strips
PLAN = [
    # ---------- SECTION 1: LESSON HANDOUTS ----------
    {
        "kind": "divider",
        "toc_title": "بخش اول: درسنامه جامع استاد (۴۰ صفحه)",
        "badge": "بخش اول از پنج بخش",
        "title": "درسنامه جامع استاد",
        "subtitle": "تمامی صفحات اصلی، آموزش‌ها، مثال‌ها و شکل‌های استاد به ترتیب دقیق آموزشی",
        "accent": "#0F2557",
        "bullets": [
            "الکتریسیته ساکن، اتم، روش‌های باردار کردن، الکتروسکوپ و قانون کولن (۱۶ صفحه)",
            "جریان الکتریکی، اختلاف پتانسیل، جهت قراردادی و ظرفیت باتری (۶ صفحه)",
            "مقاومت الکتریکی، قانون اهم، ابزارهای اندازه‌گیری و مدارهای سری و موازی (۱۱ صفحه)",
            "انواع باتری‌های یک‌بارمصرف و قابل شارژ، کاربردها و نماد باتری (۷ صفحه)",
        ],
    },
    *[
        {"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "الکتریسیته ساکن", "toc_sub": "الکتریسیته ساکن و الکتروسکوپ (جزوه اصلی)" if p == 159 else None, "dpi": 135}
        for p in range(159, 175)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "جریان الکتریکی و پتانسیل", "toc_sub": "جریان الکتریکی و اختلاف پتانسیل" if p == 7 else None, "dpi": 135}
        for p in range(7, 13)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "مقاومت، قانون اهم و مدارها", "toc_sub": "مقاومت، قانون اهم و مدارهای سری و موازی" if p == 13 else None, "dpi": 135}
        for p in range(13, 24)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۱ · درسنامه استاد", "sub": "انواع باتری‌ها و کاربردها", "toc_sub": "انواع باتری‌ها و نماد باتری" if p == 43 else None, "dpi": 135}
        for p in range(43, 50)
    ],

    # ---------- SECTION 2: INFOGRAPHICS, FORMULAS & SYMBOLS ----------
    {
        "kind": "divider",
        "toc_title": "بخش دوم: اینفوگرافیک‌ها، فرمول‌ها و نمادها",
        "badge": "بخش دوم از پنج بخش",
        "title": "اینفوگرافیک‌ها و کارت‌های فرمول",
        "subtitle": "مرور سریع شب امتحان با چیدمان فشرده و باکیفیت A4 برای چاپ بهتر",
        "accent": "#9A3412",
        "bullets": [
            "اینفوگرافیک جهت جریان، رابطه I=Δq/Δt، اختلاف پتانسیل و قانون اهم",
            "رابطه مقاومت سیم، نصب ولت‌سنج و آمپرسنج، جدول دست‌نویس فرمول‌ها",
            "جدول ۱۱ نماد مهم مدارهای الکترونیکی و پوستر جامع مقاومت‌ها",
            "۵ کارت جمع‌بندی فرمول‌های فیزیک هشتم (بار، ولتاژ، اهم، مدار سری و موازی)",
        ],
    },
    {
        "kind": "grid", "cols": 2, "rows": 2, "sec": "بخش ۲ · اینفوگرافیک‌ها",
        "title": "کارت‌های آموزشی: جریان، ولتاژ و قانون اهم", "toc_sub": "اینفوگرافیک جریان، ولتاژ و قانون اهم",
        "items": [(86, "جهت قراردادی جریان الکتریکی"), (87, "جریان الکتریکی (I = Δq / Δt)"), (88, "اختلاف پتانسیل / ولتاژ (V = W / q)"), (89, "قانون اهم (V = I × R)")],
    },
    {
        "kind": "grid", "cols": 2, "rows": 2, "sec": "بخش ۲ · اینفوگرافیک‌ها",
        "title": "مقاومت سیم، ابزارهای اندازه‌گیری و جدول فرمول‌ها", "toc_sub": "مقاومت سیم، ولت‌سنج/آمپرسنج و فرمول‌ها",
        "items": [(90, "عوامل مؤثر بر مقاومت سیم (R = ρL/A)"), (96, "نکته کلیدی قانون اهم"), (105, "نحوه اتصال ولت‌سنج و آمپرسنج"), (108, "جدول دست‌نویس فرمول‌های فصل")],
    },
    {
        "kind": "grid", "cols": 2, "rows": 1, "sec": "بخش ۲ · اینفوگرافیک‌ها",
        "title": "نمادهای مهم مدارهای الکترونیکی (۱۱ نماد استاندارد)", "toc_sub": "نمادهای الکترونیکی و پوستر مقاومت‌ها",
        "items": [(103, "جدول رنگی نمادهای مداری"), (104, "نسخه شفاف مناسب چاپ")],
    },
    {"kind": "single", "src": 113, "sec": "بخش ۲ · اینفوگرافیک‌ها", "sub": "پوستر جامع مقاومت‌ها", "dpi": 150, "trim": True, "frame": True},
    {
        "kind": "grid", "cols": 2, "rows": 2, "sec": "بخش ۲ · کارت‌های فرمول",
        "title": "کارت‌های جمع‌بندی فرمول‌های فصل نه", "toc_sub": "کارت‌های جمع‌بندی فرمول‌ها (۵ کارت)",
        "items": [(154, "نقشه فرمول‌های الکتریسیته"), (155, "بار، ولتاژ و جریان"), (156, "مثلث قانون اهم"), (157, "به‌هم‌بستن مقاومت‌ها")],
    },
    {"kind": "single", "src": 158, "sec": "بخش ۲ · کارت‌های فرمول", "sub": "مقاومت سیم رسانا", "dpi": 145, "trim": True, "frame": True},

    # ---------- SECTION 3: DESCRIPTIVE, EXAMS & WORKSHEETS ----------
    {
        "kind": "divider",
        "toc_title": "بخش سوم: مسائل تشریحی، ۲۰شو و تمرین‌های کتاب",
        "badge": "بخش سوم از پنج بخش",
        "title": "سوالات تشریحی، مسائل و کاربرگ‌ها",
        "subtitle": "مجموعه کامل آزمون‌ها، مسائل مدارها، نکات کلاس، ۹۰ سوال ۲۰شو و تمرین‌های کتاب درسی",
        "accent": "#0F766E",
        "bullets": [
            "مسائل حل‌شده مدارها و مقاومت معادل (۵ صفحه) و آزمون دبیرستان کاویان (۲ صفحه)",
            "کاربرگ جای‌خالی و صحیح‌غلط + دست‌نویس‌های q=±ne و مسئله چهار کره",
            "۱۰ سوال مهم امتحانی الکتروسکوپ و نکات تکمیلی کلاس (بدون تکرار)",
            "۹۰ سوال تشریحی ۲۰شو (بدون تبلیغات) و تمرین‌های کتاب درسی با پاسخنامه چاپی",
        ],
    },
    *[
        {"kind": "single", "src": p, "sec": "بخش ۳ · سوالات تشریحی", "sub": "مسائل مدارها و مقاومت معادل", "toc_sub": "مسائل مدارها و مقاومت معادل" if p == 24 else None, "dpi": 140}
        for p in range(24, 29)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۳ · سوالات تشریحی", "sub": "آزمون دبیرستان کاویان", "toc_sub": "آزمون دبیرستان کاویان" if p == 5 else None, "dpi": 140}
        for p in (5, 6)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۳ · سوالات تشریحی", "sub": "کاربرگ جای‌خالی و صحیح/غلط", "toc_sub": "کاربرگ جای‌خالی و مسائل دست‌نویس" if p == 60 else None, "dpi": 140}
        for p in (60, 61)
    ],
    {
        "kind": "grid", "cols": 2, "rows": 1, "sec": "بخش ۳ · سوالات تشریحی",
        "title": "مسائل دست‌نویس مهم: کوانتیده بودن بار و چهار کره",
        "items": [(62, "فرمول q = ±ne و مثال‌های عددی"), (84, "مسئله ۴ کره با شعاع‌های متفاوت")],
    },
    {"kind": "single", "src": 66, "sec": "بخش ۳ · سوالات تشریحی", "sub": "سوالات مهم الکتروسکوپ (۱ تا ۶)", "toc_sub": "سوالات مهم الکتروسکوپ و تمرین‌های کانال کلاس", "dpi": 140, "trim": True, "frame": True},
    {"kind": "single", "src": 65, "sec": "بخش ۳ · سوالات تشریحی", "sub": "سوال تصویری و تشریحی تکمیلی", "dpi": 145, "trim": True, "frame": True},
    {
        "kind": "grid", "cols": 2, "rows": 1, "sec": "بخش ۳ · سوالات تشریحی",
        "title": "متن کامل ۱۰ سوال امتحانی الکتروسکوپ (تأکید دبیر)",
        "items": [(134, "سوالات ۱ تا ۸ الکتروسکوپ"), (135, "سوالات ۸ تا ۱۰ و نکته آزمون")],
    },
    {
        "kind": "grid", "cols": 2, "rows": 2, "sec": "بخش ۳ · سوالات تشریحی",
        "title": "تمرین‌ها و نکات مهم کانال کلاس (بخش اول)",
        "items": [(131, "تمرین‌های جریان و بار"), (132, "سوالات تکمیلی کلاس"), (136, "پرسش‌های کوتاه تشریحی"), (137, "مثال تصویری")],
    },
    {
        "kind": "grid", "cols": 2, "rows": 1, "sec": "بخش ۳ · سوالات تشریحی",
        "title": "تمرین‌ها و نکات مهم کانال کلاس (بخش دوم)",
        "items": [(139, "سوالات چهارگزینه‌ای کانال"), (141, "مقدار بار پایه الکترون (1.6×10⁻¹⁹)")],
    },
    *[
        {"kind": "single", "src": p, "sec": "بخش ۳ · سوالات تشریحی", "sub": "۹۰ سوال تشریحی ۲۰شو", "toc_sub": "۹۰ سوال تشریحی ۲۰شو (بدون تبلیغات)" if p == 115 else None, "dpi": 140}
        for p in range(115, 122)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۳ · سوالات تشریحی", "sub": "تمرین‌های کتاب درسی و پاسخ", "toc_sub": "تمرین‌های کتاب درسی و کلید چاپی" if p == 79 else None, "dpi": 140}
        for p in (79, 80, 81, 83)
    ],

    # ---------- SECTION 4: EXACT MCQ & IMAGE TESTS ----------
    {
        "kind": "divider",
        "toc_title": "بخش چهارم: بانک کامل تست‌ها و سوالات تصویری",
        "badge": "بخش چهارم از پنج بخش",
        "title": "بانک جامع تست‌ها و سوالات تصویری",
        "subtitle": "تمامی تست‌ها عیناً همراه با تمام شکل‌ها، نمودارها و عکس‌های اصلی در یک بخش منظم",
        "accent": "#1E3A8A",
        "bullets": [
            "نمونه تست‌ها و سوالات تصویری برش‌خورده از عکس‌های ارسالی (بدون حذف حتی یک تست)",
            "بانک اصلی ۹۰ تستی (نسخه سفید و شفاف بدون عکس‌های سایه‌دار تکراری)",
            "بانک تست‌های الکتریسیته ساکن جزوه استاد همراه تست‌های تصویری تکمیلی",
            "تست‌های تیزهوشان و خیلی سبز (نسخه علامت‌دار + صفحات تکمیلی بدون تکرار)",
        ],
    },
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · بانک تست‌ها", "sub": "نمونه آزمون و تست‌های اولیه", "toc_sub": "نمونه تست‌ها و تست‌های تصویری عکس‌گرفته" if p == 1 else None, "dpi": 145}
        for p in (1, 2, 3, 4)
    ],
    {"kind": "single", "src": 63, "sec": "بخش ۴ · تست‌های تصویری", "sub": "۴ تست تصویری الکتریسیته ساکن", "dpi": 150, "trim": True, "frame": True},
    {
        "kind": "strips", "sec": "بخش ۴ · تست‌های تصویری",
        "title": "مجموعه تست‌های تصویری مداری، نموداری و دو کره",
        "items": [
            (107, "تست‌های تصویری ۴۵ تا ۴۹ (نمودار V-I و باتری)", 1.0),
            (109, "تست تصویری ۱۴۹ (آمپرسنج و مقاومت‌های موازی)", 0.72),
            (111, "تست‌های تصویری ۱۴۲ و ۱۴۳ (ولت‌سنج و مقاومت معادل)", 0.72),
            (148, "تست‌های ۲۱ تا ۲۴ (کلاهک الکتروسکوپ و دو کره A و B)", 1.08),
        ],
    },
    {"kind": "single", "src": 85, "sec": "بخش ۴ · تست‌های تصویری", "sub": "برگه تست تکمیلی", "dpi": 145, "trim": True, "frame": True},
    {"kind": "single", "src": 106, "sec": "بخش ۴ · تست‌های تصویری", "sub": "تست‌های تصویری مداری", "dpi": 145, "trim": True, "frame": True},
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · بانک اصلی ۹۰ تستی", "sub": f"تست‌های چهارگزینه‌ای (برگ {to_fa(p - 30)})", "toc_sub": "بانک اصلی ۹۰ تستی (نسخه سفید و شفاف)" if p == 31 else None, "dpi": 145}
        for p in range(31, 42)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · تست‌های الکتریسیته ساکن", "sub": f"جزوه تست استاد (برگ {to_fa(p - 174)})", "toc_sub": "بانک تست الکتریسیته ساکن استاد (۱۵ برگ)" if p == 175 else None, "dpi": 140}
        for p in range(175, 190)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · تست‌های تصویری تکمیلی", "sub": "سوالات تصویری الکتریسیته و مدار", "toc_sub": "تست‌های تصویری تکمیلی (۱۴۲ تا ۱۵۱)" if p == 142 else None, "dpi": 140}
        for p in (142, 145, 146, 147, 149, 150, 151)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · تیزهوشان و خیلی سبز", "sub": "نسخه علامت‌دار با کلید قرمز", "toc_sub": "تست‌های تیزهوشان و خیلی سبز (بدون تکرار)" if p == 50 else None, "dpi": 145, "frame": True}
        for p in (50, 51)
    ],
    {"kind": "single", "src": 91, "sec": "بخش ۴ · تیزهوشان و خیلی سبز", "sub": "تست‌های مداری و اهم", "dpi": 145},
    *[
        {"kind": "single", "src": p, "sec": "بخش ۴ · تیزهوشان و خیلی سبز", "sub": "تست‌های سطح بالا", "dpi": 140}
        for p in (97, 98, 99, 101, 102, 112)
    ],

    # ---------- SECTION 5: ANSWER KEYS & FULL SOLUTIONS ----------
    {
        "kind": "divider",
        "toc_title": "بخش پنجم: کلیدها و پاسخنامه‌های تشریحی",
        "badge": "بخش پنجم از پنج بخش",
        "title": "پاسخنامه‌ها و کلیدهای تستی",
        "subtitle": "کلیدهای تستی و حل تشریحی گام‌به‌گام تمامی مجموعه‌های تست این کتابچه",
        "accent": "#7C2D12",
        "bullets": [
            "کلید تستی تمیز و پاسخنامه تشریحی کامل بانک ۹۰ تستی (بدون واترمارک تکراری)",
            "کلیدهای دست‌نویس تست‌های تکمیلی (صفحات ۶۴ و ۶۷ در یک صفحه A4 مرتب)",
            "پاسخنامه‌های تشریحی چاپی تست‌های الکتریسیته ساکن (صفحات ۶۸ تا ۷۰)",
            "پاسخنامه تشریحی کامل تست‌های تیزهوشان و خیلی سبز (صفحات ۹۲ تا ۹۵)",
        ],
    },
    {"kind": "single", "src": 42, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه کلیدی ۹۰ تست اصلی", "toc_sub": "کلید و پاسخنامه تشریحی ۹۰ تست اصلی", "dpi": 150},
    *[
        {"kind": "single", "src": p, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه تشریحی ۹۰ تست اصلی", "dpi": 145}
        for p in range(53, 60)
    ],
    {
        "kind": "grid", "cols": 2, "rows": 1, "sec": "بخش ۵ · پاسخنامه‌ها",
        "title": "کلیدهای دست‌نویس تست‌های کلاسی", "toc_sub": "کلید دست‌نویس و پاسخنامه چاپی تکمیلی",
        "items": [(64, "کلید تست‌های ۱ تا ۲۱"), (67, "کلید تست‌های تکمیلی (۱ تا ۱۱)")],
    },
    *[
        {"kind": "single", "src": p, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه تشریحی الکتریسیته", "dpi": 140}
        for p in (68, 69, 70)
    ],
    *[
        {"kind": "single", "src": p, "sec": "بخش ۵ · پاسخنامه‌ها", "sub": "پاسخنامه تشریحی تیزهوشان و خیلی سبز", "toc_sub": "پاسخنامه تشریحی تیزهوشان و خیلی سبز" if p == 92 else None, "dpi": 140}
        for p in (92, 93, 94, 95)
    ],
]

# Verify 100% page coverage: kept ∪ removed == {1..190}
kept_src = set()
for entry in PLAN:
    if entry["kind"] == "single":
        assert entry["src"] not in kept_src, f"Duplicate src in PLAN: {entry['src']}"
        kept_src.add(entry["src"])
    elif entry["kind"] in ("grid", "strips"):
        for it in entry["items"]:
            sp = it[0]
            assert sp not in kept_src, f"Duplicate src in PLAN: {sp}"
            kept_src.add(sp)

overlap = kept_src & REMOVED_PAGES
missing = set(range(1, 191)) - (kept_src | REMOVED_PAGES)
assert not overlap, f"Overlap between kept & removed: {sorted(overlap)}"
assert not missing, f"Missing pages not accounted for: {sorted(missing)}"
print(f"AUDIT OK: {len(kept_src)} unique source pages KEPT, {len(REMOVED_PAGES)} duplicate/ad/blank pages REMOVED (total 190).")

# Precompute real page numbers & TOC
# Page 1 = Cover, Page 2 = TOC, Page 3.. = PLAN
TOTAL_PAGES = 2 + len(PLAN)
toc_rows = []
cur_page = 3
last_sub_idx = None
for entry in PLAN:
    if entry["kind"] == "divider":
        toc_rows.append({"kind": "section", "title": entry["toc_title"], "start": cur_page, "end": cur_page})
        last_sub_idx = None
    elif entry.get("toc_sub"):
        toc_rows.append({"kind": "sub", "title": entry["toc_sub"], "start": cur_page, "end": cur_page})
        last_sub_idx = len(toc_rows) - 1
    else:
        if last_sub_idx is not None:
            toc_rows[last_sub_idx]["end"] = cur_page
    cur_page += 1

# Also update end of previous sub rows neatly where needed
print(f"Building {TOTAL_PAGES} total A4 PDF pages...")

pdf_parts = []
cover_pdf = f"{WORK}/pages/0001_cover.pdf"
build_cover(cover_pdf, TOTAL_PAGES, len(kept_src), len(REMOVED_PAGES))
pdf_parts.append(cover_pdf)

toc_pdf = f"{WORK}/pages/0002_toc.pdf"
build_toc(toc_pdf, toc_rows, REMOVED_SUMMARY, TOTAL_PAGES)
pdf_parts.append(toc_pdf)

# Emit a tiny JS metadata file so the web app's section jump buttons point to EXACT real pages!
section_jumps = [{"label": "جلد", "page": 1}, {"label": "فهرست", "page": 2}]
for idx, entry in enumerate(PLAN):
    pnum = 3 + idx
    out_p = f"{WORK}/pages/{pnum:04d}.pdf"
    if entry["kind"] == "divider":
        short = entry["title"]
        if "پاسخنامه" in short: short = "پاسخنامه‌ها"
        elif "درسنامه" in short: short = "درسنامه استاد"
        elif "اینفوگرافیک" in short: short = "فرمول و نمادها"
        elif "تشریحی" in short: short = "تشریحی و ۲۰شو"
        elif "تست" in short: short = "بانک تست و تصاویر"
        section_jumps.append({"label": short, "page": pnum})
        build_divider(out_p, entry["badge"], entry["title"], entry["subtitle"], entry["bullets"], pnum, TOTAL_PAGES, entry["accent"])
    elif entry["kind"] == "single":
        build_single_page(
            out_p, entry["src"], entry["sec"], entry.get("sub", ""),
            pnum, TOTAL_PAGES,
            trim=entry.get("trim", False), dpi=entry.get("dpi", 140), frame=entry.get("frame", False)
        )
    elif entry["kind"] == "grid":
        build_grid_page(
            out_p, entry["items"], entry["cols"], entry["rows"],
            entry["sec"], entry["title"], pnum, TOTAL_PAGES, dpi=145, trim=True
        )
    elif entry["kind"] == "strips":
        build_stacked_strips_page(
            out_p, entry["items"], entry["sec"], entry["title"], pnum, TOTAL_PAGES, dpi=170
        )
    pdf_parts.append(out_p)
    if pnum % 20 == 0:
        print(f"  rendered {pnum}/{TOTAL_PAGES}...")

# Merge all pages with Ghostscript into ONE crisp print-ready PDF
print("Merging into final PDF via Ghostscript...")
list_file = f"{WORK}/merge_list.txt"
with open(list_file, "w") as f:
    for p in pdf_parts:
        f.write(p + "\n")

subprocess.run([
    "gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER",
    "-sDEVICE=pdfwrite",
    "-dCompatibilityLevel=1.5",
    "-dPDFSETTINGS=/ebook",
    "-dColorImageResolution=145",
    "-dGrayImageResolution=145",
    "-dAutoRotatePages=/None",
    f"-sOutputFile={OUT_PDF}",
    f"@{list_file}",
], check=True)

import json
meta = {
    "pdfUrl": "/fasl9-physics8.pdf",
    "fileName": "fasl9-physics8.pdf",
    "downloadName": "فصل-نه-فیزیک-هشتم.pdf",
    "totalPages": TOTAL_PAGES,
    "sourcePages": 190,
    "keptUniqueSourcePages": len(kept_src),
    "removedDuplicatePages": len(REMOVED_PAGES),
    "fileSizeMB": round(os.path.getsize(OUT_PDF) / (1024 * 1024), 2),
    "sectionJumps": section_jumps,
}
os.makedirs("src/data", exist_ok=True)
with open("src/data/generatedPdfMeta.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("SUCCESS:", json.dumps(meta, ensure_ascii=False, indent=2))
