#!/usr/bin/env python3
"""Genera examples/lamina_ejemplo.pptx: una ficha ejecutiva con indicadores, gráfico y cuadro.

Requiere python-pptx (pip install python-pptx). Los datos son ilustrativos.
Uso: python examples/crear_lamina_ejemplo.py
"""
import os
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROJO, ROJO_OSCURO, TINTA = "C8102E", "A50B26", "2B2C2F"
GRIS, LINEA, SUPERFICIE = "5F6268", "D9DCE1", "F4F5F7"
MARINO, VERDE, ALERTA = "0D3550", "2E7D32", "C62828"


def rgb(h):
    return RGBColor.from_string(h)


def rect(slide, x, y, w, h, fill, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(0.75)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    estilo = s._element.find(qn("p:style"))  # sin estilo de tema: evita sombras y colores heredados
    if estilo is not None:
        s._element.remove(estilo)
    return s


def texto(slide, x, y, w, h, t, size=12, bold=False, color=TINTA, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = t
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = rgb(color)
    return tb


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    s = prs.slides.add_slide(prs.slide_layouts[6])

    # Franja lateral y barra corta sobre el título
    rect(s, 0, 0, 0.19, 7.08, ROJO)
    rect(s, 0, 7.08, 0.19, 0.42, "E58A98")
    rect(s, 0.58, 0.28, 0.69, 0.05, ROJO)
    texto(s, 0.58, 0.40, 12.67, 0.39, "Sector de ejemplo: 62 % seguiría exportando en 2026 y 12 % está en riesgo",
          size=22, bold=True, color=ROJO)
    texto(s, 0.58, 0.82, 12.67, 0.24, "Sector de ejemplo · Continuidad exportadora 2026 · Datos ilustrativos", size=13, color=GRIS)

    # Franja de indicadores
    kpis = [("EMPRESAS", "1,000", "cohorte 2021–2025", MARINO, TINTA, MARINO),
            ("SEGUIRÍAN", "620", "62.0 % del sector", MARINO, VERDE, MARINO),
            ("EN RIESGO", "120", "12.0 % del sector", MARINO, ALERTA, MARINO),
            ("NUEVAS 2026", "80", "sin historial previo", ROJO, MARINO, MARINO),
            ("CARTERA PROPUESTA", "200", "para contacto prioritario", ROJO, ROJO, MARINO)]
    for i, (et, cifra, desc, borde, ccol, _) in enumerate(kpis):
        x = 0.58 + i * 2.5
        rect(s, x, 1.19, 2.37, 0.96, "FFFFFF", LINEA)
        rect(s, x, 1.19, 2.37, 0.05, borde)
        texto(s, x + 0.13, 1.31, 2.1, 0.26, et, size=12, bold=True, color=GRIS)
        texto(s, x + 0.13, 1.55, 2.1, 0.35, cifra, size=23, bold=True, color=ccol)
        texto(s, x + 0.13, 1.89, 2.1, 0.23, desc, size=12, color=GRIS)

    # Tres columnas con cabecera azul marino
    cols = [(0.59, "1 · ¿QUIÉNES SON?"), (4.74, "2 · ¿CÓMO ESTÁN?"), (8.88, "3 · ¿QUÉ HACEMOS?")]
    for x, t in cols:
        h = rect(s, x, 2.27, 4.0, 0.37, MARINO)
        texto(s, x + 0.12, 2.27, 3.8, 0.37, t, size=12, bold=True, color="FFFFFF", anchor=MSO_ANCHOR.MIDDLE)

    # Columna 1: gráfico de barras nativo
    texto(s, 0.71, 2.78, 3.75, 0.3, "Empresas por región (n.º)", size=11, bold=True, color=MARINO)
    cd = CategoryChartData()
    cd.categories = ["Lima", "Piura", "Arequipa", "La Libertad", "Otras"]
    cd.add_series("Empresas", (520, 150, 110, 90, 130))
    gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.65), Inches(3.05), Inches(3.9), Inches(3.75), cd)
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    pl = ch.plots[0]
    pl.gap_width = 60
    pl.has_data_labels = True
    pl.data_labels.font.size = Pt(10)
    pl.data_labels.font.name = "Arial"
    pl.data_labels.font.bold = True
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    ser = pl.series[0]
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = rgb(MARINO)
    pt0 = ser.points[0]
    pt0.format.fill.solid()
    pt0.format.fill.fore_color.rgb = rgb(ROJO)
    ch.category_axis.reverse_order = True
    ch.category_axis.tick_labels.font.size = Pt(10.5)
    ch.category_axis.tick_labels.font.name = "Arial"
    ch.category_axis.format.line.color.rgb = rgb(LINEA)
    ch.value_axis.visible = False
    ch.value_axis.has_major_gridlines = False

    # Columna 2: cuadro con estados
    texto(s, 4.86, 2.78, 3.75, 0.3, "Situación por perfil exportador", size=11, bold=True, color=MARINO)
    filas = [("Perfil", "Empresas", "Siguen", "En riesgo"), ("Regular", "410", "300", "40"), ("En consolidación", "190", "130", "25"),
             ("Itinerante", "260", "150", "40"), ("Debilitada", "140", "40", "15")]
    ty = 3.1
    for i, fila in enumerate(filas):
        y = ty + i * 0.46
        if i == 0:
            rect(s, 4.74, y, 4.0, 0.44, SUPERFICIE)
        else:
            rect(s, 4.74, y + 0.44, 4.0, 0.01, LINEA)
        for j, v in enumerate(fila):
            xs = [4.86, 6.3, 7.2, 8.0][j]
            ws = [1.5, 0.8, 0.7, 0.7][j]
            col = TINTA if i else GRIS
            if i and j == 2:
                col = VERDE
            if i and j == 3:
                col = ALERTA
            texto(s, xs, y, ws, 0.44, v, size=11, bold=(i == 0 or j > 0), color=col,
                  align=PP_ALIGN.LEFT if j == 0 else PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    # Barra de distribución de una fila
    texto(s, 4.86, 5.65, 3.75, 0.3, "Distribución de probabilidad en 2026", size=11, bold=True, color=MARINO)
    x0, tot = 4.86, 3.75
    for frac, col in ((0.62, VERDE), (0.26, "C98F00"), (0.12, ALERTA)):
        rect(s, x0, 5.97, tot * frac, 0.26, col)
        x0 += tot * frac
    texto(s, 4.86, 6.32, 3.8, 0.3, "Alta 62 % · Media 26 % · Baja 12 %", size=10.5, color=GRIS)

    # Columna 3: cifra protagonista y siguientes pasos
    texto(s, 9.0, 2.75, 1.4, 0.5, "200", size=30, bold=True, color=ROJO)
    texto(s, 10.35, 2.8, 2.4, 0.5, "empresas en la cartera propuesta (valor FOB mínimo ilustrativo)", size=11, color=TINTA)
    texto(s, 9.0, 3.5, 3.75, 0.25, "Nivel de contacto", size=11, bold=True, color=MARINO)
    niveles = [("Nivel 1", 90, ROJO), ("Nivel 2", 70, MARINO), ("Nivel 3", 40, "A3A6AB")]
    for i, (n, v, col) in enumerate(niveles):
        y = 3.85 + i * 0.42
        texto(s, 9.0, y, 0.9, 0.28, n, size=11, color=TINTA, anchor=MSO_ANCHOR.MIDDLE)
        rect(s, 9.95, y + 0.04, 2.2 * v / 90, 0.2, col)
        texto(s, 12.25, y, 0.5, 0.28, str(v), size=11, bold=True, color=TINTA, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    texto(s, 9.0, 5.25, 3.75, 0.25, "Siguiente paso", size=11, bold=True, color=MARINO)
    rect(s, 9.0, 5.58, 0.05, 1.1, ROJO)
    texto(s, 9.15, 5.58, 3.6, 1.1, "Retener primero a las 90 empresas del nivel 1 con una llamada de la Ruta Exportadora y captar a las nuevas de mayor valor.",
          size=11, color=TINTA)

    # Fuente al pie
    texto(s, 0.58, 6.98, 12.67, 0.42,
          "Fuente: datos ilustrativos para la lámina de ejemplo; no corresponden a una fuente oficial. En material real: fuente, corte, universo y criterio de cada nivel.",
          size=9, color=GRIS)

    salida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lamina_ejemplo.pptx")
    prs.save(salida)
    print("Creado:", salida)


if __name__ == "__main__":
    main()
