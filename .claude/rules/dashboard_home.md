---
paths:
  - dashboard/app_pages/home.py
  - dashboard/streamlit_app.py
---

# Dashboard — página Home (portada)

**Icono:** `:material/home:`. **Help:** "Portada de la aplicación: título, ámbito y convocatoria
del informe, igual que la primera página del PDF."

Es el primer elemento del menú (antes de "Resumen ejecutivo"). Reproduce el contenido de la
primera página de `informe/informe_PP.pdf` (la portada externa), no el resumen ejecutivo del
capítulo 14: son páginas distintas.

**Fuente de la imagen:** `dashboard/assets/ayuntamiento.jpg` (foto de la Casa Consistorial de
Valladolid, Plaza Mayor, la misma que usa la portada del PDF; copiada ahí desde
`ayuntamiento.jpg` en la raíz del proyecto). Se resuelve con
`Path(__file__).resolve().parents[1] / "assets" / "ayuntamiento.jpg"`, relativa al propio
`dashboard/`, no a la raíz del proyecto: así la imagen viaja con el resto de la app y no depende
de qué repositorio o carpeta se despliegue en Streamlit Community Cloud.

**Contenido, de arriba abajo:**

1. `st.title("Elecciones locales 2027. Ayuntamiento de Valladolid", icon=":material/home:")` y un
   `st.caption` con la línea descriptiva de la portada ("Comportamiento electoral de los
   habitantes del municipio de Valladolid. Oportunidades a tener en cuenta por parte del PP en
   los comicios locales de 2027").
2. `st.image` con `ayuntamiento.jpg`, `width="stretch"` (ancho de contenedor, no un tamaño fijo en
   píxeles, para que se vea bien en móvil) y el pie "Casa Consistorial de Valladolid · Plaza
   Mayor".
3. Un recuadro (`st.container(border=True)`) con el ámbito territorial (término municipal de
   Valladolid, 29 concejales) y la convocatoria (elecciones locales de mayo de 2027), igual que
   la portada del PDF.
4. "Documento interno – Confidencial" y el nombre del autor (Francisco Rodríguez Redondo), como
   en la portada.
5. Al final, un `st.page_link` a cada una de las demás páginas (incluida "Resumen ejecutivo"), a
   modo de índice visual — igual que hace la página "Resumen ejecutivo" con las suyas.

**Nunca** repetir aquí las cifras clave ni las recomendaciones del capítulo 14: eso vive en
"Resumen ejecutivo" (`inicio.py`), la segunda página del menú. Esta página es solo la portada.
