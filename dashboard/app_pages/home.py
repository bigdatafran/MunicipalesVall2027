"""Pagina Home (portada). Ver .claude/rules/dashboard_home.md."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

RUTA_IMAGEN = Path(__file__).resolve().parents[1] / "assets" / "ayuntamiento.jpg"

st.title("Elecciones locales 2027. Ayuntamiento de Valladolid", icon=":material/home:")
st.caption(
    "Comportamiento electoral de los habitantes del municipio de Valladolid. "
    "Oportunidades a tener en cuenta por parte del PP en los comicios locales de 2027"
)

st.image(str(RUTA_IMAGEN), caption="Casa Consistorial de Valladolid · Plaza Mayor", width="stretch")

with st.container(border=True):
    st.markdown(
        "**Ámbito territorial:** Término municipal de Valladolid "
        "(29 concejales de la Corporación Municipal).\n\n"
        "**Convocatoria ordinaria:** Elecciones locales de mayo de 2027."
    )

st.divider()
st.caption("Documento interno – Confidencial")
st.markdown("**Autor:** Francisco Rodríguez Redondo")

st.divider()

st.subheader("Ir a")
with st.container(horizontal=True):
    st.page_link("app_pages/inicio.py", label="Resumen ejecutivo", icon=":material/summarize:")
    st.page_link("app_pages/mapa_priorizacion.py", label="Mapa de priorización", icon=":material/map:")
    st.page_link("app_pages/resultados_historicos.py", label="Resultados históricos", icon=":material/bar_chart:")
with st.container(horizontal=True):
    st.page_link("app_pages/participacion_voto.py", label="Participación y voto dual", icon=":material/how_to_vote:")
    st.page_link("app_pages/perfil_competencia.py", label="Perfil y competencia", icon=":material/groups:")
    st.page_link("app_pages/escenarios_2027.py", label="Escenarios 2027", icon=":material/poll:")
with st.container(horizontal=True):
    st.page_link("app_pages/conclusiones.py", label="Conclusiones", icon=":material/fact_check:")
