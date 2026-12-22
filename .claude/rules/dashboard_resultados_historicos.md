---
paths:
  - "dashboard/app_pages/resultados_historicos.py"
---
# Dashboard — página Resultados históricos

**Icono:** `:material/bar_chart:`. **Help:** "Evolución del PP y de los demás bloques en las
cinco elecciones recientes, y su fuerza por sección, distrito y barrio."

**Fuente de datos:** `resultados/cap05_ciudad.csv`, `cap05_distrito.csv`, `cap05_barrio.csv`,
`cap06_pp_seccion.csv`, `cap06_ranking_secciones.csv`, `cap06_distrito.csv`, `cap06_barrio.csv`.

**Contenido:**

1. Gráfico de evolución por bloque (PP, PSOE, Vox, izquierda_alternativa) a través de las cinco
   elecciones (`cap05_ciudad.csv`, filtrando `nivel == "bloque"`), con `st.echarts_chart` tipo
   líneas, `dataset.source` con el DataFrame ya pivotado (una columna por bloque). Colores fijos
   por bloque (ver tema en `dashboard_general.md`), no el ciclo de color por defecto.
2. `st.segmented_control` para elegir el nivel de agregación de la segunda parte: Ciudad /
   Distrito / Barrio (controla qué tabla y mapa se muestran debajo).
3. Mapa `st.pydeck_chart` de "fortaleza del PP" en el 29N por sección (`cap06_pp_seccion.csv`,
   columna `pct_pp_electores_generales_2026`), con la tipología de 4 categorías
   (`tipologia`: Bastión / zona de crecimiento / zona débil / feudo en retroceso) como filtro
   adicional (`st.pills`, selección múltiple).
4. Tabla de ranking (`cap06_ranking_secciones.csv`): las mejores y peores secciones, con
   `st.tabs(["Mejores", "Peores"])` en vez de una tabla larga única.
5. Nota de falacia ecológica, visible sin scroll largo.

**Nunca** mezclar aquí los datos del 29N tratados como "participación" (eso va en la página
Participación y voto): esta página es resultados electorales de bloques/partidos, no abstención.
