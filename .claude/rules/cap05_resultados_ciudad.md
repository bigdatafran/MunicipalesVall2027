---
paths:
  - "notebooks/05_*.ipynb"
  - "informe/capitulos/05_*.md"
---
# Cap. 05 — Resultados históricos de ciudad

**Objetivo:** situar al PP en la ciudad en las 5 elecciones disponibles.

**Pasos:**
1. Por elección (orden cronológico: autonómicas 2022, municipales 2023, generales 2023, autonómicas 2026, generales 29N 2026): electores, participación, votos y % sobre válidos de cada partido armonizado y de cada bloque.
2. Municipales 2023: reparto real de 27 concejales con D'Hondt (`src/vall2027/dhondt.py`, con barrera parametrizable: el 5 % de los votos válidos, art. 180.1 LOREG) y comprobación de que reproduce el resultado oficial; si no cuadra, para y avisa.
3. Diferencia del PP entre tipos de elección (municipal, autonómica y general) a nivel de ciudad.
4. Resultados por distrito y por barrio de cada elección.
5. Apartado «¿Qué pasa si...?» (al final del capítulo, antes de «Claves para la campaña»): reparto D'Hondt hipotético de las municipales de 2023 bajo tres recuentos de voto alternativos, dejando el resto de candidaturas igual en cada caso: (a) PP y Vox con sus votos sumados en una sola candidatura; (b) PSOE y Valladolid Toma la Palabra con sus votos sumados; (c) las dos uniones a la vez. Es un ejercicio sobre una elección ya celebrada (2023), no un escenario ni una proyección de 2027 (eso es el capítulo 13): el texto debe dejarlo explícito para no confundirlo.

**Salidas:** `resultados/cap05_ciudad.csv`, `cap05_distrito.csv`, `cap05_barrio.csv`, `cap05_dhondt_municipales_2023.csv`, `cap05_dhondt_escenarios_hipoteticos.csv`; gráficos de barras y de evolución por bloques.

**Informe para el PP:** evolución del PP y de sus rivales, comparación entre tipos de elección, lectura por distrito, y el apartado «¿Qué pasa si...?» con los tres escenarios hipotéticos sobre 2023; «Claves para la campaña».
