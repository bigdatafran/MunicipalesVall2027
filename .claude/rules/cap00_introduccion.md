---
paths:
  - "notebooks/00_*.ipynb"
  - "informe/capitulos/00_*.md"
---
# Cap. 00 — Introducción

**Objetivo:** presentar el informe, sus fuentes y el marco institucional de 2027.

**Entradas:** ninguna electoral. BOE (RD 1089/2026, 3-12-2026, cifras oficiales de población a 1-1-2026), descargado o consultado con permiso del usuario.

**Contenido del notebook:**
1. Función `concejales_art179(poblacion)` en `src/vall2027/loreg.py` que aplique el art. 179.1 LOREG completo: tramos hasta 100.000 residentes (5, 7, 9, 11, 13, 17, 21, 25) y, desde 100.001, 25 más un concejal por cada 100.000 residentes o fracción, sumando uno si el resultado es par.
2. Tests con valores frontera (100.000, 100.001, 200.000, 200.001, 300.000, 300.001, 400.001).
3. Aplicarla a la **cifra oficial exacta de Valladolid del anexo del RD 1089/2026** (fuentes secundarias apuntan a unos 307.037 habitantes; usa la del BOE). Resultado esperado: (307.037 − 100.000) → 3 tramos → 25 + 3 = 28 → par → **29**. Si la cifra oficial no da 29, para y avisa.
4. Comparar con 2023 (27 concejales).

**Informe para el PP (`00_introduccion.md`):**
- Objetivo del informe y cómo leerlo (sección, distrito, barrio; escenario frente a pronóstico).
- Recuadro «¿Por qué 29 concejales?»: texto del art. 179.1, cifra oficial, cálculo paso a paso y cita del BOE. Consecuencia: la mayoría absoluta pasa de 14 a 15.
- Fuentes de datos (las 5 elecciones, INE renta y población, cartografía INE y Ayuntamiento) y calendario (municipales de mayo de 2027).
- Avisos generales: 29N con escrutinio provisional y falacia ecológica.

**Contraste:** el contrastador recalcula los concejales con la cifra del BOE y revisa los tests frontera.
