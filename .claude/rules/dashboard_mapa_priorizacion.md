---
paths:
  - "dashboard/app_pages/mapa_priorizacion.py"
---
# Dashboard — página Mapa de priorización

**Icono:** `:material/map:`. **Help:** "Mapa interactivo de las 256 secciones por nivel de
prioridad de campaña, con filtros por distrito, barrio y núcleo duro."

**Fuente de datos:** `resultados/cap12_priorizacion.csv` (256 secciones), `cap12_nucleo_duro.csv`,
`cap12_resumen_distrito.csv`, `cap12_resumen_barrio.csv`, más la cartografía vía
`lib.datos.cargar_secciones_256()` (ver `dashboard_general.md`).

**Es la página central del dashboard** (el "resultado final" del informe): dedícale el mayor
cuidado de interactividad.

**Contenido:**

1. Barra de filtros bajo el título (`st.container(horizontal=True)`, se apila en móvil):
   - `st.segmented_control` para el nivel ("Todas", "Alta", "Media", "Mantenimiento").
   - `st.selectbox` para distrito (incluye "Todos").
   - `st.toggle` "Solo núcleo duro" (filtra a las 75 secciones de `cap12_nucleo_duro.csv`).
   - Todos los filtros con `bind="query-params"` para que una vista se pueda compartir por URL.
2. Mapa `st.pydeck_chart` con un `GeoJsonLayer` sobre las secciones filtradas, coloreado por
   `nivel` (alta/media/mantenimiento) con la misma paleta que el informe (ver
   `dashboard_general.md` → tema), `width="stretch"`, tooltip por sección con: nombre de barrio,
   distrito, electores, índice, nivel y motivo principal. Vista inicial centrada en Valladolid
   (no hace falta geocodificar, el centro se calcula del propio GeoDataFrame).
3. Debajo del mapa, fila de KPI con el resumen de la selección actual (número de secciones,
   electores totales, electores en el filtro aplicado).
4. Tabla (`st.dataframe`) de las secciones filtradas, ordenada por índice descendente, con las
   columnas visibles: sección, barrio, distrito, electores, índice, nivel, motivo principal (el
   resto de columnas técnicas del CSV no se muestran, se puede añadir un `st.expander` "Ver todas
   las columnas" para quien lo necesite).
5. Un `st.tabs` o `st.expander` aparte con las tablas de resumen por distrito y por barrio
   (`cap12_resumen_distrito.csv`, `cap12_resumen_barrio.csv`), no mezcladas con la tabla de
   secciones para no sobrecargar la pantalla en móvil.
6. Nota de advertencia permanente (no condicionada a ningún filtro): recordatorio de la
   **falacia ecológica** (igual texto que en el informe), visible sin necesidad de scroll largo.

**Nunca:** cambiar ningún valor de índice o nivel aquí; es una vista, no un recalculador. Si se
quiere ajustar pesos o umbrales, eso se hace en el capítulo 12 del informe, no en el dashboard.
