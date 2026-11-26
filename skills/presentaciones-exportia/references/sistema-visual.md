# Sistema visual PROMPERÚ · Ruta Exportadora · ExportIA

Síntesis medida en materiales reales (presentaciones y tableros de noviembre de 2026). Cuando dos materiales difieren, esta página dice cuál valor usar en contenido nuevo y cuál se conserva solo para no romper un archivo existente.

## 1. Paleta canónica

| Token | Color | Uso |
| --- | --- | --- |
| `--pp-red` | `#C8102E` | Rojo de trabajo: títulos de lámina, cifras clave, series destacadas, botones y etiquetas superiores. |
| `--pp-red-dark` | `#A50B26` | Hover, texto rojo sobre fondo tenue, borde de elemento activo. |
| `--pp-red-deep` | `#7F0A18` | Cabecera granate de tableros (Test del Exportador). Texto blanco encima. |
| `--pp-red-tint` | `#FBE6EA` | Fondo tenue para énfasis (tarjetas «Y recomienda», avisos). |
| `--pp-logo-red` | `#C4122F` | Rojo exacto del logotipo. Solo para igualar el logotipo; no para texto nuevo. |
| `--pp-ink` | `#222831` | Texto principal, portada y banda inferior oscuras, botones secundarios. |
| `--pp-text-2` | `#5F6268` | Texto secundario, leyendas, subtítulos. |
| `--pp-line` | `#D9DCE1` | Bordes y divisores. |
| `--pp-gray-100` | `#F4F5F7` | Tarjetas y superficies de apoyo. |
| `--pp-canvas` | `#F3F6F7` | Fondo de página en tableros. |
| `--pp-navy` | `#0D3550` | Cabeceras de bloque, borde superior de indicadores, segunda serie de datos. |
| `--pp-blue` | `#1777B4` | Serie comparativa clara en gráficos web. |
| `--pp-focus` | `#0A73AD` | Anillo de foco (accesibilidad). |
| Estados en láminas | `#2E7D32` · `#C98F00` · `#C62828` | Verde (exportarían, cumple), ámbar (media), rojo de alerta (en riesgo). |
| Estados en web | `#18815B` · `#C88708` (texto `#805500`) · `#BA1738` | Equivalentes para tableros; el ámbar de texto es más oscuro para contraste. |

Reglas: un color significa una sola cosa en todo el documento. El rojo de marca y el rojo de alerta no se confunden: en láminas con estados, el riesgo usa `#C62828` y se acompaña siempre de la palabra «en riesgo». No uses la paleta genérica del programa, degradados decorativos ni sombras pesadas.

## 2. Tipografía

| Contexto | Familia | Tamaños observados |
| --- | --- | --- |
| Láminas ejecutivas y fichas | Arial | Título 22–24 pt; cuerpo 12 pt; tablas 9–12 pt; fuente 8,5–10 pt. |
| Roadmap ExportIA | Títulos y portada en Montserrat Bold; resto Arial | Portada 40 pt; título 28 pt; subtítulo 14 pt; etiqueta superior 11 pt; texto de tarjeta 11–14 pt; notas 8,5–9,5 pt. |
| Tablero de continuidad | Arial 14 px | Título 30 px; cifra de indicador 27 px; etiquetas 12 px. |
| Tableros del Test del Exportador | Inter con respaldo Segoe UI y Arial | Base 13 px; títulos con `letter-spacing` negativo. |
| Tablero de competitividad SBC | Segoe UI con respaldo Arial | Base 15 px. |

Para contenido nuevo usa Arial en todo; usa Montserrat Bold solo en títulos de portada y de lámina del Roadmap ExportIA, con Arial Bold de respaldo. No introduzcas otras tipografías.

## 3. Logotipos y recursos (`assets/`)

| Archivo | Verificado | Uso |
| --- | --- | --- |
| `promperu-color.png` | 425 × 258 px, RGBA, fondo transparente; rojo del logotipo `#C4122F` y texto `#282828`. Tiene margen interno. | Fondos blancos o muy claros. En tableros con cabecera blanca, esquina superior izquierda. |
| `promperu-ruta-exportadora-reverse.png` | 2500 × 497 px, RGBA; todo blanco sobre transparente (invisible sobre blanco). Lockup «PROMPERÚ \| Ruta Exportadora». | Sobre rojo, granate, azul marino, tinta o fotografía oscura. En los tableros reales va en la cabecera roja o azul marino, a la derecha o a la izquierda, con 240–350 px de ancho. |
| `patron-barras-gris.png` | 1628 × 458 px, modo paleta con transparencia; barras verticales casi negras (`#1B1513`) al 60 % de opacidad, que se ven grises, sin texto. | Decorativo. No aparece en ninguna de las presentaciones ni los tableros revisados. Úsalo solo si el usuario lo pide. |

Nombre anterior del tercer archivo: `vertical-accent-rule.png`. Se renombró porque no es una regla de acento sino un patrón de barras tipo código de barras. Los nombres de los otros dos archivos se confirmaron.

