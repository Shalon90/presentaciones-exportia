#!/usr/bin/env python3
"""Validador simple de identidad visual PROMPERÚ · ExportIA.

Uso:
    python scripts/validar_identidad.py archivo.pptx
    python scripts/validar_identidad.py tablero.html [--strict]

Revisa, sin dependencias externas (solo biblioteca estándar de Python 3.8+):
  .pptx  colores RGB explícitos, tipografías, tamaños menores de 9 pt y restos de texto de plantilla.
  .html  colores hexadecimales, familias tipográficas, solicitudes externas, idioma y foco visible.

Un color "cercano" está a menos de 18 unidades (distancia euclídea RGB) de la paleta; se acepta con aviso.
Salida: resumen en español. Código de salida 0 siempre, salvo --strict (1 si hay hallazgos).
"""
import collections
import json
import math
import os
import re
import sys
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
TOKENS = os.path.join(AQUI, "..", "assets", "tokens.json")

# Colores aceptados además de los tokens: legado observado en materiales existentes.
EXTRA = {
    "A50B26", "7F0A18", "DA291C", "C4122F", "C9102E", "2B2C2F", "6B6B6B", "3A4252",
    "E3E3E7", "D6D7DB", "F4F4F6", "F3F6F7", "EAF0F2", "17384B", "113650", "376781",
    "E58A98", "FBF0F1", "F7E8EB", "000000", "FFFFFF",
    "24485C", "3C5B6C", "FFF0D0", "8E2236", "126447", "E1F1E8", "E7EEF2", "234A62", "EDF5F8", "285168",
    "EDF4F6", "8298A4", "E2E9EC", "526774", "FADDE3",
    "2F8267", "DBA936", "715F91", "F4F1ED", "17623F", "805500", "AA1826", "84111D",
}
FUENTES_OK = {"arial", "montserrat", "arial bold", "montserrat bold", "helvetica", "inter",
              "segoe ui", "roboto", "sans-serif", "system-ui", "monospace", "ui-monospace",
              "consolas", "helvetica neue", "+mn-lt", "+mj-lt", "+mn-ea", "+mn-cs", "+mj-ea", "+mj-cs"}
TEXTOS_RESIDUO = re.compile(r"(?i:lorem ipsum|click to add|haga clic para agregar|haz clic para agregar)|\bTODO\b|\bundefined\b|\bNaN\b|\bnull\b|\{\{|\}\}")


