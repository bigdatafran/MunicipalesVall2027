---
paths:
  - "notebooks/04_*.ipynb"
  - "informe/capitulos/04_*.md"
---
# Cap. 04 — Renta por sección

**Objetivo:** describir el nivel y la distribución de la renta por sección.

**Datos:** INE, Atlas de Distribución de Renta de los Hogares (ADRH), último año **2024** (publicado el 19-10-2026), serie 2015–2024. Tablas por sección de Valladolid: renta neta media por persona y por hogar, renta por unidad de consumo, fuentes de ingreso (salario, pensiones, prestaciones por desempleo, otras prestaciones, otros ingresos), índice de Gini y distribución P80/P20. **Descarga con permiso** a `Datos/ine/`.

**Pasos:**
1. Filtrar Valladolid y armonizar secciones con `config/equivalencias_secciones.csv` si hace falta.
2. Indicadores 2024 por sección, distrito y barrio (para distrito y barrio: media ponderada por población, nunca media simple).
3. Evolución 2015–2024 (o la serie disponible): crecimiento de la renta por sección y cambio de posición relativa.
4. Clasificar las secciones en quintiles de renta por persona (`quintil_renta`), que usarán los caps. 11 y 12.
5. Peso de las pensiones en la renta (indicador de secciones envejecidas).

**Salidas:** `resultados/cap04_renta_seccion.csv` (una fila por `secc_id`), mapas de renta por persona, Gini y peso de las pensiones, gráfico de evolución por distrito.

**Informe para el PP:** mapa de la renta en la ciudad, contrastes entre distritos y barrios, secciones que mejoran o empeoran; «Claves para la campaña».
