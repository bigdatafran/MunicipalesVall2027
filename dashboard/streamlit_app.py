"""Punto de entrada del dashboard. Ver .claude/rules/dashboard_general.md."""

from __future__ import annotations

import streamlit as st

from lib.auth import requerir_login

st.set_page_config(
    page_title="Valladolid 2027 — PP",
    page_icon=":material/how_to_vote:",
    initial_sidebar_state="expanded",
    layout="wide",
)

requerir_login()

paginas = st.navigation(
    {
        "": [
            st.Page(
                "app_pages/home.py",
                title="Home",
                icon=":material/home:",
                help="Portada de la aplicación: título, ámbito y convocatoria del informe, igual que la primera página del PDF.",
            ),
            st.Page(
                "app_pages/inicio.py",
                title="Resumen ejecutivo",
                icon=":material/summarize:",
                help="Cifras clave, mapa de prioridades y las siete recomendaciones del capítulo 14.",
            ),
        ],
        "Informe completo": [
            st.Page(
                "app_pages/mapa_priorizacion.py",
                title="Mapa de priorización",
                icon=":material/map:",
                help="Mapa interactivo de las 256 secciones por nivel de prioridad, con filtros por distrito, barrio y núcleo duro.",
            ),
            st.Page(
                "app_pages/resultados_historicos.py",
                title="Resultados históricos",
                icon=":material/bar_chart:",
                help="Evolución del PP y de los demás bloques en las cinco elecciones recientes, y su fuerza por sección.",
            ),
            st.Page(
                "app_pages/participacion_voto.py",
                title="Participación y voto dual",
                icon=":material/how_to_vote:",
                help="Abstención y participación del 29N por sección, y el voto dual del PP entre generales y municipales.",
            ),
            st.Page(
                "app_pages/perfil_competencia.py",
                title="Perfil y competencia",
                icon=":material/groups:",
                help="Competencia PP–Vox y PP–PSOE por sección, y los cuatro perfiles de sección según renta, edad y voto.",
            ),
            st.Page(
                "app_pages/escenarios_2027.py",
                title="Escenarios 2027",
                icon=":material/poll:",
                help="Tres escenarios de reparto de los 29 concejales: nunca una predicción, solo ejercicios de cálculo.",
            ),
            st.Page(
                "app_pages/conclusiones.py",
                title="Conclusiones",
                icon=":material/fact_check:",
                help="Recomendaciones por distrito y por barrio, y los riesgos y limitaciones metodológicas del informe.",
            ),
        ],
    },
    position="sidebar",
)

with st.sidebar:
    st.caption(f"Sesión: {st.session_state.get('usuario_actual', '')}")
    if st.button("Cerrar sesión", icon=":material/logout:", width="stretch"):
        st.session_state.autenticado = False
        st.session_state.pop("usuario_actual", None)
        st.rerun()

paginas.run()
