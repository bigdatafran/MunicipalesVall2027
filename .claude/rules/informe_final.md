---
paths:
  - "informe/*.md"
  - "informe/*.yaml"
  - "informe/*.tex"
  - "informe/informe_PP.pdf"
---
# Montaje del informe final (PDF)

**Solo cuando los 15 capítulos tengan APTO y visto bueno del usuario.**

1. `informe/metadatos.yaml`: título («Análisis electoral del municipio de Valladolid. Municipales 2027»), subtítulo, «Documento interno – Confidencial», autor (Francisco Rodríguez Redondo), fecha, `lang: es-ES`, A4, `mainfont` disponible en Windows (p. ej. Calibri o la de TeX Live), índice y numeración de figuras.
2. Orden: portada → resumen ejecutivo (cap. 14, punto 1) → caps. 00–13 → recomendaciones del cap. 14 → anexos (metodología, equivalencias de secciones, secciones partidas en barrios, tabla completa de priorización, validaciones).
3. Conversión con **pandoc + XeLaTeX** (TeX Live 2025 instalado): `pandoc informe/metadatos.yaml informe/capitulos/*.md --resource-path=informe/capitulos --pdf-engine=xelatex --toc -o informe/informe_PP.pdf`. Antes, comprobar `pandoc --version`; si no está, pedir permiso para `uv add pypandoc_binary` o pedir al usuario que instale pandoc.
4. Revisar el PDF: figuras visibles, sin rutas rotas, tablas que no se salen de la página, caracteres españoles correctos.
5. El contrastador hace una pasada final sobre el PDF (cifras del resumen ejecutivo frente a `resultados/`).
