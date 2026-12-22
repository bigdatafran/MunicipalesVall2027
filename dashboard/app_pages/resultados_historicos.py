"""Pagina Resultados historicos. Ver .claude/rules/dashboard_resultados_historicos.md."""

from __future__ import annotations

import pydeck as pdk
import streamlit as st

from lib.datos import COLOR_BLOQUE, cargar_csv, cargar_secciones_256

st.title("Resultados históricos", icon=":material/bar_chart:")

ORDEN_ELECCIONES = [
    "autonomicas_2022",
    "municipales_2023",
    "generales_2023",
    "autonomicas_2026",
    "generales_2026",
]
ETIQUETA_ELECCION = {
    "autonomicas_2022": "Autonómicas 2022",
    "municipales_2023": "Municipales 2023",
    "generales_2023": "Generales 2023",
    "autonomicas_2026": "Autonómicas 2026",
    "generales_2026": "29N (generales)",
}

ciudad = cargar_csv("cap05_ciudad.csv")
bloques = ciudad[ciudad["nivel"] == "bloque"].copy()
bloques["eleccion_label"] = bloques["eleccion"].map(ETIQUETA_ELECCION)
bloques_interes = ["PP", "PSOE", "Vox", "izquierda_alternativa"]
pivote = (
    bloques[bloques["etiqueta"].isin(bloques_interes)]
    .pivot(index="eleccion", columns="etiqueta", values="pct_sobre_validos")
    .reindex(ORDEN_ELECCIONES)
    .reset_index()
)
pivote["eleccion"] = pivote["eleccion"].map(ETIQUETA_ELECCION)

st.subheader("Evolución por bloque (% sobre votos válidos)")
series = [
    {"type": "line", "name": bloque, "encode": {"x": "eleccion", "y": bloque},
     "itemStyle": {"color": COLOR_BLOQUE[bloque]}, "lineStyle": {"color": COLOR_BLOQUE[bloque]}}
    for bloque in bloques_interes
]
st.echarts_chart(
    {
        "tooltip": {"trigger": "axis", "valueFormatter": "percent"},
        "legend": {},
        "dataset": {"source": pivote},
        "xAxis": {"type": "category"},
        "yAxis": {"type": "value", "axisLabel": {"formatter": "percent"}},
        "series": series,
    },
    alt="Evolución del porcentaje de voto válido de PP, PSOE, Vox e izquierda alternativa en las cinco elecciones recientes",
)

st.divider()

st.subheader("Fuerza del PP por sección")
nivel_agregacion = st.segmented_control(
    "Nivel", ["Sección", "Distrito", "Barrio"], default="Sección", key="nivel_cap06",
)

if nivel_agregacion == "Sección":
    pp_seccion = cargar_csv("cap06_pp_seccion.csv")
    tipologias = sorted(pp_seccion["tipologia"].unique().tolist())
    elegidas = st.pills("Tipología", tipologias, selection_mode="multi", key="tipologia_cap06")
    filtrado = pp_seccion if not elegidas else pp_seccion[pp_seccion["tipologia"].isin(elegidas)]

    gdf = cargar_secciones_256()
    gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
    filtrado = filtrado.copy()
    filtrado["secc_id"] = filtrado["secc_id"].astype(str).str.zfill(5)
    gdf_mapa = gdf.merge(filtrado[["secc_id", "pct_pp_electores_generales_2026", "tipologia"]], on="secc_id", how="inner")

    if gdf_mapa.empty:
        st.info("No hay secciones que cumplan este filtro.")
    else:
        valores = gdf_mapa["pct_pp_electores_generales_2026"]
        minimo, maximo = float(valores.min()), float(valores.max())

        def _color_azul(valor: float) -> list[int]:
            fraccion = 0.0 if maximo == minimo else (valor - minimo) / (maximo - minimo)
            return [int(230 - 170 * fraccion), int(240 - 160 * fraccion), int(250 - 40 * fraccion), 210]

        gdf_mapa["fill_color"] = gdf_mapa["pct_pp_electores_generales_2026"].map(_color_azul)
        centro = gdf_mapa.geometry.union_all().centroid
        capa = pdk.Layer(
            "GeoJsonLayer",
            data=gdf_mapa[["secc_id", "barrio", "distrito", "pct_pp_electores_generales_2026",
                           "tipologia", "fill_color", "geometry"]].__geo_interface__,
            get_fill_color="properties.fill_color",
            get_line_color=[80, 80, 80],
            line_width_min_pixels=1,
            pickable=True,
        )
        st.pydeck_chart(
            pdk.Deck(
                layers=[capa],
                initial_view_state=pdk.ViewState(latitude=centro.y, longitude=centro.x, zoom=11),
                tooltip={"html": "<b>Sección {secc_id}</b> — {barrio}<br/>PP (29N): {pct_pp_electores_generales_2026}%<br/>{tipologia}"},
                map_provider="carto",
            ),
            width="stretch", height=640,
            alt="Mapa de la fuerza del PP por sección en el 29N",
        )
    tab_mejores, tab_peores = st.tabs(["Mejores secciones", "Peores secciones"])
    ranking = cargar_csv("cap06_ranking_secciones.csv")
    with tab_mejores:
        st.dataframe(ranking.head(20), hide_index=True, alt="Las 20 mejores secciones para el PP")
    with tab_peores:
        st.dataframe(ranking.tail(20), hide_index=True, alt="Las 20 peores secciones para el PP")
elif nivel_agregacion == "Distrito":
    st.dataframe(cargar_csv("cap06_distrito.csv"), hide_index=True, alt="Fuerza del PP por distrito")
else:
    st.dataframe(cargar_csv("cap06_barrio.csv"), hide_index=True, alt="Fuerza del PP por barrio")

st.warning(
    "Una relación entre variables por sección describe una relación entre secciones, nunca el "
    "comportamiento de una persona concreta (falacia ecológica).",
    icon=":material/info:",
)
