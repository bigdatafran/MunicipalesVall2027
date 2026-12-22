# CLAUDE.md — Informe estadístico municipales Valladolid 2027

## Qué es este proyecto

Informe estadístico para el **PP de Valladolid** de cara a las **elecciones municipales de mayo de 2027**. Ámbito: **solo el municipio de Valladolid** (INE 47186). No se analiza ningún otro municipio de la provincia.

Autor: Francisco Rodríguez Redondo. Trabaja una sola persona con Claude Code.

El análisis termina en dos cosas: una **lista priorizada de secciones** para la campaña y unos **escenarios 2027** (nunca un pronóstico). Todo lo demás sirve para construirlas.

## Dos productos por capítulo

| Para quién | Fichero | Contenido |
|---|---|---|
| El autor | `notebooks/NN_nombre.ipynb` | Código, tablas, gráficos, comprobaciones y notas técnicas |
| El PP | `informe/capitulos/NN_nombre.md` | Texto para la dirección del partido, figuras PNG y recuadro final «Claves para la campaña». Sin código |

Al final se monta un único PDF con todos los capítulos (ver `.claude/rules/informe_final.md`).

## Instrucciones de cada capítulo: `.claude/rules/`

Cada capítulo tiene su fichero de reglas en `.claude/rules/capNN_nombre.md`, con un campo `paths:` que apunta a su notebook y a su .md. **Claude Code solo lo carga cuando se crea o modifica ese capítulo**; no lo leas si no vas a tocarlo. Si tienes que crear un capítulo cuyo notebook todavía no existe, lee su regla explícitamente antes de empezar.

