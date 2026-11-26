# Redacción, cifras y fuentes

Reglas de trabajo de César Santos para todo material de PROMPERÚ y ExportIA.

## 1. Redacción

- **Español**, registro formal y directo. Sin anglicismos innecesarios.
- **Conclusión primero.** La primera frase de un párrafo, informe o lámina es la conclusión; el sustento va después.
- **Títulos que afirman:** «Los productos pesqueros tienen la mayor continuidad (48,5 %) y la menor brecha», no «Productos pesqueros».
- **Nombres completos y sin siglas sin desarrollar.** Primera aparición: nombre completo y, si hace falta, la sigla entre paréntesis. Nombres propios de productos (ExportIA, Exporberto, Ruth, RUTEX) y la marca PROMPERÚ se conservan tal cual. Algunas siglas de uso habitual en los datos (RUC, FOB, HS6) se definen en una nota al pie o glosario del documento: Registro Único de Contribuyentes; valor libre a bordo (FOB, por sus siglas en inglés); Sistema Armonizado a seis dígitos (HS6, por sus siglas en inglés).
- **Frases cortas y verbos concretos.** Tres a cinco mensajes por composición.
- **Gráficos y cuadros siempre que ayuden** a probar un punto; el texto interpreta, no repite.
- **Aprovecha el espacio.** Sin áreas vacías en láminas y sin párrafos aislados en una página en blanco.
- **Sin restos de código ni de plantilla:** nada de nombres de variables, llaves, marcadores «lorem», «TODO», «null», «undefined», «NaN», rutas de archivo ni identificadores internos en el texto visible.
- Cuando cuentes algo, usa verbos de acción: «retener 442», «captar 125 nuevas».

## 2. Cifras

Toda cifra lleva:

1. **Unidad** (empresas, US$ millones, %, puntos porcentuales).
2. **Periodo** (2021–2025, enero–agosto de 2026).
3. **Corte** (fecha hasta la que están los datos) y, si aplica, **versión** de la base.
4. **Fuente** (documento, tablero o base) y, si corresponde, **elaboración**.

Formato:

- Un solo estilo numérico por documento. En contenido nuevo de ExportIA y del perfil de cooperación técnica usa el estándar del perfil: separador de miles con espacio (19 461), coma decimal (17,9 %), espacio antes de «%». Al editar fichas o tableros que ya usan coma de miles y punto decimal (2,021; 44.6 %), conserva ese estilo dentro del archivo. **Pendiente de decisión de César:** unificar todo al estándar del perfil. Hasta entonces no mezcles estilos dentro de un mismo documento.
- Moneda: «US$ 7 090 millones» o «US$ 100 mil»; no abrevies a «M» ni a «k».
- Porcentajes con un decimal salvo que el dato de origen traiga otra precisión.
- Rangos con raya: «2021–2025».
- Verifica que las sumas cuadren entre título, tarjetas, tablas y notas (por ejemplo, cohorte + nuevas = total). Si hay diferencias legítimas por método o universo, explícalas en una nota de conciliación.

Plantilla de fuente al pie: «Fuente: [documento o base] ([versión]), corte [fecha]; [universo y criterio]. Elaboración: [área]».

## 3. Fuentes de verdad

- **Exportaciones:** únicamente la base reducida HS6 del Centro de Datos de PROMPERÚ. Nunca la API basada en la declaración única de aduanas (DUA). Cita el corte y la versión que entregue la herramienta.
- **Ruta Exportadora:** cuenta por el estado completo («ACEPTADO», «PENDIENTE», etc.), nunca por búsqueda parcial de texto.
- **Continuidad y cohortes:** el análisis de continuidad de PROMPERÚ y el tablero de continuidad exportadora, con su corte.
- **Documentos del proyecto:** el perfil de cooperación técnica vigente y el Roadmap ExportIA vigente.
- Si dos fuentes difieren, muestra ambas cifras con su método y señala cuál rige; no elijas en silencio.
- Un dato que falta se escribe «pendiente»; no se infiere ni se redondea para completarlo.

## 4. Definiciones de continuidad usadas en las fichas por sector

- **Exportarían** (criterio operativo): empresas con valor FOB hasta el corte o con probabilidad alta (≥ 70 %), sobre la cohorte más las nuevas del año.
- **En riesgo:** probabilidad media (30–70 %) o empresas activas el año previo con probabilidad baja (< 30 %).
- **Nuevas del año:** empresas sin puntaje original que exportan por primera vez en el año.
- **Niveles de contacto:** nivel 1 (prioridad alta: retener las probables sin valor FOB aún y las de riesgo medio, más captar las nuevas de mayor valor), nivel 2 (nuevas de menor valor y de riesgo bajo con exportación previa relevante), nivel 3 (resto en riesgo bajo) y «revisión por padrón» (pertenecerían al nivel 1 pero su padrón no figura activo).
- El umbral de valor de la cartera propuesta (por ejemplo, US$ 100 mil) se declara en la lámina.
- Un método distinto (por ejemplo, sumar probabilidades solo sobre la cohorte) da cifras distintas; explica el método en una nota cuando compares con otro documento.

## 5. Privacidad y seguridad

- Nada de secretos, claves, tokens, credenciales ni cadenas de conexión en ningún material.
- Nada de documentos de identidad, domicilios, teléfonos ni datos personales de personas naturales.
- Las empresas se identifican por razón social y Registro Único de Contribuyentes solo cuando el material es de uso interno y el responsable lo autoriza.

## 6. Confirmaciones

- No envíes correos ni mensajes a terceros ni publiques material sin aprobación expresa de César; prepara borradores.
- No elimines archivos: muévelos a una carpeta «Por eliminar» y deja constancia de cada movimiento.
- Pide confirmación antes de cualquier acción que afecte producción (publicar, reemplazar o desplegar tableros y servicios).
- No reportes avances parciales de un proyecto que se entrega al completo.
