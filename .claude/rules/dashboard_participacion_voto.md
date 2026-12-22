---
paths:
  - "dashboard/app_pages/participacion_voto.py"
---
# Dashboard — página Participación y voto dual

**Icono:** `:material/how_to_vote:`. **Help:** "Abstención y participación del 29N por sección,
y el voto dual: electores que votan al PP en generales pero no en municipales."

**Fuente de datos:** `resultados/cap07_participacion_seccion.csv`, `cap07_distrito.csv`,
`cap07_barrio.csv`, `cap08_participacion_29n.csv` (o la versión `_256` si hace falta cruzar con
el capítulo 12), `cap09_voto_dual.csv`, `cap09_ranking_secciones.csv`, `cap09_resumen_ciudad.csv`.

**Contenido**, en dos bloques separados por `st.tabs(["Participación", "Voto dual"])` (evita una
página larguísima, mejor en móvil):

**Tab "Participación":**
1. KPI: participación del 29N en la ciudad, diferencia frente a municipales de 2023 (en puntos).
2. Mapa `st.pydeck_chart` de participación del 29N por sección (`cap08_participacion_29n.csv`),
   con alternancia (`st.segmented_control`) entre "participación absoluta" y "diferencia frente a
   municipales de 2023".
3. Tabla de distritos y barrios con mayor caída de participación 29N→municipales
   (`cap07_distrito.csv` / `cap07_barrio.csv`).

**Tab "Voto dual":**
1. KPI: indicador de voto dual del PP para la ciudad (`cap09_resumen_ciudad.csv`).
2. Mapa de `indicador_voto_dual_pp` por sección (`cap09_voto_dual.csv`).
3. Tabla de las secciones con mayor voto dual a recuperar (`cap09_ranking_secciones.csv`).

**Siempre presente** (fuera de los tabs, para que no se pierda): nota de falacia ecológica y
recordatorio de que el 29N es escrutinio **provisional**.
