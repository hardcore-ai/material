#!/usr/bin/env python3
"""Build PowerPoint deck for HCAI C2 E2 — Descubrimiento y Definición del Problema."""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

# Brand colors
BLACK = RGBColor(0x00, 0x00, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIME = RGBColor(0xE4, 0xF0, 0x63)
DARK_GRAY = RGBColor(0x1A, 0x1A, 0x1A)
MID_GRAY = RGBColor(0x55, 0x55, 0x55)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)

# 16:9 slide size
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

IMAGES_DIR = Path("/Users/dannybravo/proyectos/hcai/c2/Estación 2/images")
OUTPUT_PATH = Path("/Users/dannybravo/proyectos/hcai/c2/Estación 2/hcai-c2-e2-deck.pptx")
FONT = "Helvetica Neue"
FONT_FALLBACK = "Arial"


def set_bg_color(slide, color):
    """Set slide background to a solid color."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color=None, line_color=None, line_width=None):
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    rect.shadow.inherit = False
    if fill_color is None:
        rect.fill.background()
    else:
        rect.fill.solid()
        rect.fill.fore_color.rgb = fill_color
    if line_color is None:
        rect.line.fill.background()
    else:
        rect.line.color.rgb = line_color
        if line_width:
            rect.line.width = line_width
    return rect


def add_text(slide, left, top, width, height, text, font_size=18, bold=False,
             color=WHITE, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=FONT, italic=False):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0)
    tf.margin_right = Inches(0)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    tf.vertical_anchor = anchor

    lines = text.split("\n") if isinstance(text, str) else text
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color
    return tb


def add_image_full(slide, image_path, opacity=None):
    """Add image as full-bleed background."""
    pic = slide.shapes.add_picture(str(image_path), 0, 0, SLIDE_W, SLIDE_H)
    if opacity is not None:
        _apply_opacity(pic, opacity)
    return pic


def add_image_right(slide, image_path, left_pct=0.5):
    """Add image filling the right portion of the slide."""
    left = Emu(int(SLIDE_W * left_pct))
    width = SLIDE_W - left
    pic = slide.shapes.add_picture(str(image_path), left, 0, width, SLIDE_H)
    return pic


def add_image_left(slide, image_path, right_pct=0.5):
    """Add image filling the left portion of the slide."""
    width = Emu(int(SLIDE_W * right_pct))
    pic = slide.shapes.add_picture(str(image_path), 0, 0, width, SLIDE_H)
    return pic


def add_image_top_banner(slide, image_path, height_pct=0.5):
    """Add image as a top banner."""
    height = Emu(int(SLIDE_H * height_pct))
    pic = slide.shapes.add_picture(str(image_path), 0, 0, SLIDE_W, height)
    return pic


def _apply_opacity(pic, opacity):
    """Apply opacity to a picture (0.0-1.0)."""
    spPr = pic._element.spPr
    blipFill = spPr.getparent().find(qn('p:blipFill'))
    if blipFill is None:
        return
    blip = blipFill.find(qn('a:blip'))
    if blip is None:
        return
    alphaModFix = etree.SubElement(blip, qn('a:alphaModFix'))
    alphaModFix.set('amt', str(int(opacity * 100000)))


def add_dark_overlay(slide, left, top, width, height, alpha=0.7):
    """Add a semi-transparent dark rectangle for text readability."""
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    rect.shadow.inherit = False
    rect.fill.solid()
    rect.fill.fore_color.rgb = BLACK
    rect.line.fill.background()
    # Apply transparency
    sp = rect.fill._xPr
    solidFill = sp.find(qn('a:solidFill'))
    if solidFill is not None:
        srgbClr = solidFill.find(qn('a:srgbClr'))
        if srgbClr is not None:
            alpha_elem = etree.SubElement(srgbClr, qn('a:alpha'))
            alpha_elem.set('val', str(int(alpha * 100000)))
    return rect


def add_lime_bar(slide, left, top, width=Inches(0.4)):
    """Add a vertical lime accent bar."""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Inches(0.08))
    bar.shadow.inherit = False
    bar.fill.solid()
    bar.fill.fore_color.rgb = LIME
    bar.line.fill.background()
    return bar


def page_number(slide, num, total=29):
    """Add page number in bottom-right corner."""
    add_text(slide, SLIDE_W - Inches(1.5), SLIDE_H - Inches(0.4),
             Inches(1.3), Inches(0.3),
             f"{num} / {total}",
             font_size=10, color=MID_GRAY, align=PP_ALIGN.RIGHT)


def brand_footer(slide):
    """Add small brand mark in bottom-left."""
    add_text(slide, Inches(0.4), SLIDE_H - Inches(0.4),
             Inches(4), Inches(0.3),
             "Hardcore AI by 30X — Estación 2",
             font_size=10, color=MID_GRAY)


# ============================================================
# SLIDE BUILDERS
# ============================================================

def build_slide_01(prs):
    """Portada"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-01-portada.png")
    # Dark gradient at bottom for text
    add_dark_overlay(slide, 0, Inches(4.0), SLIDE_W, Inches(3.5), alpha=0.65)
    add_text(slide, Inches(0.8), Inches(4.3), Inches(12), Inches(0.4),
             "ESTACIÓN 2 — COHORTE 2", font_size=14, color=LIME, bold=True)
    add_text(slide, Inches(0.8), Inches(4.8), Inches(12), Inches(1.6),
             "Descubrimiento y\nDefinición del Problema",
             font_size=44, color=WHITE, bold=True)
    add_text(slide, Inches(0.8), Inches(6.6), Inches(12), Inches(0.4),
             "Hora 1: Frameworks. Hora 2: Práctica.",
             font_size=18, color=LIGHT_GRAY)
    add_text(slide, Inches(0.8), Inches(7.05), Inches(12), Inches(0.35),
             "Danny Bravo — Hardcore AI by 30X",
             font_size=11, color=MID_GRAY)
    page_number(slide, 1)


