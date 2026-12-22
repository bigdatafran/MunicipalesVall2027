---
paths:
  - "dashboard/app_pages/inicio.py"
---
# Dashboard — página Resumen ejecutivo

Fichero: `inicio.py`. Es la **segunda** página del menú, justo después de "Home" (la portada, ver
`dashboard_home.md`).

**Icono:** `:material/summarize:`. **Help:** "Cifras clave, mapa de prioridades y las siete
recomendaciones del capítulo 14."

**Fuente de datos:** `resultados/cap14_cifras_clave.csv` (consolidado de todos los capítulos) y
`resultados/cap12_priorizacion.csv` para el mapa.

**Contenido, de arriba abajo:**

1. Título "Resumen ejecutivo" con icono, y una línea `st.caption` con la fecha del informe y
   «Documento interno – Confidencial».
2. Fila de KPI (`st.container(horizontal=True)`, cada `st.metric(..., border=True)`): 29
   concejales 2027, mayoría absoluta 15, resultado PP en el 29N (43,8 %), núcleo duro de
   priorización (75 secciones / 83.047 electores).
3. Mapa de niveles de prioridad en miniatura (reutiliza el mismo loader y función de mapa que
   `mapa_priorizacion.py`, pero sin los filtros — solo una vista de un vistazo) con un enlace
   (`st.page_link`) a la página completa "Mapa de priorización" para profundizar.
4. Recuadro con las siete recomendaciones concretas del capítulo 14 (texto, no tabla — son
   frases, igual que en el informe), cada una con un pequeño `st.badge` o etiqueta de la sección
   de origen (p. ej. "10043 Parquesol").
5. Al final, un `st.page_link` o botón a cada una de las demás páginas, a modo de índice visual
   (especialmente útil en móvil, donde la barra lateral puede no ser lo primero que se vea).

**Nunca** repetir aquí el detalle completo de los demás capítulos: esta página es un resumen de
una pantalla, el detalle vive en sus páginas correspondientes.
