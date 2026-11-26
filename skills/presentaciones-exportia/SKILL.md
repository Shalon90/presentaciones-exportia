---
name: presentaciones-exportia
description: Identidad visual, redacción y reglas de datos de PROMPERÚ, la Ruta Exportadora y el proyecto ExportIA (Exporberto, Ruth, Centro de Datos). Úsalo para crear, mejorar o revisar presentaciones (PowerPoint, Google Slides), láminas ejecutivas con indicadores, tableros web en HTML y CSS, informes o textos sobre exportaciones, pymes, continuidad exportadora, mercados y programas empresariales de PROMPERÚ, siempre en español, con tono ejecutivo, paleta roja institucional, logotipos oficiales y cifras con fuente.
---

# Identidad visual PROMPERÚ · Ruta Exportadora · ExportIA

Produce material sobrio, denso y verificable: conclusión primero, rojo institucional como acento, gráficos y cuadros que prueben cada afirmación, y toda cifra con unidad, periodo, corte y fuente. Las instrucciones son independientes de la herramienta: aplícalas con python-pptx, pptxgenjs, PowerPoint, Google Slides, HTML/CSS o cualquier editor.

## Cómo empezar

1. Identifica el entregable y lee solo la referencia que corresponde:
   - Lámina o presentación → [references/presentaciones.md](references/presentaciones.md)
   - Tablero o página web → [references/dashboards.md](references/dashboards.md)
   - Contenido sobre ExportIA, Exporberto, Ruth o el Centro de Datos → [references/exportia.md](references/exportia.md)
   - Redacción, cifras, fuentes y reglas de César → [references/redaccion-y-datos.md](references/redaccion-y-datos.md)
   - Paleta, tipografía, logotipos y diferencias entre materiales → [references/sistema-visual.md](references/sistema-visual.md)
2. Define audiencia, decisión que debe tomar, idea central y fuentes antes de diseñar.
3. Usa los tokens de `assets/tokens.css` (web) o `assets/tokens.json` (cualquier herramienta). No inventes colores.
4. Usa los logotipos de `assets/` sin redibujarlos, deformarlos ni recolorearlos.
5. Antes de entregar, aplica el control de calidad de abajo. Si generas un `.pptx` o `.html`, ejecuta `python scripts/validar_identidad.py <archivo>`.

## Reglas esenciales

### Idioma, tono y contenido
- Escribe en español, con tono ejecutivo y la conclusión primero. El título de cada lámina o sección enuncia el hallazgo («Agronegocios: 2,021 empresas exportarían en 2026 y 495 están en riesgo»), no el tema («Resultados»).
- Números: coma para miles y punto para decimales (19,461; 17.9 %), en todo el material.
- Escribe nombres completos. Desarrolla toda sigla la primera vez que aparezca (por ejemplo, «Comisión de Promoción del Perú para la Exportación y el Turismo»). Los nombres propios de productos (ExportIA, Exporberto, Ruth, RUTEX) se mantienen.
- Prefiere gráficos y cuadros siempre que ayuden a probar el punto; reserva el texto corrido para la conclusión y el contexto.
- Aprovecha el espacio: sin bloques vacíos ni láminas con un solo párrafo. Cada zona lleva contenido útil.
- No dejes restos de código, marcadores, nombres de variables ni textos de plantilla en el material final.

### Datos
- Muestra primero el mensaje y después la evidencia. Cada cifra lleva unidad, periodo, fecha de corte y fuente.
- La fuente oficial de exportaciones es la base reducida HS6 del Centro de Datos de PROMPERÚ. Nunca uses la API basada en la declaración única de aduanas (DUA). Cita el corte y la versión que devuelve la herramienta.
- Si una cifra difiere entre dos fuentes, muestra ambas y la razón; no elijas en silencio. Si falta un dato, escribe «pendiente»; nunca lo inventes.
- Cuenta estados por su valor completo (por ejemplo, «ACEPTADO»), nunca por coincidencias parciales de texto.

### Color (resumen; detalle en `references/sistema-visual.md`)
- Rojo de trabajo `#C8102E` para títulos, cifras clave, series destacadas y llamadas a la acción; normalmente menos del 15 % de una lámina blanca.
- Tinta `#222831` para texto y bandas oscuras; grises `#5F6268`, `#D9DCE1`, `#F4F5F7` para soporte; azul marino `#0D3550` para cabeceras de bloque y segunda serie.
- Estados: verde (cumple o exportó), ámbar (media), rojo de alerta (en riesgo). Un color significa una sola cosa en todo el documento.
- No uses la paleta genérica del programa, arcoíris, degradados decorativos ni sombras pesadas.

### Tipografía
- Arial como familia base en láminas y tableros. Los títulos de portada y láminas del Roadmap ExportIA usan Montserrat en negrita; si no está disponible, usa Arial en negrita.
- Láminas 16:9 (13,333 × 7,5 pulgadas): título 22–28 pt, portada 40 pt, subtítulo 14 pt, cuerpo 11–14 pt, tablas densas 9–12 pt, fuente al pie 8,5–10 pt.
- Web: base 13–14 px, cifras con `font-feature-settings:"tnum"` para alinear columnas.

### Logotipos
- `assets/promperu-color.png`: logotipo PROMPERÚ para fondos blancos o muy claros.
- `assets/promperu-ruta-exportadora-reverse.png`: lockup blanco «PROMPERÚ | Ruta Exportadora» con fondo transparente; solo para fondos rojos, azul marino, tinta o fotografía oscura.
- `assets/patron-barras-gris.png`: patrón decorativo de barras verticales grises. No aparece en las presentaciones ni tableros revisados; úsalo solo si el usuario lo pide.
- Un lockup por pantalla o lámina, en la esquina superior derecha de tableros y portadas, con área libre alrededor.

## Composiciones permitidas en láminas
- **Ficha ejecutiva con indicadores** (estilo Cartera SDE y Continuidad por sector): título-conclusión, franja de 4–5 indicadores, tres columnas con cabecera azul marino, fuente al pie.
- **Roadmap ExportIA** (fondo tinta en portada y banda inferior, tarjetas redondeadas gris claro, etiqueta superior roja en mayúsculas).
- **Cifra protagonista**, **ruta o fases**, **comparación en dos columnas**, **cierre con llamada a la acción**.
Mezcla una sola composición por lámina. Detalle y medidas en `references/presentaciones.md`.

## Control de calidad
- Cada lámina o sección se resume en una frase y su título no se parte por falta de espacio.
- Toda cifra tiene unidad, periodo, corte y fuente; las sumas y los porcentajes cuadran entre lámina, nota y tabla.
- Contraste mínimo 4,5:1 para texto; el color nunca es el único portador de significado (añade etiqueta o ícono).
- Sin colores fuera de la paleta ni más de dos tipografías.
- Sin datos personales, secretos, tokens ni documentos de identidad en el material.
- Renderiza e inspecciona cada lámina o pantalla (escritorio y móvil en tableros) antes de entregar.
