# presentaciones-exportia

Skill en formato estándar *Agent Skills* (carpeta con `SKILL.md`, `references/`, `assets/` y `scripts/`) que enseña a un modelo a crear y revisar material de PROMPERÚ, la Ruta Exportadora y el proyecto ExportIA (Exporberto, Ruth y el Centro de Datos):

- **Presentaciones** (PowerPoint o Google Slides): fichas ejecutivas con indicadores y láminas del Roadmap ExportIA.
- **Tableros web** en un solo archivo HTML y CSS.
- **Redacción y cifras**: español, tono ejecutivo con la conclusión primero, nombres completos, cifras con unidad, periodo, corte y fuente; HS6 como fuente oficial de exportaciones.
- **Contenido de ExportIA**: objetivo general, soluciones, hoja de ruta, metas del perfil y mensajes por público (sin presupuesto).

Fue construido a partir del skill original «presentaciones-promperu-exportaciones» y de la revisión de presentaciones y tableros reales de noviembre de 2026. Las diferencias con el original están en la sección 4 de `references/sistema-visual.md`.

## Contenido

```
presentaciones-exportia/
├── SKILL.md                         instrucciones principales y frontmatter (name, description)
├── README.md                        este archivo
├── references/
│   ├── sistema-visual.md            paleta, tipografía, logotipos, diferencias entre materiales
│   ├── presentaciones.md            composiciones y medidas de láminas
│   ├── dashboards.md                patrones de tableros web y accesibilidad
│   ├── exportia.md                  mensajes clave y metas de ExportIA
│   └── redaccion-y-datos.md         reglas de redacción, cifras, fuentes y privacidad
├── assets/
│   ├── promperu-color.png           logotipo para fondos claros
│   ├── promperu-ruta-exportadora-reverse.png   lockup blanco para fondos oscuros
│   ├── patron-barras-gris.png       patrón decorativo (opcional)
│   ├── tokens.css                   paleta como variables CSS
│   └── tokens.json                  paleta y tipografía para cualquier herramienta
├── scripts/
│   └── validar_identidad.py         revisa colores, tipografías y tamaños de un .pptx o .html
└── examples/
    ├── crear_lamina_ejemplo.py      genera lamina_ejemplo.pptx con python-pptx
    ├── lamina_ejemplo.pptx/.png     ficha ejecutiva de ejemplo (datos ilustrativos)
    └── dashboard_ejemplo.html/.png  tablero de ejemplo con filtros (datos ficticios)
```

## Instalación recomendada

Desde un proyecto, con el CLI [skills](https://github.com/vercel-labs/skills):

```bash
npx skills add Shalon90/presentaciones-exportia
```

## Cómo usarlo

El modelo solo necesita leer `SKILL.md`; las referencias se cargan según el entregable.

### Claude Code
1. Copia la carpeta a `~/.claude/skills/presentaciones-exportia/` (todos los proyectos) o a `.claude/skills/` dentro de un repositorio (solo ese proyecto).
2. Abre Claude Code. El skill se activa solo cuando la tarea coincide con su descripción; también puedes pedirlo: «Usa el skill presentaciones-exportia para crear una lámina…».

### Claude.ai (web y aplicación)
1. Comprime la carpeta en `presentaciones-exportia.zip` (la carpeta debe quedar en la raíz del zip).
2. En Configuración → Capacidades → Skills, sube el zip. Actívalo en la conversación.

### Cursor
1. Si tu versión de Cursor admite Agent Skills, copia la carpeta a `.cursor/skills/` del proyecto (o a `~/.cursor/skills/`). Si no, conviértela en una regla: crea `.cursor/rules/identidad-visual-promperu.mdc` con el contenido de `SKILL.md` y referencia los archivos de `references/` con `@`.
2. Pide: «Sigue la identidad visual de PROMPERÚ para este tablero».

### Codex y otros agentes que leen `AGENTS.md`
1. Copia la carpeta al repositorio (por ejemplo, `skills/presentaciones-exportia/`).
2. En `AGENTS.md` añade: «Para presentaciones, tableros o textos de PROMPERÚ y ExportIA, lee `skills/presentaciones-exportia/SKILL.md` y las referencias que indique».

### Cualquier otro modelo (instrucciones de sistema)
- Pega el contenido de `SKILL.md` como instrucciones de sistema. Cuando el modelo necesite el detalle, pega o adjunta el archivo de `references/` correspondiente (el modelo no puede abrir rutas locales por sí solo).
- Si el modelo genera código, indícale que use `assets/tokens.css` o `assets/tokens.json`, y entrégale los logotipos de `assets/` como archivos adjuntos.

## Validación opcional

```bash
python scripts/validar_identidad.py mi_presentacion.pptx
python scripts/validar_identidad.py mi_tablero.html
```

Solo requiere Python 3.8 o superior (biblioteca estándar). Informa colores fuera de la paleta, tipografías no previstas, texto menor de 9 pt, restos de plantilla, solicitudes externas y condiciones básicas de accesibilidad. Es una ayuda: los tonos tenues de estados y los grises azulados pueden aparecer como aviso y no son errores por sí mismos. Con `--strict` devuelve código de salida 1 si hay hallazgos.

Para regenerar la lámina de ejemplo: `pip install python-pptx` y `python examples/crear_lamina_ejemplo.py`. El tablero de ejemplo busca los logotipos en `../assets/`, así que ábrelo desde la carpeta del skill.

## Alcance y límites

- Los logotipos son marcas de PROMPERÚ; úsalos solo en material institucional autorizado.
- Las cifras de `references/exportia.md` provienen del perfil del 13 de noviembre de 2026 y del Roadmap ExportIA versión 3; verifícalas antes de reutilizarlas. No hay presupuesto ni montos de financiamiento.
- El skill no contiene secretos, credenciales, datos personales ni nombres de empresas.
- Formato numérico único: coma para miles y punto para decimales (ver `references/redaccion-y-datos.md`).

## Licencia

El texto, el código y los ejemplos se publican bajo la licencia MIT del repositorio. Los logotipos en `assets/` son de PROMPERÚ y se usan según su manual de marca institucional.