def paleta():
    with open(TOKENS, encoding="utf-8") as f:
        datos = json.load(f)
    colores = set(EXTRA)
    def recorrer(x):
        if isinstance(x, dict):
            for v in x.values():
                recorrer(v)
        elif isinstance(x, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", x):
            colores.add(x[1:].upper())
    recorrer(datos)
    return colores


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def cercano(h, colores, umbral=18):
    r = rgb(h)
    return min(math.dist(r, rgb(c)) for c in colores) <= umbral


def es_gris_neutro(h):
    """Grises y grises azulados de baja saturación (fondos, líneas, textos de apoyo)."""
    r, g, b = rgb(h)
    return max(r, g, b) - min(r, g, b) <= 36 and max(r, g, b) < 250


def revisar_pptx(ruta, colores):
    z = zipfile.ZipFile(ruta)
    cols, fuentes, tam_chico, residuos = collections.Counter(), collections.Counter(), collections.Counter(), []
    ancho = alto = None
    pres = z.read("ppt/presentation.xml").decode("utf8", "ignore")
    m = re.search(r'<p:sldSz cx="(\d+)" cy="(\d+)"', pres)
    if m:
        ancho, alto = int(m.group(1)) / 914400, int(m.group(2)) / 914400
    n = 0
    for nombre in sorted(z.namelist()):
        if not re.fullmatch(r"ppt/slides/slide\d+\.xml", nombre):
            continue
        n += 1
        x = z.read(nombre).decode("utf8", "ignore")
        num = re.search(r"slide(\d+)", nombre).group(1)
        cols.update(c.upper() for c in re.findall(r'<a:srgbClr val="([0-9A-Fa-f]{6})"', x))
        fuentes.update(f.strip() for f in re.findall(r'<a:latin typeface="([^"]+)"', x))
        for sz in re.findall(r'\bsz="(\d+)"', x):
            if int(sz) < 900:
                tam_chico[(num, int(sz) / 100)] += 1
        textos = " ".join(re.findall(r"<a:t>([^<]*)</a:t>", x))
        if TEXTOS_RESIDUO.search(textos):
            residuos.append(num)
    hallazgos = []
    print(f"Archivo: {os.path.basename(ruta)} · {n} láminas" + (f" · {ancho:.3f} × {alto:.3f} pulgadas" if ancho else ""))
    if ancho and abs(ancho / alto - 16 / 9) > 0.02:
        hallazgos.append(f"Formato {ancho:.2f} × {alto:.2f} no es 16:9")
    fuera = [(c, k) for c, k in cols.most_common() if c not in colores and not cercano(c, colores) and not es_gris_neutro(c)]
    cerca = [(c, k) for c, k in cols.most_common() if c not in colores and cercano(c, colores)]
    print("Colores más usados:", ", ".join(f"#{c} ({k})" for c, k in cols.most_common(8)) or "ninguno explícito (hereda del tema)")
    if cerca:
        print("Colores cercanos a la paleta (aceptados con aviso):", ", ".join(f"#{c}" for c, _ in cerca[:10]))
    if fuera:
        hallazgos.append("Colores fuera de la paleta: " + ", ".join(f"#{c} ({k} usos)" for c, k in fuera[:10]))
    print("Tipografías:", ", ".join(f"{f} ({k})" for f, k in fuentes.most_common()) or "ninguna explícita")
    malas = [f for f in fuentes if f.lower() not in FUENTES_OK]
    if malas:
        hallazgos.append("Tipografías no previstas: " + ", ".join(malas))
    if tam_chico:
        lam = sorted({n for n, _ in tam_chico}, key=int)
        minimo = min(t for _, t in tam_chico)
        hallazgos.append(f"Texto menor de 9 pt (mínimo {minimo:g} pt) en láminas: {', '.join(lam[:15])}")
    if residuos:
        hallazgos.append("Posibles restos de plantilla o de código en láminas: " + ", ".join(residuos[:15]))
    return hallazgos


def revisar_html(ruta, colores):
    x = open(ruta, encoding="utf-8", errors="ignore").read()
    x_sin_datos = re.sub(r"data:[a-z/+\-]+;base64,[A-Za-z0-9+/=]+", "DATA", x)
    cols = collections.Counter(c.upper() for c in re.findall(r"#([0-9a-fA-F]{6})\b", x_sin_datos))
    hallazgos = []
    print(f"Archivo: {os.path.basename(ruta)} · {len(x_sin_datos) / 1024:.0f} KB (sin imágenes incrustadas)")
    fuera = [(c, k) for c, k in cols.most_common() if c not in colores and not cercano(c, colores) and not es_gris_neutro(c)]
    print("Colores más usados:", ", ".join(f"#{c} ({k})" for c, k in cols.most_common(8)))
    if fuera:
        hallazgos.append("Colores fuera de la paleta: " + ", ".join(f"#{c} ({k})" for c, k in fuera[:12]))
    fams = collections.Counter()
    declaraciones = re.findall(r"font-family:\s*([^;}]+)", x_sin_datos)
    declaraciones += re.findall(r"font:\s*(?:[a-z0-9.%/ ]*?\d(?:px|pt|rem|em|%)(?:/[\d.]+)?)\s+([^;}]+)", x_sin_datos)
    for fam in declaraciones:
        for nombre in fam.split(","):
            nombre = nombre.strip().strip("'\"").lower()
            if nombre and not nombre.startswith("var("):
                fams[nombre] += 1
    print("Familias tipográficas:", ", ".join(f"{f} ({k})" for f, k in fams.most_common()) or "ninguna explícita")
    malas = [f for f in fams if f not in FUENTES_OK and f != "inherit"]
    if malas:
        hallazgos.append("Tipografías no previstas: " + ", ".join(malas))
    externos = sorted(set(re.findall(r'(?:src|href)=["\'](https?://[^"\']+)', x_sin_datos)))
    externos = [u for u in externos if not re.search(r"\.(?:html?|pdf)$", u)]
    if externos:
        hallazgos.append("Solicitudes externas (el tablero debería abrir sin conexión): " + "; ".join(externos[:5]))
    if not re.search(r"<html[^>]+lang=[\"']es", x_sin_datos, re.I):
        hallazgos.append('Falta lang="es" en <html>')
    if ":focus-visible" not in x_sin_datos:
        hallazgos.append("No se define :focus-visible (foco visible por teclado)")
    if "prefers-reduced-motion" not in x_sin_datos and re.search(r"transition|animation", x_sin_datos):
        hallazgos.append("Hay animaciones sin @media (prefers-reduced-motion)")
    if "viewport" not in x_sin_datos:
        hallazgos.append("Falta <meta name=\"viewport\"> (versión móvil)")
    visible = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", x_sin_datos, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", visible)
    if TEXTOS_RESIDUO.search(visible):
        hallazgos.append("Posibles restos de plantilla o de código en el texto visible")
    return hallazgos


def main(argv):
    estricto = "--strict" in argv
    archivos = [a for a in argv[1:] if not a.startswith("--")]
    if not archivos:
        print(__doc__)
        return 2
    colores = paleta()
    total = 0
    for ruta in archivos:
        ext = os.path.splitext(ruta)[1].lower()
        if ext == ".pptx":
            h = revisar_pptx(ruta, colores)
        elif ext in (".html", ".htm"):
            h = revisar_html(ruta, colores)
        else:
            print(f"Formato no compatible: {ruta}")
            continue
        total += len(h)
        if h:
            print("HALLAZGOS:")
            for item in h:
                print("  -", item)
        else:
            print("Sin hallazgos.")
        print()
    return 1 if (estricto and total) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