def build_slide_02(prs):
    """Dinámica de pares"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-02-pares.png", left_pct=0.55)
    add_lime_bar(slide, Inches(0.6), Inches(0.7))
    add_text(slide, Inches(0.6), Inches(0.9), Inches(6.5), Inches(0.5),
             "ANTES DE EMPEZAR", font_size=14, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.3), Inches(6.5), Inches(1.5),
             "Hablen con su compañero",
             font_size=36, color=WHITE, bold=True)
    add_text(slide, Inches(0.6), Inches(2.8), Inches(6.5), Inches(0.5),
             "Dos preguntas:", font_size=16, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(3.4), Inches(6.5), Inches(1.4),
             "1.  ¿Tu problema suena a un OUTPUT (generar algo)\n     o a un WORKFLOW (integrar algo)?",
             font_size=15, color=WHITE)
    add_text(slide, Inches(0.6), Inches(4.8), Inches(6.5), Inches(1.4),
             "2.  ¿Puedes nombrar a alguien que pagaría\n     por esto o lo aprobaría?",
             font_size=15, color=WHITE)
    add_text(slide, Inches(0.6), Inches(6.3), Inches(6.5), Inches(0.4),
             "▸  3 min cada uno · intercambien roles · cámaras encendidas",
             font_size=13, color=LIME, italic=True)
    brand_footer(slide)
    page_number(slide, 2)


def _case_slide(prs, num, image_name, eyebrow, title, bullets, footer_msg):
    """Helper for case study slides (Chegg, Jasper, Duolingo, etc.)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / image_name, left_pct=0.55)
    add_lime_bar(slide, Inches(0.6), Inches(0.7))
    add_text(slide, Inches(0.6), Inches(0.9), Inches(6.5), Inches(0.5),
             eyebrow, font_size=14, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.4), Inches(6.5), Inches(2),
             title, font_size=28, color=WHITE, bold=True)
    y = 3.4
    for b in bullets:
        add_text(slide, Inches(0.6), Inches(y), Inches(6.7), Inches(0.6),
                 f"▸  {b}", font_size=14, color=WHITE)
        y += 0.6
    if footer_msg:
        add_dark_overlay(slide, Inches(0.4), Inches(6.6), Inches(7), Inches(0.55), alpha=0.5)
        add_text(slide, Inches(0.6), Inches(6.65), Inches(6.7), Inches(0.5),
                 footer_msg, font_size=13, color=LIME, italic=True, bold=True)
    page_number(slide, num)


def build_slide_03(prs):
    _case_slide(prs, 3, "slide-03-chegg.png",
                "CASO 1 — EL QUE NO ACTUÓ",
                "Chegg:\n−90% en 9 meses\n→ $1 por acción hoy",
                [
                    "Nov 2022: ChatGPT lanza. Chegg espera.",
                    "Mayo 2026: ~$1/acción. Cut 56% del staff.",
                    "Riesgo de delisting del NYSE.",
                    "\"CheggMate\" (wrapper de GPT-4) flopeó.",
                ],
                "En AI, esperar no es una estrategia. Es una sentencia.")


def build_slide_04(prs):
    _case_slide(prs, 4, "slide-04-jasper.png",
                "CASO 2 — EL WRAPPER SIN MOAT",
                "Jasper:\n$1.2B → revenue\n$120M a $55M",
                [
                    "$125M levantados como \"el futuro del AI writing\".",
                    "Sin moat real: UI bonita sobre API de GPT.",
                    "Pricing SaaS sobre costos de inference.",
                    "2025-2026: pivot duro a enterprise.",
                ],
                "Si se replica en un fin de semana, no hay moat.")


def build_slide_05(prs):
    _case_slide(prs, 5, "slide-05-duolingo.png",
                "CASO 3 — EL QUE EJECUTÓ MAL",
                "Duolingo:\n300K seguidores\nperdidos en semanas",
                [
                    "TENÍA el data moat: años de aprendizaje.",
                    "TENÍA la distribución: cientos de millones.",
                    "Despidos + AI = backlash devastador.",
                    "2026: CEO walkback. Silencio en redes.",
                ],
                "CÓMO implementas AI importa tanto como QUÉ.")


def build_slide_06(prs):
    """El patrón"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-06-patron.png", opacity=0.45)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.35)
    add_lime_bar(slide, Inches(0.6), Inches(0.7))
    add_text(slide, Inches(0.6), Inches(0.9), Inches(12), Inches(0.5),
             "EL PATRÓN", font_size=14, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.4), Inches(12), Inches(0.9),
             "Tres errores. Mismo resultado.",
             font_size=36, color=WHITE, bold=True)

    # 3 columns
    col_y = 3.0
    col_w = 3.8
    cols = [
        ("CHEGG", "No actuó", "→ casi delistado"),
        ("JASPER", "Sin moat", "→ de $1.2B a sobrevivir"),
        ("DUOLINGO", "Mala ejecución", "→ dañado"),
    ]
    for i, (name, error, result) in enumerate(cols):
        x = 0.6 + i * (col_w + 0.3)
        add_rect(slide, Inches(x), Inches(col_y), Inches(col_w), Inches(2.2),
                 fill_color=DARK_GRAY)
        add_text(slide, Inches(x + 0.2), Inches(col_y + 0.2), Inches(col_w - 0.4), Inches(0.5),
                 name, font_size=18, color=LIME, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, Inches(x + 0.2), Inches(col_y + 0.9), Inches(col_w - 0.4), Inches(0.5),
                 error, font_size=20, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, Inches(x + 0.2), Inches(col_y + 1.5), Inches(col_w - 0.4), Inches(0.6),
                 result, font_size=14, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

    add_dark_overlay(slide, Inches(0.4), Inches(5.7), Inches(12.5), Inches(1.0), alpha=0.55)
    add_text(slide, Inches(0.6), Inches(5.85), Inches(12), Inches(0.7),
             "¿Qué hacen diferente los que ganan?",
             font_size=24, color=LIME, italic=True, bold=True, align=PP_ALIGN.CENTER)
    page_number(slide, 6)


def build_slide_07(prs):
    """Dos caminos del builder AI"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_top_banner(slide, IMAGES_DIR / "slide-07-dos-caminos.png", height_pct=0.45)
    add_dark_overlay(slide, 0, 0, SLIDE_W, Inches(3.4), alpha=0.35)
    add_lime_bar(slide, Inches(0.6), Inches(0.5))
    add_text(slide, Inches(0.6), Inches(0.65), Inches(12), Inches(0.4),
             "LOS DOS CAMINOS DEL BUILDER AI", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.05), Inches(12), Inches(0.8),
             "Hay dos caminos. Ambos son válidos.",
             font_size=28, color=WHITE, bold=True)

    # Two columns starting at y=3.5
    col_y = 3.6
    col_w = 6.0
    headers = ["EL FOUNDER", "EL FORWARD DEPLOYMENT ENGINEER"]
    rows = [
        ("Construye para", "El mercado", "Su organización"),
        ("Busca", "PMF + moat", "Adopción + impacto operativo"),
        ("Referente", "Perplexity, Clay, Cursor", "Palantir, OpenAI FDEs"),
        ("Su veto", "El mercado (churn)", "IT, compliance, presupuesto"),
    ]
    for i, h in enumerate(headers):
        x = 0.5 + i * (col_w + 0.4)
        add_rect(slide, Inches(x), Inches(col_y), Inches(col_w), Inches(0.55),
                 fill_color=LIME)
        add_text(slide, Inches(x + 0.2), Inches(col_y + 0.05), Inches(col_w - 0.4), Inches(0.5),
                 h, font_size=14, color=BLACK, bold=True, align=PP_ALIGN.CENTER)

    for r_i, row in enumerate(rows):
        y = col_y + 0.6 + r_i * 0.55
        # Label column hidden — we just show 2-column values
        for c_i in [1, 2]:
            x = 0.5 + (c_i - 1) * (col_w + 0.4)
            add_rect(slide, Inches(x), Inches(y), Inches(col_w), Inches(0.5),
                     fill_color=DARK_GRAY if r_i % 2 == 0 else None,
                     line_color=MID_GRAY, line_width=Pt(0.5))
            txt = row[c_i]
            add_text(slide, Inches(x + 0.2), Inches(y + 0.07), Inches(col_w - 0.4), Inches(0.5),
                     txt, font_size=13, color=WHITE, align=PP_ALIGN.CENTER)

    page_number(slide, 7)


