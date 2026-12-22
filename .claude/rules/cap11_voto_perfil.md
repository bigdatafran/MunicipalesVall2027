---
paths:
  - "notebooks/11_*.ipynb"
  - "informe/capitulos/11_*.md"
---
# Cap. 11 — Voto y perfil de las secciones

**Objetivo:** relacionar el voto con la renta, la edad y la nacionalidad, y crear una tipología de secciones.

**Entradas:** caps. 02 (fichero largo de secciones, para ponderar por electores), 03, 04, 06, 07, 08 y 09.

**Pasos:**
1. Correlaciones ponderadas (% PP, % Vox, % PSOE, participación) con renta por persona, edad media, % 65+, % extranjeros y peso de las pensiones.
2. Regresión lineal del % PP (29N y municipales 2023) sobre esas covariables (scikit-learn; mostrar coeficientes estandarizados y R²). Residuos: secciones donde el PP rinde **por debajo** de lo esperado por su perfil = «infrarrendidas».
3. Clustering (k-means sobre variables estandarizadas, k elegido con silueta entre 4 y 7, semilla fija de `parametros.toml`): tipología de secciones con nombre descriptivo por grupo.
4. Indicador `perfil_favorable` (0–1) para el cap. 12: probabilidad de pertenecer a grupos donde el PP rinde por encima de la media, o residuo negativo de la regresión (decidir y documentar).
5. Aviso de falacia ecológica destacado.

**Salidas:** `resultados/cap11_perfil.csv`, mapa de tipología, gráficos de dispersión renta–voto y edad–voto.

**Informe para el PP:** qué tipo de barrios votan más al PP y dónde rinde por debajo de su potencial; «Claves para la campaña».
