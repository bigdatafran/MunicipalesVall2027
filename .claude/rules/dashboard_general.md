---
paths:
  - "dashboard/streamlit_app.py"
  - "dashboard/lib/*.py"
  - "dashboard/.streamlit/config.toml"
  - "dashboard/requirements.txt"
---
# Dashboard Streamlit — arquitectura general

**Qué es:** una presentación interactiva del informe (`informe/informe_PP.pdf`) para que varias
personas del PP la consulten por su cuenta, en Streamlit Community Cloud. No sustituye al
informe ni recalcula nada: solo lee los CSV ya aprobados de `resultados/`. No sigue el ciclo
analista/contrastador del informe porque no genera ningún dato nuevo, solo lo visualiza.

**No toca:** `notebooks/`, `informe/` (solo lectura del capítulo 14, en la página Conclusiones),
`resultados/` (solo lectura), `Datos/`, `Mapas/` (solo lectura, y solo una vez, para generar
`dashboard/data/secciones_valladolid_252.gpkg`). Vive entero en `dashboard/`: no depende en
tiempo de ejecución de ningún fichero fuera de esa carpeta salvo `resultados/*.csv` e
`informe/capitulos/14_conclusiones.md`.

**Cartografía autocontenida (`dashboard/data/secciones_valladolid_252.gpkg`):** el shapefile
oficial del INE (`Mapas/secciones/seccionado_2026/SECC_CE_20260101.shp`) pesa ~110 MB porque
cubre toda España, y GitHub rechaza cualquier fichero de más de 100 MB sin Git LFS — además de
ser un desperdicio leerlo entero (con `where=`) en cada arranque de la app solo para quedarse con
252 secciones. Por eso el dashboard no lee ese shapefile en tiempo de ejecución: usa una copia ya
filtrada a Valladolid, generada una sola vez con la misma función aprobada del capítulo 02
(`src.vall2027.mapas.cargar_secciones()`) y guardada como GeoPackage (~380 KB) dentro de
`dashboard/data/`. Esta copia solo hay que regenerarla si cambia el seccionado oficial (por
ejemplo, el año que viene publique el INE uno nuevo):
```python
from pathlib import Path
from vall2027 import mapas  # con src/ en sys.path, como en los notebooks

gdf = mapas.cargar_secciones(Path("Mapas/secciones/seccionado_2026/SECC_CE_20260101.shp"))
gdf.to_file("dashboard/data/secciones_valladolid_252.gpkg", driver="GPKG")
```
`dashboard/lib/datos.py::cargar_secciones_256()` lee ese GeoPackage con `geopandas.read_file()`
directamente (ya trae la columna `secc_id` y el CRS EPSG:25830 correctos), sin importar
`vall2027.mapas` ni tocar `sys.path`. Consecuencia práctica: el dashboard **no depende de `src/`
en tiempo de ejecución**, así que no hace falta subirlo al repositorio de despliegue (ver
`CLAUDE.md` → "Git solo para el despliegue del dashboard").

## Estructura

```
dashboard/
├── streamlit_app.py       # Entrada: gate de login + st.navigation
├── app_pages/              # Una página por fichero, ver su propia regla en .claude/rules/
├── lib/
│   ├── auth.py              # Login con SQLite + bcrypt, sembrado desde st.secrets
│   └── datos.py              # Carga cacheada de resultados/*.csv y cartografía
├── .streamlit/
│   ├── config.toml          # Tema (azul PP)
│   └── secrets.toml          # Gitignored. En Cloud, panel de Secrets de la app
└── requirements.txt         # Para que Community Cloud instale dependencias
```

## Responsive / uso en móvil

Requisito explícito del usuario: la app tiene que verse y usarse bien en el teléfono, no solo en
escritorio. Reglas que sigue cada página:

- Navegación en `st.sidebar` (se colapsa sola en una pestaña de hamburguesa en pantallas
  estrechas; no usar `position="top"`, que en móvil se amontona peor con 7 páginas).
- Filas de KPI con `st.container(horizontal=True)` (envuelve y apila en columna en pantallas
  estrechas), nunca `st.columns(N)` fijo para más de 2-3 elementos si el contenido debe seguir
  siendo legible en una pantalla de móvil.
- Máximo 2 columnas fijas (`st.columns(2)`) cuando de verdad haga falta una comparación lado a
  lado; con 3 o más, usar `st.container(horizontal=True)` o apilar verticalmente.
- Tablas (`st.dataframe`) con `height` moderada y las columnas imprescindibles visibles primero
  (las demás se pueden ver haciendo scroll horizontal, pero la pantalla no debe depender de ver
  todas a la vez).