def build_slide_08(prs):
    """FDE números"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-08-fde-numeros.png", left_pct=0.5)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(6), Inches(0.4),
             "FORWARD DEPLOYMENT ENGINEER", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(6), Inches(1.2),
             "El rol más demandado en AI",
             font_size=26, color=WHITE, bold=True)

    # Big numbers
    nums = [
        ("+800%", "postings (ene-sep 2025)"),
        ("1,000", "FDEs comprometidos por Salesforce"),
        ("$238K", "compensación promedio"),
        ("$630K+", "staff-level"),
    ]
    y = 2.7
    for big, small in nums:
        add_text(slide, Inches(0.6), Inches(y), Inches(2.4), Inches(0.7),
                 big, font_size=30, color=LIME, bold=True)
        add_text(slide, Inches(3.1), Inches(y + 0.18), Inches(3.5), Inches(0.5),
                 small, font_size=12, color=WHITE)
        y += 0.85

    # Bottom strip
    add_dark_overlay(slide, Inches(0.4), Inches(6.4), Inches(6.4), Inches(0.85), alpha=0.6)
    add_text(slide, Inches(0.6), Inches(6.5), Inches(6), Inches(0.4),
             "95% de pilotos GenAI no llegan a producción",
             font_size=12, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(6.85), Inches(6), Inches(0.4),
             "$547B desperdiciados en 2025 · 77% fallas organizacionales",
             font_size=11, color=LIGHT_GRAY)
    page_number(slide, 8)


def _section_divider(prs, num, image_name, section_num, title, subtitle):
    """Section divider slides (01, 02, 03, 04, 05)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / image_name, opacity=0.55)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.25)
    # Center title block
    add_text(slide, Inches(0.6), Inches(2.5), Inches(12), Inches(0.6),
             section_num, font_size=18, color=LIME, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(0.6), Inches(3.1), Inches(12), Inches(1.4),
             title, font_size=54, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(0.6), Inches(4.7), Inches(12), Inches(0.7),
             subtitle, font_size=18, color=LIGHT_GRAY, italic=True, align=PP_ALIGN.CENTER)
    page_number(slide, num)


def build_slide_09(prs):
    _section_divider(prs, 9, "slide-09-seccion-01.png",
                     "01 — SECCIÓN",
                     "Test de Durabilidad",
                     "¿Tu problema sobrevive a GPT-6?")


def build_slide_10(prs):
    """Test de durabilidad"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-10-test-durabilidad.png", left_pct=0.6)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(7.5), Inches(0.4),
             "TEST DE DURABILIDAD", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(7.5), Inches(0.9),
             "Output vs Workflow",
             font_size=30, color=WHITE, bold=True)

    # Two columns
    col_y = 2.6
    # Left: mueren
    add_rect(slide, Inches(0.5), Inches(col_y), Inches(3.6), Inches(3.5),
             fill_color=DARK_GRAY)
    add_text(slide, Inches(0.6), Inches(col_y + 0.15), Inches(3.4), Inches(0.4),
             "MUEREN", font_size=14, color=RGBColor(0xFF, 0x5A, 0x5A), bold=True)
    add_text(slide, Inches(0.6), Inches(col_y + 0.55), Inches(3.4), Inches(0.4),
             "(Outputs)", font_size=11, color=LIGHT_GRAY, italic=True)
    bullets = ["✗  AI text summarizer",
               "✗  AI grammar fixer",
               "✗  AI meeting transcription",
               "✗  AI image generator"]
    for i, b in enumerate(bullets):
        add_text(slide, Inches(0.6), Inches(col_y + 1.05 + i * 0.5), Inches(3.4), Inches(0.4),
                 b, font_size=12, color=WHITE)

    # Right: sobreviven
    add_rect(slide, Inches(4.3), Inches(col_y), Inches(3.6), Inches(3.5),
             fill_color=DARK_GRAY)
    add_text(slide, Inches(4.4), Inches(col_y + 0.15), Inches(3.4), Inches(0.4),
             "SOBREVIVEN", font_size=14, color=LIME, bold=True)
    add_text(slide, Inches(4.4), Inches(col_y + 0.55), Inches(3.4), Inches(0.4),
             "(Workflows)", font_size=11, color=LIGHT_GRAY, italic=True)
    bullets = ["✓  Integrar análisis de riesgo\n     en pipeline fintech",
               "✓  Reconciliar facturas con\n     políticas internas",
               "✓  Coordinar decisiones de\n     comité con aprobaciones"]
    y = col_y + 1.05
    for b in bullets:
        add_text(slide, Inches(4.4), Inches(y), Inches(3.4), Inches(0.8),
                 b, font_size=11, color=WHITE)
        y += 0.85

    # Bottom rule
    add_text(slide, Inches(0.5), Inches(6.5), Inches(8), Inches(0.6),
             "Si tu problema es \"generar X\" → se commoditiza.\nSi es \"integrar X en el workflow de Y\" → persiste.",
             font_size=12, color=LIME, italic=True, bold=True)
    page_number(slide, 10)


def build_slide_11(prs):
    _section_divider(prs, 11, "slide-11-seccion-02.png",
                     "02 — SECCIÓN",
                     "5 Preguntas con Lens AI",
                     "No todos los problemas son iguales para AI.")


def build_slide_12(prs):
    """5 preguntas con lens AI"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-12-preguntas-5.png", left_pct=0.65)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(8), Inches(0.4),
             "5 PREGUNTAS CON LENS AI", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(8), Inches(0.8),
             "5 preguntas que debes responder",
             font_size=26, color=WHITE, bold=True)

    rows = [
        ("1", "Magnitud", "¿Aplica horizontalmente a industrias?"),
        ("2", "Frecuencia", "¿Genera data recurrente para el flywheel?"),
        ("3", "Severidad", "¿Es carga cognitiva donde AI sobresale?"),
        ("4", "Competencia", "¿Limitados por restricciones humanas?"),
        ("5", "Contraste", "¿Quejas de velocidad o personalización?"),
    ]
    y = 2.4
    for num, name, desc in rows:
        add_text(slide, Inches(0.55), Inches(y), Inches(0.6), Inches(0.6),
                 num, font_size=24, color=LIME, bold=True)
        add_text(slide, Inches(1.1), Inches(y + 0.08), Inches(2), Inches(0.4),
                 name, font_size=15, color=WHITE, bold=True)
        add_text(slide, Inches(1.1), Inches(y + 0.45), Inches(7), Inches(0.4),
                 desc, font_size=11, color=LIGHT_GRAY)
        y += 0.78

    add_text(slide, Inches(0.6), Inches(6.6), Inches(8), Inches(0.5),
             "Founder: aplica al mercado.  ·  FDE: aplica a tu organización.",
             font_size=11, color=LIME, italic=True)
    page_number(slide, 12)


