# Tableros web (HTML y CSS)

Patrones observados en los tableros de PROMPERÚ: «Probabilidad de exportar en 2026» (continuidad exportadora), «Dinámica de la cartera del Test del Exportador», «Consulta del Test del Exportador» y «Test de competitividad SBC 2027». Úsalos para crear o revisar tableros nuevos. Funcionan en cualquier herramienta: la salida es un único archivo `.html` con CSS y JavaScript propios.

## 1. Principios

- **Un solo archivo, sin dependencias externas.** CSS y JavaScript en línea, gráficos en SVG o con elementos HTML, datos incrustados como JSON en el archivo y logotipos como imagen incrustada o ruta relativa. Sin CDN ni bibliotecas de gráficos: el tablero debe abrir sin conexión y desde un correo o una unidad compartida.
- **Conclusión primero.** El título de página y una línea de contexto dicen qué responde el tablero; los indicadores principales van arriba; el detalle, abajo.
- **Filtros a la izquierda, resultado a la derecha.** Todos los indicadores, el gráfico y la tabla responden al mismo filtro y muestran cuántos registros hay en la vista.
- **Datos con procedencia.** Visible en la cabecera: periodo, fecha de corte y fuente («Datos: Centro de Datos PROMPERÚ, corte 12.10.2026»). Los totales se explican (qué incluye el universo, qué es una «exportadora esperada»).
- **Español, sin siglas sin desarrollar** en etiquetas, títulos y ayudas.

## 2. Estructura de página

```
<header>   franja de marca: logotipo reverso + título del tablero + contexto + acción «Cómo leer…»
<aside>    filtros (288 px en escritorio; panel desplegable en móvil)
<main>
  <section> título (h1) + una línea de contexto + etiqueta de edición («Base acumulada a agosto 2026»)
  <section> franja de indicadores (3–6 tarjetas) y, si aplica, barra de distribución
  <section> barra de herramientas: «N empresas de M» · orden · exportar · chips de filtros activos
  <section> tabla o gráficos principales con paginación
<aside role="dialog"> ficha de detalle a la derecha (540 px) al abrir una fila
```

Reglas de diseño:

- Cabecera de 79 px en azul marino `#17384B` con borde superior rojo de 5 px (variante de continuidad), o granate `#7F0A18` con borde inferior `#DA291C` (variante Test del Exportador). Logotipo reverso de 240–350 px de ancho; separador vertical fino entre logotipo y título.
- Lienzo `#F3F6F7`; tarjetas blancas con borde `#D8E1E6` y radio 12–16 px (7 px en controles).
- Rejilla máxima de 1,660–1,920 px, centrada; relleno lateral `clamp(20px, 2.5vw, 42px)`.
- Puntos de corte observados: 1,260, 930 y 650 px. En ≤930 px los filtros pasan a un botón «Filtros» y las columnas de tabla secundarias se ocultan; en ≤650 px los indicadores van de 1 o 2 por fila.

## 3. Tarjetas de indicador

Cada tarjeta contiene: etiqueta en mayúsculas (12 px, negrita, `#526774`), cifra grande (27–30 px, negrita, `letter-spacing` negativo, `tnum`), descriptor de una línea con unidad, periodo o base de cálculo. Un borde superior de 2–3 px indica la categoría.

```css
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}
.kpi{background:var(--pp-white);border:1px solid var(--pp-line);border-top:3px solid var(--pp-navy);
     border-radius:var(--pp-radius);padding:14px 16px}
.kpi.accent{border-top-color:var(--pp-red)}
.kpi .label{font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:var(--pp-text-2)}
.kpi .value{font-size:28px;font-weight:800;letter-spacing:-.025em;color:var(--pp-navy);font-feature-settings:"tnum"}
.kpi.ok .value{color:var(--pp-ok)} .kpi.risk .value{color:var(--pp-risk)}
.kpi .note{font-size:12px;color:var(--pp-text-2)}
```

Dos subtítulos útiles: en el descriptor, la composición («19,461 cohorte 2021–2025 + 1,749 nuevas 2026»); en la tarjeta de estado, la regla («Suma de probabilidades · 19,461 RUC»).

## 4. Gráficos

