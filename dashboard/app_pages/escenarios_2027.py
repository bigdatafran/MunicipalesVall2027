"""Pagina Escenarios 2027. Ver .claude/rules/dashboard_escenarios_2027.md."""

from __future__ import annotations

import streamlit as st

from lib.datos import COLOR_BLOQUE, cargar_csv

st.title("Escenarios 2027", icon=":material/poll:")
st.warning("**Escenario, no pronóstico**: ningún escenario es una predicción de lo que va a ocurrir en mayo de 2027.", icon=":material/warning:")

escenarios = cargar_csv("cap13_escenarios.csv")
NOMBRE_ESCENARIO = {
    "A": "A — Municipales 2023 con 29 concejales",
    "B": "B — El 29N trasladado a lo municipal",
    "C": "C — Autonómicas 2026 trasladadas a lo municipal",
}

escenario_elegido = st.segmented_control(
    "Escenario", list(NOMBRE_ESCENARIO.keys()), default="A",
    format_func=lambda e: NOMBRE_ESCENARIO[e], key="escenario_elegido",
)

datos_escenario = escenarios[escenarios["escenario"] == escenario_elegido]
candidaturas = datos_escenario["candidatura"].tolist()
colores = [COLOR_BLOQUE.get(c, "#9E9E9E") for c in candidaturas]

st.echarts_chart(
    {
        "tooltip": {"trigger": "axis"},
        "dataset": {"source": datos_escenario[["candidatura", "concejales_29"]]},
        "xAxis": {"type": "value", "name": "Concejales"},
        "yAxis": {"type": "category"},
        "series": [{
            "type": "bar",
            "encode": {"x": "concejales_29", "y": "candidatura"},
            "itemStyle": {"color": "#1569C7"},
        }],
        "color": colores,
    },
    alt=f"Reparto de concejales por candidatura en el escenario {escenario_elegido}",
)
st.dataframe(datos_escenario, hide_index=True, alt="Detalle del escenario elegido")

with st.expander("Sensibilidad: cuántos votos marcan la diferencia"):
    sensibilidad = cargar_csv("cap13_sensibilidad_pp.csv")
    st.dataframe(sensibilidad, hide_index=True, alt="Votos necesarios para +1/-1 concejal y para mayoría absoluta")

    rejilla = cargar_csv("cap13_rejilla_pct_pp.csv")
    st.echarts_chart(
        {
            "tooltip": {"trigger": "axis"},
            "dataset": {"source": rejilla},
            "xAxis": {"type": "category", "name": "% PP sobre válidos"},
            "yAxis": {"type": "value", "name": "Concejales del PP"},
            "series": [{
                "type": "line",
                "encode": {"x": "pct_pp_validos", "y": "concejales_pp"},
                "markLine": {"data": [{"yAxis": 15, "label": {"formatter": "Mayoría absoluta"}}]},
            }],
        },
        alt="Concejales del PP según su porcentaje de voto válido, con la línea de mayoría absoluta",
    )

st.info("Ningún escenario da mayoría absoluta al PP (15 de 29 concejales) con los datos actuales.", icon=":material/info:")