def build_slide_13(prs):
    _section_divider(prs, 13, "slide-13-seccion-03.png",
                     "03 — SECCIÓN",
                     "Las 3 Trampas Mortales",
                     "Trampas que matan proyectos AI.")


def build_slide_14(prs):
    """Las 3 trampas"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_top_banner(slide, IMAGES_DIR / "slide-14-trampas-3.png", height_pct=0.42)
    add_dark_overlay(slide, 0, 0, SLIDE_W, Inches(3.2), alpha=0.25)
    add_lime_bar(slide, Inches(0.6), Inches(0.5))
    add_text(slide, Inches(0.6), Inches(0.65), Inches(12), Inches(0.4),
             "TRAMPAS MORTALES", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.05), Inches(12), Inches(0.8),
             "Trampas que matan startups AI y proyectos enterprise",
             font_size=22, color=WHITE, bold=True)

    # 3 cards
    card_y = 3.4
    card_w = 4.1
    card_h = 3.2
    cards = [
        ("1", "RED OCEAN",
         "Founder: pelear vs gigante (Kite vs Copilot)\n\nFDE: competir vs equipo central de datos"),
        ("2", "COOL DEMO",
         "Founder: demo viral ≠ producto viable\n\nFDE: 95% de pilotos enterprise mueren.\n$547B desperdiciados en 2025."),
        ("3", "PLATFORM",
         "Founder: wrapper sobre API ajena =\nexperimento en tierra rentada\n\nFDE: depender de herramienta\nque IT puede bloquear"),
    ]
    for i, (num, name, desc) in enumerate(cards):
        x = 0.5 + i * (card_w + 0.25)
        add_rect(slide, Inches(x), Inches(card_y), Inches(card_w), Inches(card_h),
                 fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(1))
        add_text(slide, Inches(x + 0.2), Inches(card_y + 0.15), Inches(0.5), Inches(0.5),
                 num, font_size=28, color=LIME, bold=True)
        add_text(slide, Inches(x + 0.85), Inches(card_y + 0.22), Inches(card_w - 1), Inches(0.5),
                 name, font_size=16, color=WHITE, bold=True)
        add_text(slide, Inches(x + 0.2), Inches(card_y + 0.95), Inches(card_w - 0.4), Inches(card_h - 1),
                 desc, font_size=11, color=LIGHT_GRAY)

    add_text(slide, Inches(0.5), Inches(6.8), Inches(12), Inches(0.4),
             "¿En cuál están cayendo ahora mismo?",
             font_size=15, color=LIME, italic=True, bold=True, align=PP_ALIGN.CENTER)
    page_number(slide, 14)


def build_slide_15(prs):
    _section_divider(prs, 15, "slide-15-seccion-04.png",
                     "04 — SECCIÓN",
                     "El Moat es la Estrategia",
                     "Features son temporales. Moats son permanentes.")


def build_slide_16(prs):
    """Los 3 moats"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_left(slide, IMAGES_DIR / "slide-16-moats-3.png", right_pct=0.4)
    add_lime_bar(slide, Inches(5.5), Inches(0.6))
    add_text(slide, Inches(5.5), Inches(0.75), Inches(7.5), Inches(0.4),
             "LOS 3 MOATS QUE IMPORTAN", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(5.5), Inches(1.15), Inches(7.5), Inches(0.9),
             "Solo hay 3. Todo lo demás es ruido.",
             font_size=22, color=WHITE, bold=True)

    moats = [
        ("DATA MOAT", "Datos únicos que se componen con el uso.",
         "Ej: Spotify (TU historial, no su librería)"),
        ("DISTRIBUTION MOAT", "Ya estás donde los usuarios trabajan.",
         "Ej: Notion (10M usuarios, prendió el switch)"),
        ("TRUST MOAT", "Reliability como propuesta de valor.",
         "Ej: Anthropic (\"la empresa de AI safety\")"),
    ]
    y = 2.5
    for name, desc, ex in moats:
        add_rect(slide, Inches(5.4), Inches(y), Inches(7.5), Inches(1.25),
                 fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(0.5))
        add_text(slide, Inches(5.55), Inches(y + 0.1), Inches(7.3), Inches(0.4),
                 name, font_size=14, color=LIME, bold=True)
        add_text(slide, Inches(5.55), Inches(y + 0.5), Inches(7.3), Inches(0.4),
                 desc, font_size=12, color=WHITE)
        add_text(slide, Inches(5.55), Inches(y + 0.85), Inches(7.3), Inches(0.4),
                 ex, font_size=10, color=LIGHT_GRAY, italic=True)
        y += 1.4

    add_text(slide, Inches(5.5), Inches(6.85), Inches(7.5), Inches(0.4),
             "Solo pueden elegir UNO como primario.",
             font_size=14, color=LIME, italic=True, bold=True)
    page_number(slide, 16)