Reglas: no deformes, recortes ni recolorees; un lockup por pantalla; área libre mínima igual a la altura del logotipo; no pongas texto ni otros logos dentro de esa área; los logotipos de aliados van en una banda secundaria.

## 4. Diferencias detectadas entre el skill original y los materiales reales

El skill original se construyó sobre la presentación web de Exporberto. Los materiales posteriores usan una paleta y una escala distintas. Se corrigió así:

| Tema | Skill original | Observado | Decisión |
| --- | --- | --- | --- |
| Rojo principal | `#C4122F` | `#C8102E` en fichas SDE y tablero de continuidad; `#C9102E` en el Roadmap ExportIA; `#C4122F` solo en el logotipo y en la presentación web de Exporberto | Usar `#C8102E`; `#C4122F` queda como rojo del logotipo. |
| Rojo intenso y rojo oscuro | `#DA291C` y `#7F0A18` | Aparecen solo en la cabecera de los tableros del Test del Exportador (`#7F0A18` cabecera, `#DA291C` borde inferior) | `#7F0A18` se conserva como granate de cabecera; `#DA291C` queda como legado. |
| Negro y grises | `#000000`, `#595959`, `#7F7F7F`, `#BFBFBF` | Tinta `#222831` (Roadmap) o `#2B2C2F` (fichas); texto secundario `#5F6268` o `#6B6B6B`; líneas `#D9DCE1` o `#E3E3E7` | Usar `#222831`, `#5F6268`, `#D9DCE1`, `#F4F5F7`. `#2B2C2F` se acepta al editar fichas existentes. |
| Azul de datos | `#0070C0` | `#0D3550` (azul marino) como estructura y segunda serie en láminas; `#1777B4` en tableros; `#0070C0` solo en la presentación web de Exporberto | Usar `#0D3550` en láminas y `#1777B4` en web. |
| Estados | No definidos | Verde, ámbar y rojo de alerta en fichas y tableros | Se añadieron (sección 1). |
| Tamaño de cuerpo | 14–18 pt, mínimo 14 pt | 11–14 pt en el Roadmap; 12 pt y tablas de 9–12 pt en las fichas | Cuerpo 11–14 pt; mínimo 9 pt salvo notas. La regla de 14 pt solo vale para láminas con poco texto. |
| Título de lámina | 32–45 pt | 22–24 pt en fichas; 28 pt en el Roadmap; 40 pt en portada | Usar 22–28 pt; 40 pt en portada. |
| Logotipo en láminas | Esquina superior derecha de cada lámina clara | Las presentaciones revisadas (fichas y Roadmap) no llevan logotipo en las láminas internas; usan franja roja lateral o etiqueta roja. El logotipo sí aparece en las cabeceras de los tableros y en la portada web de Exporberto | En láminas, logotipo opcional en portada y cierre; en tableros, siempre en la cabecera. |
| «Evita tablero de tarjetas» | Evitar | Las fichas con indicadores en tarjetas son el formato real de César | Permitido en fichas e indicadores; evitar solo el mosaico sin jerarquía. |
| Espacio en blanco | «Prefiere aire» | Regla de César: aprovechar el espacio, sin blancos | Prevalece la regla de César. |
| Versión antigua del Roadmap | — | La versión 2.1 (agosto de 2026) usa fondo rojo oscuro, DM Sans y Dela Gothic One; fue reemplazada por la versión 3 «con la línea gráfica de ExportIA» | No usar el estilo de la versión 2.1. |
| Formato numérico | — | Fichas y tablero de continuidad: «2,021» y «44.6 %». Perfil CAF y Roadmap: «19 461» y «17,9 %» | Ver `references/redaccion-y-datos.md`. |

## 5. Variantes de tablero (todas válidas; elige según el tipo)

| Variante | Cabecera | Fondo | Acento | Familia |
| --- | --- | --- | --- | --- |
| Continuidad exportadora (cartera de empresas) | Azul marino `#17384B` con borde superior rojo de 5 px | `#F3F6F7` | `#C8102E` | Arial |
| Test del Exportador (dinámica de la cartera, consulta) | Granate `#7F0A18` con borde inferior `#DA291C` | Papel cálido `#F4F1ED` | `#7F0A18` y azul de mapa `#376781` | Inter |
| Test de competitividad SBC | Blanca con borde superior rojo `#AA1826` | `#F5F5F2` | `#AA1826`; estados con contraste reforzado | Segoe UI, Arial |

Para tableros nuevos, parte de la variante de continuidad y los tokens de `assets/tokens.css`. Las otras variantes se conservan en sus tableros ya publicados; no las mezcles en una misma pantalla.

## 6. Material fuera de la identidad institucional

- Diagramas de arquitectura técnica (por ejemplo, «Arquitectura Ruta Exportadora IA»): usan una paleta técnica propia (verde azulado, violeta, ámbar, con modo oscuro). Úsala solo en diagramas de arquitectura, nunca en láminas o tableros institucionales.
- Páginas personales del autor y firmas de correo (`#D52B1E` en las firmas): no aplican a este sistema.
