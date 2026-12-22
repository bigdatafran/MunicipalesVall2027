---
paths:
  - "dashboard/app_pages/escenarios_2027.py"
---
# Dashboard — página Escenarios 2027

**Icono:** `:material/poll:`. **Help:** "Tres escenarios de reparto de los 29 concejales:
nunca una predicción, solo ejercicios de cálculo bajo distintos supuestos."

**Fuente de datos:** `resultados/cap13_escenarios.csv`, `cap13_sensibilidad_pp.csv`,
`cap13_sensibilidad_barrera.csv`, `cap13_rejilla_pct_pp.csv`.

**Encabezado obligatorio, visible sin scroll:** etiqueta grande "Escenario, no pronóstico" (la
misma literal que usa el informe) antes de cualquier cifra, con `st.warning` o similar, no un
simple `st.caption` que pase desapercibido.

**Contenido:**

1. `st.segmented_control` o `st.tabs` para elegir el escenario (A: municipales 2023 con 29
   concejales; B: 29N trasladado a lo municipal; C: autonómicas 2026 trasladadas a lo municipal).
2. Para el escenario elegido: gráfico de barras de concejales por candidatura
   (`st.echarts_chart`, barras horizontales si hay 4 candidaturas, para que quepan en móvil) y
   una tabla con concejales, votos y porcentaje.
3. Sección "Sensibilidad" (`st.expander`, cerrado por defecto para no saturar la primera
   pantalla): gráfico de la rejilla de % del PP (`cap13_rejilla_pct_pp.csv`) marcando el punto de
   mayoría absoluta, y las cifras de votos necesarios para +1/-1 concejal y para mayoría absoluta
   (`cap13_sensibilidad_pp.csv`).
4. Nota siempre visible: ningún escenario da mayoría absoluta al PP (15 de 29) en los datos
   actuales — como hecho verificado del capítulo 13, no como opinión.

**Nunca:** una tabla o metric que combine los tres escenarios en un solo número de "concejales
esperados", ni ninguna forma de presentar esto como una predicción puntual.