def _moat_case_slide(prs, num, image_name, eyebrow, title, insight, numbers, footer):
    """Helper for moat case slides (Perplexity, Clay)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / image_name, left_pct=0.55)
    add_lime_bar(slide, Inches(0.6), Inches(0.7))
    add_text(slide, Inches(0.6), Inches(0.85), Inches(7), Inches(0.4),
             eyebrow, font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.25), Inches(7), Inches(0.9),
             title, font_size=24, color=WHITE, bold=True)

    add_text(slide, Inches(0.6), Inches(2.4), Inches(7), Inches(2),
             insight, font_size=12, color=LIGHT_GRAY)

    # Numbers row
    y = 5.0
    add_text(slide, Inches(0.6), Inches(y), Inches(7), Inches(0.3),
             "MAYO 2026", font_size=10, color=LIME, bold=True)
    for i, (big, small) in enumerate(numbers):
        x = 0.6 + i * 2.3
        add_text(slide, Inches(x), Inches(y + 0.4), Inches(2.2), Inches(0.6),
                 big, font_size=22, color=LIME, bold=True)
        add_text(slide, Inches(x), Inches(y + 1.0), Inches(2.2), Inches(0.4),
                 small, font_size=9, color=LIGHT_GRAY)

    if footer:
        add_dark_overlay(slide, Inches(0.4), Inches(6.7), Inches(7.5), Inches(0.55), alpha=0.6)
        add_text(slide, Inches(0.6), Inches(6.75), Inches(7), Inches(0.5),
                 footer, font_size=11, color=LIME, italic=True, bold=True)
    page_number(slide, num)


def build_slide_17(prs):
    _moat_case_slide(prs, 17, "slide-17-perplexity.png",
                     "CASO — TRUST MOAT",
                     "Perplexity: trust como moat orgánico",
                     "Combinaron LLM + search. Answer engine con citas verificables.\n\nDistribución orgánica: outputs tan útiles que la gente los comparte. Cada screenshot = marketing gratuito.",
                     [("$21B", "valoración"),
                      ("$200M", "ARR"),
                      ("780M", "queries/mes")],
                     "PERO: demandados por NYT, BBC, Dow Jones — incluso los moats tienen vulnerabilidades.")


def build_slide_18(prs):
    _moat_case_slide(prs, 18, "slide-18-clay.png",
                     "CASO — CATEGORY CREATION",
                     "Clay: no compitieron por features.\nCompitieron por identidad.",
                     "INVENTARON un rol: \"GTM Engineer\".\nEscribieron el handbook. Definieron las competencias.\n\nCuando defines el rol, defines el toolset.\nClientes: OpenAI, Anthropic, Cursor.",
                     [("$3.1B", "valoración"),
                      ("$100M", "ARR en 2 años"),
                      ("10K+", "clientes")],
                     "¿Pueden ustedes definir un nuevo rol o categoría?")


def build_slide_19(prs):
    """Elegir tu moat"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-19-elegir-moat.png", opacity=0.3)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.45)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(12), Inches(0.4),
             "ELEGIR TU MOAT", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(12), Inches(0.9),
             "Elijan UNO. Ahora.",
             font_size=32, color=WHITE, bold=True)

    # Table
    col_y = 2.6
    col_widths = [2.2, 5.0, 5.0]
    headers = ["MOAT", "FOUNDER PREGUNTA", "FDE PREGUNTA"]
    # Header row
    x = 0.5
    for i, h in enumerate(headers):
        add_rect(slide, Inches(x), Inches(col_y), Inches(col_widths[i]), Inches(0.55),
                 fill_color=LIME)
        add_text(slide, Inches(x + 0.15), Inches(col_y + 0.05), Inches(col_widths[i] - 0.3), Inches(0.5),
                 h, font_size=11, color=BLACK, bold=True, align=PP_ALIGN.CENTER)
        x += col_widths[i] + 0.05

    rows = [
        ("Data", "¿Qué data única genero que\ncompetidores no pueden comprar?",
         "¿Mi solución genera datos que\nmejoran con el uso del equipo?"),
        ("Distribution", "¿Dónde estoy embebido que\nes difícil de sacar?",
         "¿Vivo dentro del workflow diario\no requiero cambiar de herramienta?"),
        ("Trust", "¿Qué reliability ofrezco\nque otros no?",
         "¿Paso el filtro del compliance\nofficer y CISO?"),
    ]
    row_y = col_y + 0.6
    for row in rows:
        x = 0.5
        for i, txt in enumerate(row):
            add_rect(slide, Inches(x), Inches(row_y), Inches(col_widths[i]), Inches(1.0),
                     fill_color=DARK_GRAY, line_color=MID_GRAY, line_width=Pt(0.5))
            color = LIME if i == 0 else WHITE
            size = 16 if i == 0 else 11
            bold = i == 0
            add_text(slide, Inches(x + 0.15), Inches(row_y + 0.15), Inches(col_widths[i] - 0.3), Inches(0.85),
                     txt, font_size=size, color=color, bold=bold,
                     align=PP_ALIGN.CENTER if i == 0 else PP_ALIGN.LEFT,
                     anchor=MSO_ANCHOR.MIDDLE)
            x += col_widths[i] + 0.05
        row_y += 1.05

    add_text(slide, Inches(0.6), Inches(6.95), Inches(12), Inches(0.4),
             "Miren su PVB. Si no tienen claro el moat, esa es la pregunta más importante de esta semana.",
             font_size=11, color=LIGHT_GRAY, italic=True, align=PP_ALIGN.CENTER)
    page_number(slide, 19)


def build_slide_20(prs):
    _section_divider(prs, 20, "slide-20-seccion-05.png",
                     "05 — SECCIÓN",
                     "5 Preguntas Incómodas",
                     "Si no pueden responderlas, tienen tarea.")


