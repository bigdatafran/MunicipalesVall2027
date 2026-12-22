---
paths:
  - "notebooks/03_*.ipynb"
  - "informe/capitulos/03_*.md"
---
# Cap. 03 — Población por sección

**Objetivo:** describir quién vive en cada sección y cómo ha cambiado.

**Datos:** INE, Censo anual de población / Estadística continua de población por sección censal (último año publicado; comprobar en ine.es) y los indicadores demográficos del ADRH (edad media, % de menores de 18, % de 65 y más, tamaño medio del hogar, % de población española/extranjera), serie desde 2015. **Descarga con permiso** a `Datos/ine/` y anotar fuentes en `Datos/ine/FUENTES.md`.

**Pasos:**
1. Filtrar Valladolid (CUSEC empieza por `47186`). Comprobar que las secciones casan con las 252; si el INE usa otro año de seccionado, usar `config/equivalencias_secciones.csv`.
2. Indicadores por sección: población total, por sexo, grupos de edad (0–17, 18–34, 35–49, 50–64, 65+), edad media, % extranjeros (y comunitarios si lo hay, que votan en municipales), tamaño del hogar.
3. Evolución: variación de población y de envejecimiento en el periodo disponible.
4. Agregados por distrito y barrio.
5. Comparar población de 18 y más con el censo electoral (cap. 01) para detectar secciones con mucho extranjero no comunitario.

**Salidas:** `resultados/cap03_poblacion_seccion.csv` (una fila por `secc_id`, que usarán los caps. 11 y 12), mapas de edad media, % 65+ y % extranjeros, pirámide de la ciudad.

**Informe para el PP:** retrato demográfico de la ciudad y de los distritos; secciones que más crecen o envejecen; «Claves para la campaña» sobre a qué públicos dirigirse por zonas.
