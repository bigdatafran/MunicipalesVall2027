"""Pagina Conclusiones. Ver .claude/rules/dashboard_conclusiones.md.

Lee el texto ya aprobado de informe/capitulos/14_conclusiones.md tal cual,
sin reescribirlo a mano, para que nunca se desincronice del informe.
"""

from __future__ import annotations

import re
from pathlib import Path

import streamlit as st

RUTA_CAP14 = Path(__file__).resolve().parents[2] / "informe" / "capitulos" / "14_conclusiones.md"


@st.cache_data(show_spinner=False)
def _cargar_secciones_cap14() -> dict[str, str]:
    texto = RUTA_CAP14.read_text(encoding="utf-8")
    secciones: dict[str, str] = {}
    for titulo, cuerpo in re.findall(r"^## (14\.\d\. .+?)\n(.*?)(?=^## |\Z)", texto, flags=re.S | re.M):
        secciones[titulo.strip()] = cuerpo.strip()
    return secciones


@st.cache_data(show_spinner=False)
def _parsear_zonas(cuerpo_recomendaciones: str) -> dict[str, str]:
    zonas: dict[str, str] = {}
    for coincidencia in re.finditer(r"^- \*\*(.+?):\*\*(.*?)(?=^- \*\*|\Z)", cuerpo_recomendaciones, flags=re.S | re.M):
        etiqueta, texto = coincidencia.groups()
        zonas[etiqueta.strip()] = texto.strip()
    return zonas


st.title("Conclusiones", icon=":material/fact_check:")

secciones = _cargar_secciones_cap14()

st.subheader("Recomendaciones por distrito y por barrio")
cuerpo_recomendaciones = next(
    (cuerpo for titulo, cuerpo in secciones.items() if "Recomendaciones por distrito" in titulo), ""
)
zonas = _parsear_zonas(cuerpo_recomendaciones)

if zonas:
    zona_elegida = st.selectbox("Zona", list(zonas.keys()), key="zona_conclusiones")
    with st.container(border=True):
        st.markdown(f"**{zona_elegida}**")
        st.markdown(zonas[zona_elegida])

    with st.expander("Ver todas las zonas"):
        st.markdown(cuerpo_recomendaciones)
else:
    st.markdown(cuerpo_recomendaciones)

st.divider()

st.subheader("Riesgos y limitaciones")
cuerpo_riesgos = next(
    (cuerpo for titulo, cuerpo in secciones.items() if "Riesgos y limitaciones" in titulo), ""
)
st.markdown(cuerpo_riesgos)