def build_slide_21(prs):
    """5 preguntas incómodas"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-21-preguntas-incomodas.png", opacity=0.25)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.55)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(12), Inches(0.4),
             "5 PREGUNTAS INCÓMODAS", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(12), Inches(0.9),
             "Honestidad brutal antes de invertir 3 semanas",
             font_size=24, color=WHITE, bold=True)

    questions = [
        ("1", "¿El problema desaparece en 12 meses?", "Output vs Workflow"),
        ("2", "¿Quién es dueño de la data?", "¿Pueden revocar acceso?"),
        ("3", "Si fallan públicamente, ¿quién se avergüenza?", "Ese es su veto holder"),
        ("4", "¿Un competidor puede replicar en 6 semanas?", "Si sí, no tienen moat"),
        ("5", "¿Cómo se rompe trust a escala?", "Si no saben, no están listos"),
    ]
    y = 2.6
    for num, q, hint in questions:
        add_text(slide, Inches(0.6), Inches(y), Inches(0.7), Inches(0.6),
                 num, font_size=28, color=LIME, bold=True)
        add_text(slide, Inches(1.3), Inches(y + 0.05), Inches(8.5), Inches(0.5),
                 q, font_size=14, color=WHITE, bold=True)
        add_text(slide, Inches(1.3), Inches(y + 0.45), Inches(11), Inches(0.4),
                 "→  " + hint, font_size=11, color=LIME, italic=True)
        y += 0.82

    add_text(slide, Inches(0.6), Inches(6.8), Inches(12), Inches(0.4),
             "Un campo en blanco honesto vale más que una respuesta inventada.",
             font_size=12, color=LIME, italic=True, bold=True, align=PP_ALIGN.CENTER)
    page_number(slide, 21)


def build_slide_22(prs):
    """Transición a hora 2"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-22-transicion-practica.png", opacity=0.4)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.35)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(12), Inches(0.4),
             "TRANSICIÓN A HORA 2", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(12), Inches(1.2),
             "A construir.",
             font_size=48, color=WHITE, bold=True)

    # Two phases
    phases = [
        ("FASE 1 · 15 min", "Refinar PVB",
         "Campo por campo con los\nframeworks de la hora 1.\nUn campo en blanco honesto\n> respuesta inventada."),
        ("FASE 2 · 35 min", "Co-crear PRD con AI",
         "Alimenten al AI con su PVB +\ndocumentación. Salgan con\nun PRD v1.\nFDE: añadan Stakeholder Map."),
    ]
    card_w = 5.5
    card_y = 3.3
    for i, (eyebrow, title, desc) in enumerate(phases):
        x = 0.7 + i * (card_w + 0.4)
        add_rect(slide, Inches(x), Inches(card_y), Inches(card_w), Inches(3.5),
                 fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(1))
        add_text(slide, Inches(x + 0.3), Inches(card_y + 0.2), Inches(card_w - 0.6), Inches(0.4),
                 eyebrow, font_size=12, color=LIME, bold=True)
        add_text(slide, Inches(x + 0.3), Inches(card_y + 0.65), Inches(card_w - 0.6), Inches(0.7),
                 title, font_size=24, color=WHITE, bold=True)
        add_text(slide, Inches(x + 0.3), Inches(card_y + 1.55), Inches(card_w - 0.6), Inches(2),
                 desc, font_size=13, color=LIGHT_GRAY)
    page_number(slide, 22)


def build_slide_23(prs):
    """Refinar PVB"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-23-refinar-pvb.png", left_pct=0.65)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(8), Inches(0.4),
             "FASE 1 · 15 MINUTOS", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(8), Inches(0.9),
             "Re-evaluar tu Product Vision Board",
             font_size=24, color=WHITE, bold=True)

    fields = [
        ("PROBLEMA", "Durability Score 1-5 → ¿sobrevive a GPT-6?"),
        ("SEGMENTO", "Específico (no \"empresas\")"),
        ("VETO HOLDER", "¿Quién puede matar la adopción?"),
        ("MOAT PRIMARIO", "UNO de los tres"),
        ("ARENA", "Pioneer / Disruptor / Enhancer"),
        ("UX PARADIGM", "Assistant / Agent / Autonomous / Embedded"),
        ("MODELO ECONÓMICO", "Founder = pricing.  FDE = ROI demostrable."),
        ("3 RIESGOS CRÍTICOS", "De las 5 preguntas incómodas"),
    ]
    y = 2.3
    for label, desc in fields:
        add_text(slide, Inches(0.6), Inches(y), Inches(0.3), Inches(0.4),
                 "□", font_size=14, color=LIME, bold=True)
        add_text(slide, Inches(0.95), Inches(y), Inches(3), Inches(0.4),
                 label, font_size=12, color=LIME, bold=True)
        add_text(slide, Inches(4.0), Inches(y), Inches(4.5), Inches(0.4),
                 desc, font_size=11, color=LIGHT_GRAY)
        y += 0.45

    page_number(slide, 23)


def build_slide_24(prs):
    """Co-crear PRD con AI"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-24-crear-prd.png", left_pct=0.55)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(7), Inches(0.4),
             "FASE 2 · 35 MINUTOS", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(7), Inches(0.9),
             "Co-crear el PRD v1 con AI",
             font_size=24, color=WHITE, bold=True)

    steps = [
        ("1", "Abran Claude / ChatGPT"),
        ("2", "Aliméntenlo: PVB + docs + contexto"),
        ("3", "Generen: features priorizadas, user stories,\nscope MVP, riesgos técnicos"),
    ]
    y = 2.5
    for num, txt in steps:
        add_text(slide, Inches(0.6), Inches(y), Inches(0.5), Inches(0.6),
                 num, font_size=22, color=LIME, bold=True)
        add_text(slide, Inches(1.1), Inches(y + 0.05), Inches(6), Inches(1.0),
                 txt, font_size=13, color=WHITE)
        y += 0.85

    # FDE callout
    add_rect(slide, Inches(0.5), Inches(5.5), Inches(7.0), Inches(1.5),
             fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(1))
    add_text(slide, Inches(0.7), Inches(5.6), Inches(6.5), Inches(0.4),
             "PARA FDE — STAKEHOLDER MAP", font_size=11, color=LIME, bold=True)
    add_text(slide, Inches(0.7), Inches(6.0), Inches(6.5), Inches(0.9),
             "Sponsor · Usuario final · Veto holder · Aliado técnico\nSi no pueden nombrar a esas 4 personas, no van a producción.",
             font_size=11, color=WHITE)
    page_number(slide, 24)


