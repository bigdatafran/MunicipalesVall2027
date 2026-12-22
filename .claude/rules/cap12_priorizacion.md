---
paths:
  - "notebooks/12_*.ipynb"
  - "informe/capitulos/12_*.md"
---
# Cap. 12 — Índice de priorización de secciones

**Objetivo:** lista ordenada de secciones para la campaña. Es el resultado principal del informe.

**Componentes** (normalizados 0–1 con mín.–máx.; pesos en `config/parametros.toml` → `[priorizacion]`):
- `margen_crecimiento` (cap. 06): 30 %
- `abstencion_afin` (cap. 07): 30 %
- `voto_dual` (cap. 09): 25 %
- `perfil_favorable` (cap. 11): 15 %

Índice = suma ponderada × peso por electores (si `ponderar_por_electores`). Niveles: **alta**, **media** y **mantenimiento**, según `corte_alta` y `corte_media`.

**Pasos:**
1. Calcular con las **256 secciones del 29N** (las 4 nuevas heredan los indicadores históricos de su sección de origen, con nota).
2. Análisis de sensibilidad: recalcular con cada peso ±10 puntos y contar cuántas secciones cambian de nivel. Las secciones que salen «alta» en todas las variantes son el **núcleo duro**.
3. Marcar para revisión las secciones «infrarrendidas» del cap. 11 que el índice deja en «mantenimiento». No cambian de nivel automáticamente.
4. Resumen por distrito y por barrio: electores en secciones de prioridad alta.

**Salidas:** `resultados/cap12_priorizacion.csv` (secc_id, distrito, barrio, electores, componentes, índice, nivel, motivo principal, marca de revisión), mapa de niveles, tabla de las 30 primeras.

**Informe para el PP:** el mapa y la lista, con el **motivo** de cada sección prioritaria en una frase («mucho votante de generales que no vota en municipales», etc.); «Claves para la campaña». Tabla completa en el anexo.
