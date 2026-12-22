---
paths:
  - "dashboard/app_pages/perfil_competencia.py"
---
# Dashboard — página Perfil y competencia

**Icono:** `:material/groups:`. **Help:** "Competencia PP–Vox y PP–PSOE por sección, y los
cuatro perfiles de sección según renta, edad y voto."

**Fuente de datos:** `resultados/cap10_competencia.csv`, `cap10_ranking_crecimiento_vox.csv`,
`cap11_perfil.csv`, `cap11_clusters.csv`.

**Contenido**, con `st.tabs(["Competencia PP-Vox-PSOE", "Perfil de las secciones"])`:

**Tab "Competencia":**
1. Mapa de `tipologia_competencia` por sección (categorías: Dominio PP, Disputa PP-PSOE,
   Presión Vox, Zona PSOE), colores fijos por categoría.
2. `st.selectbox` para elegir el eje de dispersión (PP vs Vox, o Vox vs abstención) y un
   `st.echarts_chart` de dispersión (scatter) por sección.
3. Tabla de las secciones con mayor crecimiento de Vox (`cap10_ranking_crecimiento_vox.csv`).

**Tab "Perfil":**
1. Mapa de los 4 clusters de perfil por sección (`cap11_perfil.csv`, columna `nombre_cluster`),
   colores fijos por cluster.
2. Tarjetas (`st.container(horizontal=True)`, una por cluster) con las medias de
   `cap11_clusters.csv`: renta, edad media, % 65+, % extranjera, % PP, nº de secciones.
3. `st.selectbox` para elegir la variable del eje X de un scatter renta/edad vs % PP
   (`cap11_perfil.csv`), con `perfil_favorable` como color.

**Siempre presente:** nota de falacia ecológica.