def build_slide_25(prs):
    """Landscape de frameworks — Spec-Driven · BMAD · GSD · Vibe Coding"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-25-frameworks.png", opacity=0.35)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.4)
    add_lime_bar(slide, Inches(0.6), Inches(0.5))
    add_text(slide, Inches(0.6), Inches(0.65), Inches(12), Inches(0.4),
             "ANTES DE CERRAR · 3 MIN", font_size=12, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.05), Inches(12), Inches(0.8),
             "¿Cómo llevan su PRD a código?",
             font_size=26, color=WHITE, bold=True)
    add_text(slide, Inches(0.6), Inches(1.85), Inches(12), Inches(0.4),
             "Existe un ecosistema de frameworks. Lo verán en detalle en E6.",
             font_size=12, color=LIGHT_GRAY, italic=True)

    # 4 cards in 2x2 grid
    cards = [
        ("SPEC-DRIVEN", "PRD → spec detallado → código",
         "Para producción crítica\ny regulaciones",
         "Predictability alta"),
        ("BMAD", "Múltiples agentes con roles\n(PM, architect, dev, QA)",
         "Para proyectos complejos\ncon stakeholders",
         "PM-flavored · más rico"),
        ("GSD — GET SHIT DONE", "6 slash commands +\nsub-agentes frescos",
         "Para shipping con Claude Code,\nCodex o Gemini CLI",
         "Dev-flavored · lean · ~60K stars"),
        ("VIBE CODING", "Prompt directo · sin spec\niteración rápida",
         "Para prototyping y\nspike de ideas",
         "Rápido · sin trazabilidad"),
    ]
    card_w = 6.0
    card_h = 2.3
    for i, (name, approach, when, tradeoff) in enumerate(cards):
        col = i % 2
        row = i // 2
        x = 0.5 + col * (card_w + 0.3)
        y = 2.5 + row * (card_h + 0.2)
        add_rect(slide, Inches(x), Inches(y), Inches(card_w), Inches(card_h),
                 fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(0.5))
        add_text(slide, Inches(x + 0.2), Inches(y + 0.15), Inches(card_w - 0.4), Inches(0.4),
                 name, font_size=13, color=LIME, bold=True)
        add_text(slide, Inches(x + 0.2), Inches(y + 0.55), Inches(card_w - 0.4), Inches(0.6),
                 approach, font_size=11, color=WHITE)
        add_text(slide, Inches(x + 0.2), Inches(y + 1.2), Inches(card_w - 0.4), Inches(0.6),
                 when, font_size=10, color=LIGHT_GRAY)
        add_text(slide, Inches(x + 0.2), Inches(y + 1.85), Inches(card_w - 0.4), Inches(0.35),
                 "▸ " + tradeoff, font_size=10, color=LIME, italic=True)

    add_text(slide, Inches(0.5), Inches(7.05), Inches(12.3), Inches(0.35),
             "Hoy no eligen. Hoy saben que existe el mapa. En E6 con Leonardo González entran en detalle.",
             font_size=11, color=LIME, italic=True, bold=True, align=PP_ALIGN.CENTER)
    page_number(slide, 25)


def build_slide_26(prs):
    """AI-DLC — la metodología de Hardcore AI (basada en AWS)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)

    # Header
    add_lime_bar(slide, Inches(0.6), Inches(0.5))
    add_text(slide, Inches(0.6), Inches(0.65), Inches(12), Inches(0.4),
             "LA METODOLOGÍA DEL PROGRAMA · AWS · JUL 2025",
             font_size=12, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.05), Inches(12), Inches(0.8),
             "AI-DLC: del SDLC al AI-Driven Development Lifecycle",
             font_size=24, color=WHITE, bold=True)
    add_text(slide, Inches(0.6), Inches(1.85), Inches(12), Inches(0.4),
             "Los humanos deciden y validan. La IA planifica y ejecuta.",
             font_size=12, color=LIGHT_GRAY, italic=True)

    # 3 phases in flow with arrows
    phases = [
        ("INCEPTION", "Concepción", "Mob Elaboration\nQué construir y por qué"),
        ("CONSTRUCTION", "Construcción", "Mob Construction\nHumanos+IA en sesión"),
        ("OPERATIONS", "Operaciones", "Mob Operations\nMonitoreo + iteración"),
    ]
    phase_w = 3.6
    phase_h = 2.0
    phase_y = 2.7
    gap = 0.55
    start_x = 0.6
    for i, (name, label, desc) in enumerate(phases):
        x = start_x + i * (phase_w + gap)
        # Phase block
        add_rect(slide, Inches(x), Inches(phase_y), Inches(phase_w), Inches(phase_h),
                 fill_color=DARK_GRAY, line_color=LIME, line_width=Pt(2))
        add_text(slide, Inches(x + 0.2), Inches(phase_y + 0.2), Inches(phase_w - 0.4), Inches(0.5),
                 name, font_size=18, color=LIME, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, Inches(x + 0.2), Inches(phase_y + 0.75), Inches(phase_w - 0.4), Inches(0.4),
                 label, font_size=13, color=WHITE, italic=True, align=PP_ALIGN.CENTER)
        add_text(slide, Inches(x + 0.2), Inches(phase_y + 1.2), Inches(phase_w - 0.4), Inches(0.7),
                 desc, font_size=10, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

        # Arrow between phases
        if i < len(phases) - 1:
            arrow_x = x + phase_w + 0.05
            arrow_y = phase_y + phase_h / 2 - 0.15
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                            Inches(arrow_x), Inches(arrow_y),
                                            Inches(gap - 0.1), Inches(0.3))
            arrow.shadow.inherit = False
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = LIME
            arrow.line.fill.background()

    # Micro-loop description below the 3 phases
    loop_y = 5.0
    add_rect(slide, Inches(0.6), Inches(loop_y), Inches(12.1), Inches(0.9),
             fill_color=DARK_GRAY, line_color=MID_GRAY, line_width=Pt(0.5))
    add_text(slide, Inches(0.8), Inches(loop_y + 0.1), Inches(11.7), Inches(0.35),
             "EN CADA FASE: EL MICRO-LOOP HUMANO ↔ IA",
             font_size=10, color=LIME, bold=True)
    add_text(slide, Inches(0.8), Inches(loop_y + 0.45), Inches(11.7), Inches(0.4),
             "Human Task  →  AI Plan  →  Human Approves  →  AI Executes  →  Human Verifies  →  ↻",
             font_size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    # Bottom: 4 key differences from SDLC
    diff_y = 6.2
    add_text(slide, Inches(0.6), Inches(diff_y), Inches(12), Inches(0.35),
             "DIFERENCIAS CLAVE VS SDLC",
             font_size=11, color=LIME, bold=True)
    diffs = [
        ("Sprints (semanas)", "→  Bolts (horas/días)"),
        ("Epics", "→  Units of Work"),
        ("IA como herramienta", "→  IA como teammate"),
        ("Trabajo aislado", "→  Mob sessions"),
    ]
    diff_col_w = 3.0
    for i, (old, new) in enumerate(diffs):
        x = 0.6 + i * diff_col_w
        add_text(slide, Inches(x), Inches(diff_y + 0.4), Inches(diff_col_w - 0.2), Inches(0.3),
                 old, font_size=10, color=LIGHT_GRAY)
        add_text(slide, Inches(x), Inches(diff_y + 0.7), Inches(diff_col_w - 0.2), Inches(0.3),
                 new, font_size=11, color=LIME, bold=True)

    page_number(slide, 26)


def build_slide_27(prs):
    """Tarea para E3"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_right(slide, IMAGES_DIR / "slide-25-tarea.png", left_pct=0.6)
    add_lime_bar(slide, Inches(0.6), Inches(0.6))
    add_text(slide, Inches(0.6), Inches(0.75), Inches(7.5), Inches(0.4),
             "TAREA PARA ESTACIÓN 3", font_size=13, color=LIME, bold=True)
    add_text(slide, Inches(0.6), Inches(1.15), Inches(7.5), Inches(0.9),
             "Para el viernes 15",
             font_size=28, color=WHITE, bold=True)

    add_text(slide, Inches(0.6), Inches(2.3), Inches(7.5), Inches(0.4),
             "PARA TODOS", font_size=12, color=LIME, bold=True)
    todos = [
        "PRD v1 refinado",
        "Investigar 2-3 herramientas agénticas relevantes",
    ]
    y = 2.75
    for t in todos:
        add_text(slide, Inches(0.7), Inches(y), Inches(7), Inches(0.4),
                 "□  " + t, font_size=13, color=WHITE)
        y += 0.5

    add_text(slide, Inches(0.6), Inches(3.9), Inches(7.5), Inches(0.4),
             "ADICIONAL PARA FDE", font_size=12, color=LIME, bold=True)
    add_text(slide, Inches(0.7), Inches(4.35), Inches(7), Inches(0.5),
             "□  Stakeholder Map (sponsor / usuario / veto / aliado)",
             font_size=13, color=WHITE)

    # Recursos
    add_rect(slide, Inches(0.5), Inches(5.2), Inches(7.5), Inches(1.8),
             fill_color=DARK_GRAY)
    add_text(slide, Inches(0.7), Inches(5.3), Inches(7), Inches(0.4),
             "RECURSOS ESTA SEMANA", font_size=11, color=LIME, bold=True)
    add_text(slide, Inches(0.7), Inches(5.7), Inches(7), Inches(0.4),
             "Jue 14 · Bonus con Jefferson Arcos — Vibe Engineering",
             font_size=12, color=WHITE)
    add_text(slide, Inches(0.7), Inches(6.15), Inches(7), Inches(0.4),
             "Sáb 16 · Tutoría con Cristian Córdoba",
             font_size=12, color=WHITE)
    add_text(slide, Inches(0.7), Inches(6.6), Inches(7), Inches(0.4),
             "Vie 15 · E3 con Carlos Alarcón — Herramientas Agénticas",
             font_size=12, color=LIME)
    page_number(slide, 27)


def build_slide_28(prs):
    """Mensaje final"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-26-mensaje-final.png", opacity=0.55)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.4)

    add_text(slide, Inches(0.6), Inches(1.0), Inches(12), Inches(0.5),
             "LA VENTANA ES AHORA", font_size=14, color=LIME, bold=True, align=PP_ALIGN.CENTER)

    add_text(slide, Inches(0.6), Inches(2.4), Inches(12), Inches(2.0),
             "\"Los próximos 12 meses\ndefinen los próximos 12 años.\"",
             font_size=40, color=WHITE, bold=True, align=PP_ALIGN.CENTER, italic=True)

    add_text(slide, Inches(1.5), Inches(5.0), Inches(10.5), Inches(1.5),
             "Cada día, los competidores componen data, trust, distribución.\nCada día que esperan, el gap crece.\n\nLa diferencia no será quién tiene el mejor modelo.\nSerá quién construyó una estrategia que escala, defiende y compone.",
             font_size=14, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

    add_dark_overlay(slide, Inches(2), Inches(6.7), Inches(9.3), Inches(0.55), alpha=0.5)
    add_text(slide, Inches(2), Inches(6.78), Inches(9.3), Inches(0.5),
             "Y para los FDE: dentro de su organización, ustedes son esa diferencia.",
             font_size=13, color=LIME, italic=True, bold=True, align=PP_ALIGN.CENTER)
    page_number(slide, 28)


def build_slide_29(prs):
    """Cierre"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(slide, BLACK)
    add_image_full(slide, IMAGES_DIR / "slide-27-cierre.png", opacity=0.7)
    add_dark_overlay(slide, 0, 0, SLIDE_W, SLIDE_H, alpha=0.25)

    add_text(slide, Inches(0.6), Inches(2.5), Inches(12), Inches(1),
             "Gracias.", font_size=72, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(0.6), Inches(4.0), Inches(12), Inches(0.5),
             "Descubrimiento y Definición del Problema",
             font_size=20, color=LIGHT_GRAY, align=PP_ALIGN.CENTER, italic=True)

    add_dark_overlay(slide, Inches(2), Inches(5.5), Inches(9.3), Inches(1.4), alpha=0.5)
    add_text(slide, Inches(2), Inches(5.65), Inches(9.3), Inches(0.4),
             "PRÓXIMA ESTACIÓN", font_size=11, color=LIME, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(2), Inches(6.05), Inches(9.3), Inches(0.5),
             "Viernes 15 · Carlos Alarcón",
             font_size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(2), Inches(6.5), Inches(9.3), Inches(0.4),
             "Panorama de Herramientas Agénticas",
             font_size=13, color=LIGHT_GRAY, align=PP_ALIGN.CENTER, italic=True)
    page_number(slide, 29)


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    builders = [
        build_slide_01, build_slide_02, build_slide_03, build_slide_04,
        build_slide_05, build_slide_06, build_slide_07, build_slide_08,
        build_slide_09, build_slide_10, build_slide_11, build_slide_12,
        build_slide_13, build_slide_14, build_slide_15, build_slide_16,
        build_slide_17, build_slide_18, build_slide_19, build_slide_20,
        build_slide_21, build_slide_22, build_slide_23, build_slide_24,
        build_slide_25, build_slide_26, build_slide_27, build_slide_28,
        build_slide_29,
    ]
    for i, builder in enumerate(builders, 1):
        builder(prs)
        print(f"  ✓ Slide {i:02d}")

    prs.save(str(OUTPUT_PATH))
    print(f"\nDeck saved: {OUTPUT_PATH}")
    print(f"Total slides: {len(prs.slides)}")
    print(f"File size: {OUTPUT_PATH.stat().st_size / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main()
