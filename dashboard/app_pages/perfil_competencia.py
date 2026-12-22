"""Pagina Perfil y competencia. Ver .claude/rules/dashboard_perfil_competencia.md."""

from __future__ import annotations

import pydeck as pdk
import streamlit as st

from lib.datos import cargar_csv, cargar_secciones_256

st.title("Perfil y competencia", icon=":material/groups:")

COLOR_TIPOLOGIA_COMPETENCIA = {
    "Dominio PP": [21, 105, 199, 210],
    "Disputa PP-PSOE": [245, 166, 35, 210],
    "Presión Vox": [99, 190, 33, 210],
    "Zona PSOE": [227, 6, 19, 210],
}
COLOR_CLUSTER = {
    0: [21, 105, 199, 210],
    1: [123, 44, 142, 210],
    2: [245, 166, 35, 210],
    3: [158, 158, 158, 210],
}


def _mapa_categorico(gdf, columna: str, paleta: dict, campos_tooltip: str, alt: str) -> None:
    gdf = gdf.copy()
    gdf["fill_color"] = gdf[columna].map(lambda v: paleta.get(v, [200, 200, 200, 180]))
    centro = gdf.geometry.union_all().centroid
    capa = pdk.Layer(
        "GeoJsonLayer",
        data=gdf[["secc_id", "barrio", columna, "fill_color", "geometry"]].__geo_interface__,
        get_fill_color="properties.fill_color",
        get_line_color=[80, 80, 80],
        line_width_min_pixels=1,
        pickable=True,
    )
    st.pydeck_chart(
        pdk.Deck(
            layers=[capa],
            initial_view_state=pdk.ViewState(latitude=centro.y, longitude=centro.x, zoom=11),
            tooltip={"html": f"<b>Sección {{secc_id}}</b> — {{barrio}}<br/>{campos_tooltip}: {{{columna}}}"},
            map_provider="carto",
        ),
        width="stretch", height=640, alt=alt,
    )


tab_competencia, tab_perfil = st.tabs(["Competencia PP-Vox-PSOE", "Perfil de las secciones"])

with tab_competencia:
    competencia = cargar_csv("cap10_competencia.csv")
    gdf = cargar_secciones_256()
    gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
    competencia = competencia.copy()
    competencia["secc_id"] = competencia["secc_id"].astype(str).str.zfill(5)
    gdf_mapa = gdf.merge(competencia[["secc_id", "tipologia_competencia"]], on="secc_id", how="inner")
    _mapa_categorico(
        gdf_mapa, "tipologia_competencia", COLOR_TIPOLOGIA_COMPETENCIA, "Tipología",
        "Mapa de la tipología de competencia PP-Vox-PSOE por sección",
    )

    eje = st.selectbox("Dispersión", ["PP vs Vox (29N)", "Vox vs abstención"], key="eje_competencia")
    if eje == "PP vs Vox (29N)":
        datos = competencia[["secc_id", "nombre_barrio", "pct_pp_validos_generales_2026", "pct_vox_validos_generales_2026"]].dropna()
        st.echarts_chart(
            {
                "tooltip": {"trigger": "item"},
                "dataset": {"source": datos},
                "xAxis": {"name": "% PP (29N)"},
                "yAxis": {"name": "% Vox (29N)"},
                "series": [{"type": "scatter", "encode": {"x": "pct_pp_validos_generales_2026", "y": "pct_vox_validos_generales_2026"}}],
            },
            alt="Dispersión del porcentaje de PP frente a Vox por sección en el 29N",
        )
    else:
        crecimiento_vox = cargar_csv("cap10_ranking_crecimiento_vox.csv")
        st.dataframe(crecimiento_vox, hide_index=True, alt="Secciones con mayor crecimiento de Vox")

    st.subheader("Secciones con mayor crecimiento de Vox")
    st.dataframe(cargar_csv("cap10_ranking_crecimiento_vox.csv").head(15), hide_index=True,
                 alt="Las 15 secciones con mayor crecimiento de Vox entre municipales de 2023 y el 29N")

with tab_perfil:
    perfil = cargar_csv("cap11_perfil.csv")
    clusters = cargar_csv("cap11_clusters.csv")

    gdf = cargar_secciones_256()
    gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
    perfil = perfil.copy()
    perfil["secc_id"] = perfil["secc_id"].astype(str).str.zfill(5)
    gdf_mapa = gdf.merge(perfil[["secc_id", "cluster"]], on="secc_id", how="inner")
    _mapa_categorico(gdf_mapa, "cluster", COLOR_CLUSTER, "Cluster", "Mapa de los cuatro perfiles de sección")

    with st.container(horizontal=True):
        for _, fila in clusters.iterrows():
            with st.container(border=True):
                st.markdown(f"**{fila['nombre_cluster']}**")
                st.caption(f"{int(fila['n_secciones'])} secciones")
                st.caption(f"Renta: {fila['renta_neta_persona_media']:,.0f} €".replace(",", "."))
                st.caption(f"PP municipales 2023: {fila['pct_pp_validos_municipales_2023_media']:.1f} %")

    variable_x = st.selectbox(
        "Variable del eje X", ["renta_neta_persona", "edad_media_2024"], key="variable_perfil",
        format_func=lambda v: "Renta neta por persona" if v == "renta_neta_persona" else "Edad media",
    )
    st.echarts_chart(
        {
            "tooltip": {"trigger": "item"},
            "dataset": {"source": perfil[[variable_x, "pct_pp_validos_municipales_2023", "perfil_favorable"]].dropna()},
            "xAxis": {"name": variable_x},
            "yAxis": {"name": "% PP municipales 2023"},
            "visualMap": {"dimension": 2, "min": 0, "max": 1, "inRange": {"color": ["#D9D9D9", "#1569C7"]}, "show": False},
            "series": [{"type": "scatter", "encode": {"x": variable_x, "y": "pct_pp_validos_municipales_2023"}}],
        },
        alt="Dispersión de renta o edad frente al porcentaje de voto al PP, coloreada por perfil favorable",
    )

st.warning(
    "Una relación entre variables por sección describe una relación entre secciones, nunca el "
    "comportamiento de una persona concreta (falacia ecológica).",
    icon=":material/info:",
)
