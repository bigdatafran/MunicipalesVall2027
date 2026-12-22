---
paths:
  - "dashboard/app_pages/conclusiones.py"
---
# Dashboard — página Conclusiones

**Icono:** `:material/fact_check:`. **Help:** "Recomendaciones por distrito y por barrio, y los
riesgos y limitaciones metodológicas del informe."

**Fuente de datos:** `resultados/cap14_cifras_clave.csv` y el texto de
`informe/capitulos/14_conclusiones.md` (secciones 14.2 "Recomendaciones por distrito y por
barrio" y 14.3 "Riesgos y limitaciones") — estas dos secciones son prosa, no tablas, así que esta
página muestra ese texto ya aprobado tal cual (leído del propio `.md`, no reescrito a mano en el
código de la página, para que nunca se desincronice del informe), con `st.markdown`.

**Contenido:**

1. `st.selectbox` o `st.pills` para elegir distrito/zona (10-11, 1-2-5-9, 4, 6-8, 12) y mostrar
   solo ese bloque de recomendaciones (parsear las secciones `###`/`####` por distrito dentro de
   "Recomendaciones por distrito y por barrio" y mostrar únicamente la elegida, para no volcar
   todo el texto de golpe en una pantalla de móvil).
2. Un `st.expander` "Ver todas las zonas" para quien quiera leerlo seguido.
3. Sección "Riesgos y limitaciones": las 6 obligatorias (29N provisional, armonización de
   secciones, barrios aproximados, falacia ecológica, escenarios no son pronóstico, años de
   referencia INE distintos), mostradas siempre completas y sin selector (son pocas y es
   importante que nadie se las salte).

**Nunca:** reescribir o resumir con otras palabras lo que ya dice el capítulo 14 aprobado; esta
página es una forma de leerlo más cómoda en el móvil, no una reinterpretación.
