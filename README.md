# presentaciones-exportia

Skill de identidad visual, redacción y reglas de datos de PROMPERÚ, la Ruta Exportadora y el proyecto ExportIA (Exporberto, Ruth y el Centro de Datos). Sirve para crear o revisar presentaciones, láminas con indicadores, tableros web e informes, en español y con tono ejecutivo.

Los logotipos en `skills/presentaciones-exportia/assets/` son de PROMPERÚ y se usan según su manual de marca institucional. Están incluidos para aplicarlos en el material.

## Instalación

El comando que instala este skill es:

```bash
npx skills add Shalon90/presentaciones-exportia
```

Eso descarga el repositorio y te deja elegir el skill y el agente (Claude Code, Cursor, Codex y otros compatibles). Para instalarlo sin preguntas, por ejemplo en Claude Code y en el proyecto actual:

```bash
npx skills add Shalon90/presentaciones-exportia --skill presentaciones-exportia -a claude-code -y
```

Para verlo sin instalar:

```bash
npx skills add Shalon90/presentaciones-exportia --list
```

Requiere Node.js 22.20 o posterior. El atajo `npx skills add presentaciones exportia` no funciona: el CLI espera `dueño/repositorio` en un solo argumento.

## Contenido

```
skills/presentaciones-exportia/
├── SKILL.md                         instrucciones y frontmatter
├── references/                      sistema visual, láminas, tableros, ExportIA y redacción
├── assets/                          logotipos, patrón gráfico y tokens (CSS y JSON)
├── scripts/validar_identidad.py     revisa colores y tipografías de un .pptx o .html
└── examples/                        una lámina y un tablero de ejemplo (datos ficticios)
```

## Otros modos de uso

### Claude Code
Copia `skills/presentaciones-exportia/` a `~/.claude/skills/presentaciones-exportia/` o a `.claude/skills/` del proyecto.

### Claude.ai
Comprime la carpeta `skills/presentaciones-exportia/` en un zip y súbelo en Configuración → Capacidades → Skills.

### Cursor
Si tu versión admite Agent Skills, copia la carpeta a `.cursor/skills/` o a `~/.cursor/skills/`. Si no, crea `.cursor/rules/presentaciones-exportia.mdc` con el contenido de `SKILL.md` y referencia los archivos de `references/` con `@`.

### Codex y otros agentes que leen `AGENTS.md`
Copia la carpeta al repositorio e indica en `AGENTS.md`: «Para presentaciones, tableros o textos de PROMPERÚ y ExportIA, lee `skills/presentaciones-exportia/SKILL.md`».

### Cualquier otro modelo
Pega el contenido de `SKILL.md` como instrucciones de sistema y, cuando haga falta el detalle, adjunta el archivo de `references/` y los logotipos de `assets/`.

## Validación opcional

```bash
python skills/presentaciones-exportia/scripts/validar_identidad.py mi_presentacion.pptx
python skills/presentaciones-exportia/scripts/validar_identidad.py mi_tablero.html
```

Solo requiere Python 3.8 o superior.

## Licencia

El texto, el código y los ejemplos se publican bajo la licencia MIT (véase `LICENSE`). Los logotipos son de PROMPERÚ y se usan según su manual de marca institucional.
