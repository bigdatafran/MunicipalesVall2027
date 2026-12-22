"""Pagina Inicio. Ver .claude/rules/dashboard_inicio.md."""

from __future__ import annotations

import streamlit as st

from lib.datos import cargar_csv

st.title("Resumen ejecutivo", icon=":material/summarize:")
st.caption("Análisis electoral del municipio de Valladolid — Documento interno – Confidencial")

cifras = cargar_csv("cap14_cifras_clave.csv")


def _valor(indicador: str) -> str:
    fila = cifras[cifras["indicador"] == indicador]
    if fila.empty:
        return "—"
    return str(fila.iloc[0]["valor"])


with st.container(horizontal=True):
    st.metric("Concejales 2027", "29", border=True)
    st.metric("Mayoría absoluta", "15", border=True)
    st.metric("Resultado PP en el 29N", "43,8 %", border=True)
    st.metric("Núcleo duro de priorización", "75 secciones", "83.047 electores", border=True)

st.divider()

st.subheader("Mapa de prioridades")
st.caption(
    "Secciones donde concentrar el esfuerzo de campaña, por nivel de prioridad. "
    "Ver la página «Mapa de priorización» para filtrar por distrito, barrio y núcleo duro."
)
st.page_link(
    "app_pages/mapa_priorizacion.py",
    label="Abrir el mapa de priorización completo",
    icon=":material/map:",
)

st.divider()

st.subheader("Siete recomendaciones concretas")
recomendaciones = [
    ("Parquesol (10043), Pajarillos Altos (11032), Delicias (10042, 10029)",
     "Secciones de prioridad alta con mayor abstención de votante afín al PP (cap. 12)."),
    ("Covaresa (10052) y La Antigua – Santa Cruz (02002)",
     "Mayor volumen de electores en prioridad alta sobre su propio censo (cap. 12)."),
    ("Rondilla (08023)", "Única sección infrarrendida en nivel de mantenimiento: revisar a mano (caps. 11-12)."),
    ("Distritos 6 y 8", "48 secciones de abstención estructural, no solo diferencial (cap. 7)."),
    ("Pajarillos Altos", "Mayor crecimiento de Vox entre municipales 2023 y el 29N (cap. 10)."),
    ("Toda la ciudad", "El 29N (43,8 %) es el mejor resultado histórico del PP en 248 de 252 secciones (cap. 6)."),
    ("Escenarios 2027", "Entre 13.000 y 30.000 votos adicionales del PP serían necesarios para la mayoría absoluta, según el escenario (cap. 13)."),
]
for titulo, texto in recomendaciones:
    with st.container(border=True):
        st.markdown(f"**{titulo}**")
        st.caption(texto)

st.divider()

st.subheader("Ir a")
with st.container(horizontal=True):
    st.page_link("app_pages/home.py", label="Home", icon=":material/home:")
    st.page_link("app_pages/mapa_priorizacion.py", label="Mapa de priorización", icon=":material/map:")
    st.page_link("app_pages/resultados_historicos.py", label="Resultados históricos", icon=":material/bar_chart:")
    st.page_link("app_pages/participacion_voto.py", label="Participación y voto dual", icon=":material/how_to_vote:")
with st.container(horizontal=True):
    st.page_link("app_pages/perfil_competencia.py", label="Perfil y competencia", icon=":material/groups:")
    st.page_link("app_pages/escenarios_2027.py", label="Escenarios 2027", icon=":material/poll:")
    st.page_link("app_pages/conclusiones.py", label="Conclusiones", icon=":material/fact_check:")
