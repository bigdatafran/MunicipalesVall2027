---
paths:
  - "notebooks/02_*.ipynb"
  - "informe/capitulos/02_*.md"
  - "src/vall2027/armonizacion.py"
  - "src/vall2027/mapas.py"
  - "config/equivalencias_secciones.csv"
  - "config/seccion_barrio.csv"
---
# Cap. 02 — Cartografía, armonización, distritos y barrios

**Objetivo:** dejar un único marco territorial para todo el informe.

**Pasos:**
1. Leer el shapefile del INE filtrando `CUMUN = '47186'` (pyogrio, `where=`) con la función `cargar_secciones()` de `src/vall2027/mapas.py`, que usarán todos los capítulos. Comprobar 252 polígonos y EPSG:25830. No guardar copias de la geometría: se recarga del shapefile cada vez.
2. Cruzar secciones de cada elección con el shapefile (las diferencias conocidas están en `CLAUDE.md`).
3. **4 secciones nuevas del 29N** (04042, 11044, 11045, 11046): identificar su sección de origen. Orden de preferencia: (a) tabla de variaciones del seccionado del INE posterior a 1-1-2026 o cartografía del Ayuntamiento (descarga con permiso); (b) misma sección del distrito cuyo censo cae más entre autonómicas 2026 y el 29N, cuadrando electores. Presentar el resultado al usuario para que lo confirme.
4. **6 secciones de autonómicas 2022** (01007, 02009, 04023, 05007, 08016, 11013): repartirlas entre sus sucesoras con la tabla de variaciones del INE 2022→2026; si falta, por electores.
5. Escribir `config/equivalencias_secciones.csv` (`eleccion; secc_origen; secc_destino; peso; metodo; fuente`) y comprobar que conserva electores y votos. **El usuario revisa la tabla.**
6. **Distritos:** agregación exacta por `CDIS`.
7. **Barrios:** con permiso, descargar de valladolid.es (datos abiertos o portal GIS) la capa oficial de barrios o zonas estadísticas a `Mapas/barrios/`. Superponer: calcular primero el solapamiento de cada sección con todos los barrios y descartar el ruido de digitalización (<1 % de la superficie de la sección). **Regla de Extrarradio:** el barrio "Extrarradio" (código `00`) agrupa suelo rústico/periférico con una densidad de electores reales decenas de veces menor que el resto del municipio (confirmado con datos: ~40-63 electores/km² frente a ~3.500-20.000 en el resto), así que su superficie no es un proxy válido de dónde vive la población. Por eso, si Extrarradio comparte sección (por encima del 1 % de ruido) con al menos otro barrio, se excluye su fracción del cálculo y se renormalizan los demás barrios de esa sección para sumar 1,0 entre ellos, **antes** de aplicar el umbral de asignación; esto se hace tanto si la sección iba a quedar partida como si Extrarradio por sí solo superaba el umbral. Solo si Extrarradio es el único barrio relevante de la sección, esta se asigna entera a Extrarradio. Ya aplicado el criterio anterior: si ≥ `umbral_asignacion` (90 %) de la superficie (renormalizada) cae en un barrio, la sección se asigna entera a ese barrio; si no, se marca `partida = True` y se reparte por superficie entre los barrios urbanos restantes. Escribir `config/seccion_barrio.csv` (`secc_id; barrio; fraccion; partida`). Si resulta que todas casan exactamente, decirlo.
8. Funciones de mapa comunes en `src/vall2027/mapas.py` (coropletas por sección, distrito y barrio, con estilo homogéneo, fuente y norte).

**Salidas:** las dos tablas de `config/`, `resultados/cap02_secciones_partidas.csv`, mapa base de secciones, distritos y barrios en `informe/figuras/`.

**Informe para el PP:** mapa de distritos y barrios con nombres, explicación sencilla de qué es una sección censal y de que los barrios son una **agregación aproximada**, y una tabla de secciones partidas en el anexo.
