---
paths:
  - "notebooks/08_*.ipynb"
  - "informe/capitulos/08_*.md"
---
# Cap. 08 — La participación del 29N por sección

**Objetivo:** estudiar la participación en las últimas generales (29N 2026) por sección, compararla con las demás elecciones y relacionarla con el voto.

**Pasos:**
1. 29N con sus **256 secciones** (tablas) y armonizado a 252 (mapas y comparaciones): participación, distribución (histograma y diagrama de caja por distrito), secciones extremas.
2. Comparación sección a sección con generales 2023, municipales 2023, autonómicas 2022 y 2026: diferencia en puntos. Destacar las secciones que más se **desmovilizan en municipales** respecto al 29N.
3. Relación participación–voto:
   - dispersión y correlación (Pearson y Spearman, ponderadas por electores) entre participación y % de PP, PSOE, Vox e izquierda alternativa en el 29N;
   - variación de participación frente a variación del % del PP (municipales 2023 → 29N y generales 2023 → 29N);
   - regresión simple con intervalo de confianza; no sacar conclusiones causales.
4. Lectura por distrito y por barrio.
5. Aviso de **falacia ecológica** junto a cada resultado de correlación.

**Salidas:** `resultados/cap08_participacion_29n.csv`, mapas de participación 29N y de diferencia 29N − municipales 2023, gráficos de dispersión.

**Informe para el PP:** si al PP le favorece o no una participación alta según la sección, y dónde está la mayor bolsa de votantes de generales que no vota en municipales; «Claves para la campaña».