- Hechos con SVG o con `div` de ancho porcentual. Un color por significado; la serie principal en rojo `#C8102E`, la segunda en `#0D3550` o `#1777B4`, el resto en grises.
- **Barra de distribución** de una sola fila (alta, media, baja, sin puntaje) con leyenda de recuadros de 10 px y conteo por categoría. Orden de colores: verde `#18815B`, ámbar `#C88708`, rojo `#BA1738`, gris azulado `#8298A4` para «sin dato».
- **Barras de progreso** en tabla (probabilidad) y en perfiles de madurez (pista gris `#E2E9EC` con relleno de color y valor numérico al lado).
- **Mapa por regiones** (Perú): coropleta en SVG con una escala de un solo matiz del azul `#376781`; tooltip oscuro `#113650` con total y desglose; clic fija o quita la región como filtro.
- **Cuadrícula de años** como filtro temporal (botones 3 × n; los activos en rojo) y botón de reproducción «Dinámica» para animar la serie.
- Siempre: título del gráfico con unidad, etiquetas directas, valores exactos al pasar el cursor o en tabla, descripción textual para lectores de pantalla (`aria-label` o texto oculto con la tabla equivalente).

## 5. Tablas

- Cabecera fija (`position:sticky`) con fondo `#EAF0F2`, texto 12 px en mayúsculas, negrita, `#3C5B6C`; columnas ordenables con `aria-sort`.
- Filas de 40–52 px, sin cuadrícula vertical, separador horizontal fino; nombre en negrita y debajo el identificador en gris.
- Etiquetas de estado como «píldoras» de radio 4 px, 12 px, negrita, con fondo tenue y texto oscuro del mismo matiz (alta: verde `#E1F1E8` con `#126447`; media: ámbar `#FFF0D0` con `#805500`; baja: rosa `#FADDE3` con `#8E2236`; neutro: azul grisáceo `#E7EEF2` con `#234A62`). Siempre con palabra, no solo color.
- Cifras alineadas a la derecha o con barra bajo el número; porcentajes con un decimal y espacio antes del símbolo según el estándar de `references/redaccion-y-datos.md`.
- Paginación inferior («1–50 de 21,210 · página 1 de 425») con botones Anterior y Siguiente; exportación a CSV desde la barra de herramientas respetando los filtros activos.

## 6. Filtros

- Agrupados con títulos en mayúsculas rojos pequeños («PRONÓSTICO Y TRAYECTORIA», «UBICACIÓN Y ACTIVIDAD»).
- Búsqueda por nombre o identificador con atajo de teclado («/») anunciado en una ayuda.
- Selectores nativos con icono de flecha; grupos excluyentes como lista de opciones con conteo («Todas las empresas · 21,210»); interruptores segmentados para dos estados («Total | Activa»).
- Chips de filtros activos sobre la tabla, cada uno con botón para quitarlo, y un botón «Limpiar todo».
- Un aviso informativo (fondo `#EDF5F8`, texto `#285168`, ícono de información) explica los límites de la base o el significado del pronóstico.

## 7. Detalle en panel lateral

Al activar una fila se abre un panel a la derecha (hasta 540 px) con `role="dialog"`, `aria-modal="true"`, foco atrapado, cierre con Escape y devolución del foco a la fila. Secciones: identificación, situación actual, historial, pronóstico y fuentes. Animación de 0,22 s que respeta `prefers-reduced-motion`.

## 8. Accesibilidad

- Contraste mínimo 4,5:1 en texto; ámbar para texto con `#805500`. Verifica las combinaciones de píldoras.
- Anillo de foco visible: `:focus-visible{outline:3px solid var(--pp-focus);outline-offset:2px}`.
- Estructura semántica: `header`, `aside` con `aria-label`, `main`, `section` con `aria-labelledby`, `table` con `aria-label`, botones con `aria-pressed` cuando alternan.
- El color nunca es el único portador de significado; añade texto o ícono.
- Clase `.sr-only` para textos de apoyo a lectores de pantalla; `@media (prefers-reduced-motion:reduce)` desactiva animaciones.
- Objetivos táctiles de al menos 36–40 px de alto.
- Idioma: `<html lang="es">`.

## 9. Rendimiento y datos

- Datos incrustados y paginados; filtra y ordena en memoria. Hasta unos 25,000 filas funciona sin servidor; más allá, usa agregados.
- No incluyas datos personales de personas naturales, documentos de identidad ni credenciales. Para empresas, usa el Registro Único de Contribuyentes (RUC) y la razón social solo si el tablero es de uso interno y el usuario lo autoriza.
- Muestra siempre la versión de los datos (corte, versión de la base HS6) en la cabecera o en el pie.

## 10. Verificación

1. Abre el archivo sin conexión y comprueba que no hay solicitudes externas.
2. Captura pantalla en 1,440 × 900 px y en 390 px de ancho; revisa que nada se corte ni se solape.
3. Ejecuta `python scripts/validar_identidad.py tablero.html` para detectar colores fuera de la paleta y tipografías no previstas.
4. Prueba el teclado: tabulación en orden lógico, apertura y cierre del panel, orden de columnas.
5. Compara las cifras de las tarjetas con la tabla filtrada.

Ejemplo mínimo: `examples/dashboard_ejemplo.html`.
