"""Pagina Mapa de priorizacion. Ver .claude/rules/dashboard_mapa_priorizacion.md."""

from __future__ import annotations

import pydeck as pdk
import streamlit as st

from lib.datos import COLOR_NIVEL, cargar_csv, cargar_secciones_256

st.title("Mapa de priorización", icon=":material/map:")

nucleo_duro = cargar_csv("cap12_nucleo_duro.csv")
secc_nucleo_duro = set(nucleo_duro["secc_id"].astype(str).str.zfill(5))

gdf = cargar_secciones_256()
gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
gdf["en_nucleo_duro"] = gdf["secc_id"].isin(secc_nucleo_duro)

with st.container(horizontal=True, vertical_alignment="bottom"):
    nivel_elegido = st.segmented_control(
        "Nivel",
        ["Todas", "Alta", "Media", "Mantenimiento"],
        default="Todas",
        key="nivel_mapa",
        bind="query-params",
    )
    distritos = ["Todos"] + sorted(gdf["distrito"].unique().tolist())
    distrito_elegido = st.selectbox("Distrito", distritos, key="distrito_mapa", bind="query-params")
    solo_nucleo_duro = st.toggle("Solo núcleo duro", key="nucleo_duro_mapa", bind="query-params")

gdf_filtrado = gdf.copy()
if nivel_elegido and nivel_elegido != "Todas":
    gdf_filtrado = gdf_filtrado[gdf_filtrado["nivel"] == nivel_elegido.lower()]
if distrito_elegido and distrito_elegido != "Todos":
    gdf_filtrado = gdf_filtrado[gdf_filtrado["distrito"] == distrito_elegido]
if solo_nucleo_duro:
    gdf_filtrado = gdf_filtrado[gdf_filtrado["en_nucleo_duro"]]

st.caption(
    f"{len(gdf_filtrado)} secciones · "
    f"{int(gdf_filtrado['electores'].sum()):,}".replace(",", ".") + " electores en la selección"
)

if gdf_filtrado.empty:
    st.info("No hay secciones que cumplan estos filtros.")
else:
    def _color_rgba(nivel: str) -> list[int]:
        hex_color = COLOR_NIVEL.get(nivel, "#D9D9D9").lstrip("#")
        r, g, b = (int(hex_color[i : i + 2], 16) for i in (0, 2, 4))
        return [r, g, b, 200]

    gdf_mapa = gdf_filtrado.copy()
    gdf_mapa["fill_color"] = gdf_mapa["nivel"].map(_color_rgba)
    centro = gdf_mapa.geometry.union_all().centroid

    capa = pdk.Layer(
        "GeoJsonLayer",
        data=gdf_mapa[["secc_id", "distrito", "barrio", "electores", "indice", "nivel",
                       "motivo_principal", "fill_color", "geometry"]].__geo_interface__,
        get_fill_color="properties.fill_color",
        get_line_color=[80, 80, 80],
        line_width_min_pixels=1,
        pickable=True,
        auto_highlight=True,
    )
    vista = pdk.ViewState(latitude=centro.y, longitude=centro.x, zoom=11)
    tooltip = {
        "html": (
            "<b>Sección {secc_id}</b> — {barrio} (distrito {distrito})<br/>"
            "Electores: {electores}<br/>"
            "Índice: {indice} · Nivel: {nivel}<br/>"
            "Motivo principal: {motivo_principal}"
        ),
    }
    st.pydeck_chart(
        pdk.Deck(layers=[capa], initial_view_state=vista, tooltip=tooltip, map_provider="carto"),
        width="stretch",
        height=640,
        alt="Mapa de secciones censales de Valladolid coloreadas por nivel de prioridad de campaña",
    )

st.divider()

with st.container(horizontal=True):
    st.metric("Secciones en la selección", len(gdf_filtrado), border=True)
    st.metric(
        "Electores en la selección",
        f"{int(gdf_filtrado['electores'].sum()):,}".replace(",", "."),
        border=True,
    )

columnas_tabla = ["secc_id", "barrio", "distrito", "electores", "indice", "nivel", "motivo_principal"]
st.dataframe(
    gdf_filtrado[columnas_tabla].sort_values("indice", ascending=False).drop(columns=[]),
    hide_index=True,
    height=360,
    alt="Secciones filtradas, ordenadas por índice de priorización",
)
with st.expander("Ver todas las columnas"):
    st.dataframe(gdf_filtrado.drop(columns="geometry"), hide_index=True, alt="Todas las columnas del índice de priorización")

st.divider()

tab_distrito, tab_barrio = st.tabs(["Por distrito", "Por barrio"])
with tab_distrito:
    st.dataframe(cargar_csv("cap12_resumen_distrito.csv"), hide_index=True, alt="Resumen de priorización por distrito")
with tab_barrio:
    st.dataframe(cargar_csv("cap12_resumen_barrio.csv"), hide_index=True, alt="Resumen de priorización por barrio")

st.warning(
    "Una relación entre variables por sección (por ejemplo, abstención y voto al PP) describe "
    "una relación entre secciones, nunca el comportamiento de una persona concreta (falacia ecológica).",
    icon=":material/info:",
)
