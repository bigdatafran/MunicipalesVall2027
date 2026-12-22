---
paths:
  - "notebooks/13_*.ipynb"
  - "informe/capitulos/13_*.md"
  - "src/vall2027/dhondt.py"
---
# Cap. 13 — Escenarios 2027

**Objetivo:** mostrar cómo se repartirían 29 concejales en distintos supuestos. **Escenarios, no pronóstico.**

**Reglas:** D'Hondt (`src/vall2027/dhondt.py`), 29 concejales, barrera del 5 % sobre válidos (blancos incluidos), mayoría absoluta 15. Tests del D'Hondt: reproduce las municipales 2023 con 27, empates y barrera.

**Escenarios:**
- **A.** Municipales 2023 repetidas con 29 concejales.
- **B.** 29N trasladado a municipales: a cada sección y bloque se le aplica el factor municipal/general de 2023 (cap. 09) sobre el % del 29N, se renormaliza y se usa la participación con la ratio municipales 2023 / generales 2023 de la sección.
- **C.** Autonómicas 2026 trasladadas a municipales con el factor municipales 2023 / autonómicas 2022.
- **D.** Sensibilidad: votos que le faltan o le sobran al PP para el concejal 15 y para su último concejal en A, B y C; efecto de que un partido supere o no el 5 %; tabla de concejales del PP según su % (rejilla de 0,5 puntos).

Los partidos municipales sin equivalente en generales (TLP) se tratan a nivel de bloque, con el supuesto explicado.

**Salidas:** `resultados/cap13_escenarios.csv`, gráfico de hemiciclo o barras por escenario, gráfico de sensibilidad.

**Informe para el PP:** cada escenario con su supuesto en una frase; el título de cada figura lleva «escenario, no pronóstico». Prohibido escribir «el PP obtendrá X concejales». «Claves para la campaña»: cuántos votos marcan la diferencia y dónde (enlazando con el cap. 12).
