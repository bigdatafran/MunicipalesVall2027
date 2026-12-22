---
paths:
  - "notebooks/01_*.ipynb"
  - "informe/capitulos/01_*.md"
  - "src/vall2027/carga.py"
---
# Cap. 01 — Datos y calidad

**Objetivo:** cargar las 5 elecciones en un esquema común y demostrar que cuadran.

**Pasos:**
1. En `src/vall2027/carga.py`, una función por formato (Infoelectoral, Junta CyL, Excel 29N) que devuelva un formato **largo por mesa**: `eleccion, distrito, seccion, secc_id, mesa, electores, votantes, nulos, blancos, validos, candidaturas, siglas, votos`.
2. Electores: generales 2023 → `censo_escrutinio`; municipales 2023 → verificar si `censo_cera` es el censo de escrutinio (compara con `censo_ine` y con votantes) y documentar la decisión; autonómicas → `Censo`; 29N → `Censo Total`. Anotar las diferencias entre `Censo` y `Censo Total` del 29N.
3. 29N: leer la hoja `Mesas` con `xlrd`; partir `Mesa` (`D-SSS-M`); comprobar que todas las filas son `Codmun = 186`.
4. Siglas del 29N: proponer al usuario el `partido_armonizado` y el `bloque` de cada una (p. ej. FA = Frente Amplio → izquierda_alternativa; PODEMOS → izquierda_alternativa; SALF → otros) y **añadirlas a `config/partidos.csv` solo cuando las confirme**.
5. Agregación mesa → sección y totales de ciudad por elección (electores, votantes, participación, nulos, blancos, votos por partido y bloque).
6. Validaciones de `CLAUDE.md` y tabla de incidencias (mesas con participación anómala, >95 % o <30 %, o con nulos >5 %).
7. Marcar las secciones donde el censo municipal supere al de generales en más de `umbral_diferencia_censo`.

**Salidas:** `resultados/cap01_mesa_largo.csv`, `cap01_seccion_largo.csv`, `cap01_totales_ciudad.csv`, `cap01_incidencias.csv`, `cap01_cifras_clave.csv`.

**Informe para el PP:** breve: qué datos se han usado, que todo cuadra y las limitaciones (29N provisional, cambios de seccionado). Recomendar al usuario que pase al agente `fiscalizador` los totales del 29N con una URL de su elección.