| NN | Capítulo | Regla |
|---|---|---|
| 00 | Introducción (objetivo, fuentes, concejales art. 179, calendario) | `cap00_introduccion.md` |
| 01 | Datos y calidad | `cap01_datos_calidad.md` |
| 02 | Cartografía, armonización de secciones, distritos y barrios | `cap02_cartografia.md` |
| 03 | Población por sección (INE) | `cap03_poblacion.md` |
| 04 | Renta por sección (Atlas de renta del INE) | `cap04_renta.md` |
| 05 | Resultados históricos de ciudad | `cap05_resultados_ciudad.md` |
| 06 | El PP por sección | `cap06_pp_seccion.md` |
| 07 | Participación y abstención (evolución) | `cap07_participacion.md` |
| 08 | La participación del 29N por sección | `cap08_participacion_29n.md` |
| 09 | Voto dual | `cap09_voto_dual.md` |
| 10 | Competencia PP–Vox y PP–PSOE | `cap10_competencia.md` |
| 11 | Voto y perfil de las secciones | `cap11_voto_perfil.md` |
| 12 | Índice de priorización de secciones | `cap12_priorizacion.md` |
| 13 | Escenarios 2027 (D'Hondt, 29 concejales) | `cap13_escenarios.md` |
| 14 | Conclusiones y recomendaciones | `cap14_conclusiones.md` |
| — | Montaje del PDF final | `informe_final.md` |

## Forma de trabajar (obligatoria)

1. **Un capítulo cada vez, en orden.** Un capítulo solo puede usar salidas de capítulos ya aprobados.
2. Para cada capítulo:
   1. El agente **`analista`** crea o modifica el notebook, lo ejecuta entero, guarda las salidas derivadas y escribe el .md del capítulo.
   2. El agente **`contrastador`** recalcula por su cuenta las cifras clave, comprueba que el .md dice lo mismo que el notebook y deja su informe en `revisiones/capNN_contraste.md` con veredicto **APTO / NO APTO**.
   3. Si sale NO APTO, el analista corrige y el contrastador vuelve a revisar.
   4. Con APTO, se pasa la skill **`humanizer-es`** sobre `informe/capitulos/NN_nombre.md` (solo ese fichero, nunca el notebook) para que el texto suene natural. Reglas: no puede cambiar ninguna cifra, nombre de partido, sección, distrito ni barrio, ni las rutas de las figuras, ni el aviso de falacia ecológica, ni la etiqueta «escenario, no pronóstico». Después, el contrastador compara las cifras del .md antes y después (guarda una copia previa en `revisiones/capNN_antes_humanizer.md`) y anota el resultado en su informe. Si la skill no está disponible en Claude Code, avisa al usuario y sigue sin ella.
   5. Se le enseña al usuario un resumen (cifras clave, figuras, observaciones del contrastador) y **se espera su visto bueno** antes de pasar al siguiente capítulo.
3. Si se modifica un capítulo ya aprobado, se repite el ciclo para ese capítulo y para los que usan sus salidas.
4. Otros agentes que ya existen y siguen vigentes: `infoelectoral` (Ministerio del Interior), `resultadosCYL` (Junta de CyL) y `fiscalizador` (contraste de totales contra una URL que indica el usuario).

## Reglas de entorno

- **Windows**, Python 3.13 gestionado con **uv** (`.python-version`).
  - Ejecutar siempre con `uv run ...`. Nunca `python`, `pip` ni `python -m pip`.
  - **No se instala ninguna librería sin permiso del usuario.** Al empezar, pide permiso **una sola vez** para esta lista y, si te lo da, instálala con `uv add`: `pandas geopandas pyogrio matplotlib xlrd jupyter ipykernel nbconvert scikit-learn`. Cualquier librería posterior (por ejemplo `openpyxl`, `pypandoc_binary`, `mapclassify`) se pide de una en una, explicando para qué hace falta.
  - Ejecutar un notebook: `uv run jupyter nbconvert --to notebook --execute --inplace notebooks/NN_nombre.ipynb`.
- **Git solo para el despliegue del dashboard.** El resto del proyecto (notebooks, datos brutos)
  sigue sin versionar: no hay que hacer `commit` de nada fuera de lo que necesita Streamlit
  Community Cloud para arrancar `dashboard/streamlit_app.py` (el propio `dashboard/` —incluida su
  cartografía autocontenida en `dashboard/data/`, ver `dashboard_general.md`—, `resultados/` e
  `informe/capitulos/14_conclusiones.md`; el dashboard no depende de `src/vall2027` en tiempo de
  ejecución, así que `src/` tampoco hace falta subirlo). **Nunca** `Datos/` ni `Mapas/` (son
  brutos, pesan mucho —el shapefile de secciones supera el límite de 100 MB de GitHub— y el
  dashboard no los necesita en tiempo de ejecución). El repositorio de GitHub
  (`MunicipalesVall2027`, **privado**) existe solo para ese despliegue, no como control de
  versiones del trabajo del informe. `.gitignore` ya excluye `dashboard/.streamlit/secrets.toml`
  y `dashboard/usuarios.db` (nunca se suben: son secretos o se reconstruyen solos). No hay un
  flujo de ramas ni de pull requests: un único `commit` en `main` cada vez que haga falta
  actualizar el despliegue.
- Rutas con `pathlib`, relativas a la raíz del proyecto. Nada de rutas escritas a mano con `\` o `/`.
- Código: variables y funciones en español sin tildes (`seccion`, `votos_pp`). Comentarios, markdown y documentación en español.
- Librería de datos: **pandas** (y geopandas para mapas). Gráficos con **matplotlib**.

## Estructura de carpetas

```
MunicipalesVall2027/
├── Datos/                 # BRUTO. INMUTABLE. Resultados por mesa
│   └── ine/               # BRUTO. Descargas del INE (población, renta), tal cual
├── Mapas/                 # BRUTO. INMUTABLE. secciones/seccionado_2026 (INE, toda España)
│   └── barrios/           # BRUTO. Capa de barrios/zonas del Ayuntamiento (cap. 02)
├── config/
│   ├── partidos.csv       # Armonización de partidos y bloques (ÚNICA fuente)
│   ├── parametros.toml    # Concejales, barreras, pesos y umbrales
│   ├── equivalencias_secciones.csv  # Lo genera el cap. 02 y lo revisa el usuario
│   └── seccion_barrio.csv           # Lo genera el cap. 02
├── src/vall2027/          # Funciones compartidas (carga, armonización, D'Hondt, mapas)
├── notebooks/             # NN_nombre.ipynb, uno por capítulo
├── resultados/            # Datos derivados (CSV UTF-8, separador ;), por capítulo: capNN_*.csv
├── informe/
│   ├── capitulos/         # NN_nombre.md, uno por capítulo
│   ├── figuras/           # capNN_*.png (200 ppp)
│   └── informe_PP.pdf     # Resultado final
├── revisiones/            # capNN_contraste.md (contrastador)
└── .claude/
    ├── agents/            # analista, contrastador, infoelectoral, resultadosCYL, fiscalizador
    └── rules/             # Una regla por capítulo
```

- **Ningún código escribe, modifica ni borra nada en `Datos/` ni en `Mapas/`**, salvo la **descarga autorizada** de ficheros nuevos en `Datos/ine/` y `Mapas/barrios/`, que se guardan tal cual se descargan.
- Todo lo derivado se puede regenerar desde la capa bruta más `config/`.
- Los notebooks importan `src/vall2027` añadiendo `raiz / "src"` a `sys.path` en la primera celda. No modifiques `pyproject.toml` a mano.

## Datos

### Resultados electorales por mesa (`Datos/`)

| Clave | Fichero | Formato | Mesas | Secciones |
|---|---|---|---|---|
| `autonomicas_2022` | `resultados_mesa_valladolid_autonomicas_2022.csv` | Junta CyL: `Distrito`, `Seccion`, `Mesa`, `Censo`, `Total Votantes`, `Votos Nulos`, `Votos Blanco` | 372 | 258 |
| `generales_2023` | `resultados_mesa_valladolid_generales_2023.csv` | Infoelectoral: `codigo_distrito`, `codigo_seccion` (texto con espacio final: strip y entero), `codigo_mesa`, `censo_ine`, `censo_escrutinio`, `votos_blanco`, `votos_nulos`, `votos_candidaturas`; partidos tras `datos_oficiales` | 366 | 252 |
| `municipales_2023` | `resultados_mesa_valladolid_municipales_2023.csv` | Infoelectoral: igual, pero `votos_blancos` y `censo_cera`. ⚠️ `censo_cera` coincide casi siempre con `censo_ine`: probablemente es el censo de escrutinio mal etiquetado. Verificar en el cap. 01 | 366 | 252 |
| `autonomicas_2026` | `resultados_mesa_valladolid_autonomicas_2026.csv` | Junta CyL: `Distrito`, `Sección`, `Mesa`, `Censo`, `Total Votantes`, `Votos Nulos`, `Votos Blancos` | 369 | 252 |
| `generales_2026` (29N) | `resultados_provisionaes_mesa_valladolid_generales_2026.xls` | Excel, hoja **`Mesas`** (solo Valladolid): `Mesa` = `"D-SSS-M"` (p. ej. `1-001-A`), `Censo`, `Certif. Alta`, `Censo Total`, `Votos Totales`, `Votos Nulos`, `Votos Blancos`; partidos desde `PSOE` hasta `ESCAÑOS EN BLANCO`. Las hojas `MesasSinTotalizar` (vacía) y `Municipios` no se usan | 374 | 256 |

- Todos los CSV: UTF-8, separador `;`, una fila por mesa, una columna por candidatura con sus siglas.
- En los ficheros de la Junta no hay votos a candidaturas: se calculan como votantes − nulos − blancos y se comprueban contra la suma de partidos.
- **29N:** el escrutinio provisional por mesa **es el dato del 29N** para este informe. Este supuesto aparece en la metodología.
- Claude no descarga resultados electorales por su cuenta ni escribe cifras de memoria. Los resultados solo entran por los ficheros del usuario o por los agentes `infoelectoral` y `resultadosCYL`.
- **`config/partidos.csv` todavía no tiene las siglas de `generales_2026`** (PSOE, FO, SALF, PANCAL-URCI, MUNDO+JUSTO, VOX, PACMA, FE de las JONS, PODEMOS, PCTE, PP, FA, ESCAÑOS EN BLANCO). En el cap. 01 se propone al usuario su partido armonizado y su bloque, y solo se añaden cuando él los confirme.

### Datos del INE (`Datos/ine/`, caps. 03 y 04)

- **Atlas de Distribución de Renta de los Hogares (ADRH)**: el último publicado es el de **renta 2024** (19-10-2026). Incluye renta, fuentes de ingreso, Gini e indicadores demográficos por sección, con serie desde 2015.
- **Censo anual de población / Estadística continua de población por sección**: edad, sexo y nacionalidad. Usa el último año publicado.
- Los descarga el `analista` **con permiso previo del usuario** para cada descarga. Anota en el notebook y en `Datos/ine/FUENTES.md` la URL, la fecha de descarga y el año de referencia.

### Cartografía

- `Mapas/secciones/seccionado_2026/SECC_CE_20260101.shp`: seccionado del INE a 1-1-2026 de **toda España**, en ETRS89 UTM 30N (EPSG:25830). Se filtra `CUMUN == "47186"` → **252 secciones**. Campos útiles: `CUSEC` (10 dígitos), `CDIS`, `CSEC`, `CUDIS`.
- Leer con `geopandas.read_file(..., engine="pyogrio", where="CUMUN = '47186'")` para no cargar toda España en memoria.
- Barrios: capa del Ayuntamiento que se descarga en el cap. 02 (con permiso).

## Reglas metodológicas comunes

### Secciones
- Identificador único: `secc_id = f"{distrito:02d}{seccion:03d}"` (p. ej. `04039`); `CUSEC = "47186" + secc_id`.
- **Mandan las secciones de los ficheros electorales**, por encima del shapefile.
  - **256 secciones (seccionado del 29N)** para las tablas del 29N y para el ranking de priorización.
  - **252 secciones (INE 2026 = municipales 2023 = generales 2023 = autonómicas 2026)** para las series entre elecciones y para los mapas. Las 4 nuevas del 29N (**04042, 11044, 11045, 11046**) se suman a su sección de origen.
  - Las 6 secciones de las autonómicas 2022 que ya no existen (**01007, 02009, 04023, 05007, 08016, 11013**) se reparten entre sus sucesoras.
  - Si se consigue el polígono de las 4 nuevas, se trabaja con 256 en todo.
- Equivalencias en `config/equivalencias_secciones.csv` (`eleccion; secc_origen; secc_destino; peso; metodo; fuente`): tabla de variaciones del seccionado del INE y, si falta, reparto por electores. La genera el cap. 02 y **la revisa el usuario**.
- La armonización **conserva los totales** municipales de electores y votos.

### Niveles geográficos
- **Sección** (nivel base), **distrito** (12, agregación exacta) y **barrio** (agregación aproximada según `config/seccion_barrio.csv`; siempre con la nota «agregación aproximada»).

### Censo y denominadores
- Mesa → sección: se suman las mesas de cada sección antes de cualquier cálculo.
- Calcula siempre dos denominadores: sobre **electores** y sobre **votantes** (y sobre **válidos** cuando proceda).
- **CERA excluido** de todo análisis por sección. El CERA (censo electoral de españoles residentes-ausentes en el extranjero) nunca se tiene en cuenta: no vota en elecciones municipales y, cuando existe en una elección (generales, autonómicas), su voto se escruta aparte del de las mesas del municipio, así que no debe mezclarse con los totales ni los denominadores por sección. Fuente: INE, «El Censo Electoral», <https://www.ine.es/dyngs/CEL/index.htm?cid=47>.
- **CERE sí se tiene en cuenta**, porque corresponde a electores que votan en las mesas del municipio. CERE es el censo que amplía el CER solo para elecciones municipales (y, en el caso de la UE, también para las europeas): **CERE UE** (ciudadanos de la Unión Europea residentes, inscritos voluntariamente) y **CERE Acuerdos** (nacionales de países con acuerdo de reciprocidad: Bolivia, Cabo Verde, Chile, Colombia, Corea, Ecuador, Islandia, Noruega, Nueva Zelanda, Paraguay, Perú, Reino Unido y Trinidad y Tobago; inscripción no permanente, hay que solicitarla para cada elección municipal). En municipales votan estos electores además de los del CER, y en generales/autonómicas no: marca las secciones donde el censo municipal supere al de generales en más de `umbral_diferencia_censo`.

### Partidos y bloques
- `config/partidos.csv` (`eleccion; siglas_originales; partido_armonizado; bloque`) es la única fuente. Bloques: `PP`, `PSOE`, `Vox`, `izquierda_alternativa`, `Cs_historico`, `otros`.
- Nunca se escribe una agrupación de partidos en el código. Si aparece una sigla que no está en el fichero, el proceso **falla con un error claro**.

### Concejales
- **29 concejales** (art. 179.1 LOREG con la población oficial a 1-1-2026, RD 1089/2026, BOE 3-12-2026). El cálculo y su justificación están en el cap. 00.
- D'Hondt con **barrera del 5 % de los votos válidos** (art. 180 LOREG; válidos = candidaturas + blancos). Mayoría absoluta: 15 concejales.

### Prohibiciones de interpretación
- **Falacia ecológica:** una relación entre variables por sección se describe como relación **entre secciones**, nunca como conducta de los votantes. Cada capítulo con correlaciones lo recuerda.
- **No se da una predicción puntual de concejales.** Solo escenarios, etiquetados «escenario, no pronóstico».
- No se inventan ni se escriben de memoria cifras electorales ni demográficas.

## Validaciones mínimas (en el notebook de cada capítulo que use resultados)

Cada notebook termina con una celda de `assert` que, como mínimo, comprueba:
- votantes = válidos + nulos; válidos = candidaturas + blancos (por mesa y por sección);
- suma de partidos = votos a candidaturas;
- suma de secciones = total municipal de cada elección;
- sin negativos y sin votantes > electores;
- la armonización conserva electores y votos;
- todas las siglas están en `config/partidos.csv`;
- todas las secciones de los mapas existen en el shapefile filtrado.

## Estilo del informe para el PP

- Destinatario: la dirección local o el candidato del PP. Lenguaje claro, frases completas, sin jerga estadística sin explicar.
- Cada capítulo: introducción breve → hallazgos con cifras → figuras → recuadro **«Claves para la campaña»** (3–6 puntos accionables).
- Cifras en formato español (`12.345`, `34,5 %`). Porcentajes con un decimal. Fuente debajo de cada figura y tabla.
- Mapas por sección (252) y, cuando ayude, por distrito o barrio. Misma paleta en todo el informe: azul PP para fortaleza del PP y paleta divergente para diferencias.
- Portada: título, «Documento interno – Confidencial», fecha y autor. Sin logotipos salvo que el usuario deje uno en `config/`.
- `informe/capitulos/NN_nombre.md` es el documento que se entrega al PP de Valladolid: nunca debe mencionar el flujo de trabajo interno (notebooks, agentes como `analista`, `contrastador`, `fiscalizador`, `infoelectoral`, `resultadosCYL`, ni la skill `humanizer-es`) ni recomendar al lector que pida algo a un agente. Cualquier recomendación de ese tipo (p. ej. contrastar un dato con el agente `fiscalizador`) se anota en `ParaTi/notas_internas.md`, no en el capítulo.

## Qué no hacer

- No usar `pip` ni `python` sin `uv run`. No instalar nada sin permiso.
- No usar Git fuera de lo necesario para el despliegue del dashboard en Streamlit Community
  Cloud (ver "Reglas de entorno").
- No escribir en `Datos/` ni en `Mapas/` (salvo las descargas autorizadas en `Datos/ine/` y `Mapas/barrios/`).
- No inventar cifras. No agrupar partidos fuera de `config/partidos.csv`.
- No dar una predicción puntual de concejales.
- No interpretar correlaciones entre secciones como conducta individual.
- No analizar municipios distintos de Valladolid.
- No pasar al capítulo siguiente sin APTO del contrastador y visto bueno del usuario.
- Fuera de esta versión: transferencias de voto entre partidos.