- Mapas (`st.pydeck_chart`) a ancho de contenedor (`width="stretch"`), sin fijar un `width` en
  píxeles que no quepa en una pantalla de móvil. Altura fija `height=640` (más alta que el valor
  por defecto de Streamlit, 500, para aprovechar el ancho ganado con `layout="wide"`); en móvil
  esto solo implica algo más de scroll vertical, igual que con las tablas.
- `st.set_page_config(layout="wide")` **sí se usa** (ver más abajo): en pantallas estrechas no
  cambia nada, porque el límite de ancho de `"centered"` solo se nota en monitores grandes; el
  contenido sigue reorganizándose igual porque las filas usan `st.container(horizontal=True)` y
  columnas, no un ancho fijo en píxeles.

## Login y navegación (`streamlit_app.py`)

0. `st.set_page_config(..., layout="wide", initial_sidebar_state="expanded")`: `layout="wide"`
   para aprovechar todo el ancho disponible en monitores grandes (antes se quedaba centrado en
   ~730 px, con mucho blanco a los lados); `initial_sidebar_state="expanded"` para que el menú
   lateral se vea abierto nada más cargar.
1. Si `st.session_state.autenticado` no es `True`, muestra el formulario de usuario/contraseña
   (`lib.auth.formulario_login()`) y para la ejecución con `st.stop()`. Nada del resto del script
   se ejecuta para un usuario no identificado.
2. Una vez autenticado, define el menú con `st.navigation` en modo sidebar (8 páginas, demasiadas
   para navegación superior): agrupadas en dos secciones, `""` (sin título) con "Home" (la
   portada, igual que la primera página del PDF — ver `dashboard_home.md`) y "Resumen ejecutivo",
   y "Informe completo" con el resto en el mismo orden que los capítulos del informe (12, 05-06,
   07-09, 10-11, 13, 14).
3. Icono Material por página (ver tabla en cada regla de página) y `help` descriptivo (tooltip).
4. Un botón "Cerrar sesión" en la barra lateral, debajo del menú, que limpia
   `st.session_state.autenticado` y hace `st.rerun()`.
5. El título de cada página lo pone la propia página (no hay título global en el entry point),
   porque cada una tiene su propio icono y contexto.

## Carga de datos (`lib/datos.py`)

- Todas las funciones de carga usan `@st.cache_data` (los CSV no cambian en caliente; si se
  regenera el informe, basta reiniciar la app o pulsar "Clear cache" del menú de Streamlit).
- Cada función carga un CSV de `resultados/` con `pd.read_csv(ruta, sep=";")`, devuelve el
  DataFrame con sus columnas originales (no se renombra nada aquí: cada página pide lo que
  necesita y lo etiqueta ella misma al mostrarlo).
- Una función `cargar_secciones_256()` hace lo mismo que el capítulo 12: carga las 252 secciones
  oficiales con `src.vall2027.mapas.cargar_secciones()` y añade las 4 secciones nuevas del 29N
  duplicando la geometría de su `secc_id_origen` (según `cap12_priorizacion.csv`), para poder
  pintar un mapa de 256 secciones con `st.pydeck_chart` (un `GeoJsonLayer`).
- Las rutas de los ficheros se resuelven relativas a la raíz del proyecto
  (`Path(__file__).resolve().parents[2]`), no al directorio de trabajo, para que la app funcione
  igual en local y en Community Cloud.

## Tema (`"dashboard/.streamlit/config.toml"`)

Paleta basada en el azul PP ya usado en los mapas del informe (ver `src/vall2027/mapas.py` y los
mapas de `informe/figuras/`), con `primaryColor` azul PP y `chartCategoricalColors` reutilizando
los mismos colores de bloque que el informe (PP azul, PSOE rojo, Vox verde, izquierda_alternativa
morado) para que los gráficos del dashboard se vean coherentes con las figuras del PDF.

## Despliegue en Streamlit Community Cloud

1. Repo de GitHub **privado** (los datos, aunque agregados por sección y no personales, son
   información interna del PP).
2. `requirements.txt` en la raíz del repo (o se apunta `dashboard/requirements.txt` como main file
   path al crear la app en Cloud).
3. Punto de entrada: `dashboard/streamlit_app.py`.
4. Secrets de la app (panel web de Community Cloud, no en el repo): ver `dashboard_auth.md` para
   el formato exacto de `[usuarios]` que siembra la base de datos.
5. Para añadir o quitar un usuario: editar los Secrets de la app en el panel de Community Cloud y
   reiniciar la app (el sembrado se repite en cada arranque, ver `dashboard_auth.md`).
