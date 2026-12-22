"""Pagina Participacion y voto dual. Ver .claude/rules/dashboard_participacion_voto.md."""

from __future__ import annotations

import pydeck as pdk
import streamlit as st

from lib.datos import cargar_csv, cargar_secciones_256

st.title("Participación y voto dual", icon=":material/how_to_vote:")
st.caption("El dato del 29N es el escrutinio provisional por mesa, no el definitivo.")

tab_participacion, tab_voto_dual = st.tabs(["Participación", "Voto dual"])


def _mapa_variable(gdf, columna: str, texto_tooltip: str, alt: str) -> None:
    valores = gdf[columna].dropna()
    if valores.empty:
        st.info("No hay datos suficientes para este mapa.")
        return
    minimo, maximo = float(valores.min()), float(valores.max())

    def _color(valor: float) -> list[int]:
        if valor != valor:  # NaN
            return [220, 220, 220, 150]
        fraccion = 0.0 if maximo == minimo else (valor - minimo) / (maximo - minimo)
        return [int(230 - 170 * fraccion), int(240 - 160 * fraccion), int(250 - 40 * fraccion), 210]

    gdf = gdf.copy()
    gdf["fill_color"] = gdf[columna].map(_color)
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
            tooltip={"html": f"<b>Sección {{secc_id}}</b> — {{barrio}}<br/>{texto_tooltip}: {{{columna}}}"},
            map_provider="carto",
        ),
        width="stretch", height=640, alt=alt,
    )


with tab_participacion:
    part_29n = cargar_csv("cap08_participacion_29n.csv")
    with st.container(horizontal=True):
        st.metric("Participación 29N (ciudad)", f"{part_29n['pct_participacion_generales_2026'].mean() * 100:.1f} %", border=True)
        st.metric(
            "Diferencia frente a municipales 2023",
            f"{part_29n['dif_29n_menos_municipales_2023'].mean() * 100:+.1f} pts",
            border=True,
        )

    variable = st.segmented_control(
        "Variable del mapa",
        ["Participación 29N", "Diferencia frente a municipales 2023"],
        default="Participación 29N",
        key="variable_participacion",
    )
    gdf = cargar_secciones_256()
    gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
    part_29n = part_29n.copy()
    part_29n["secc_id"] = part_29n["secc_id"].astype(str).str.zfill(5)

    if variable == "Participación 29N":
        gdf_mapa = gdf.merge(part_29n[["secc_id", "pct_participacion_generales_2026"]], on="secc_id", how="inner")
        gdf_mapa["pct_participacion_generales_2026"] *= 100
        _mapa_variable(gdf_mapa, "pct_participacion_generales_2026", "Participación 29N (%)",
                       "Mapa de la participación del 29N por sección")
    else:
        gdf_mapa = gdf.merge(part_29n[["secc_id", "dif_29n_menos_municipales_2023"]], on="secc_id", how="inner")
        gdf_mapa["dif_29n_menos_municipales_2023"] *= 100
        _mapa_variable(gdf_mapa, "dif_29n_menos_municipales_2023", "Diferencia frente a municipales 2023 (pts)",
                       "Mapa de la diferencia de participación entre el 29N y las municipales de 2023")

    st.subheader("Mayor caída de participación 29N → municipales")
    tab_distrito, tab_barrio = st.tabs(["Por distrito", "Por barrio"])
    with tab_distrito:
        st.dataframe(cargar_csv("cap07_distrito.csv"), hide_index=True, alt="Abstención por distrito")
    with tab_barrio:
        st.dataframe(cargar_csv("cap07_barrio.csv"), hide_index=True, alt="Abstención por barrio")

with tab_voto_dual:
    resumen_ciudad = cargar_csv("cap09_resumen_ciudad.csv")
    pp_resumen = resumen_ciudad[resumen_ciudad["bloque"] == "PP"]
    if not pp_resumen.empty:
        st.metric(
            "Voto dual del PP (ciudad)",
            f"{pp_resumen.iloc[0]['dif_pct_sobre_comparacion']:+.1f} pts",
            help="Diferencia de voto al PP entre generales y municipales de 2023.",
            border=True,
        )

    voto_dual = cargar_csv("cap09_voto_dual.csv")
    gdf = cargar_secciones_256()
    gdf["secc_id"] = gdf["secc_id"].astype(str).str.zfill(5)
    voto_dual = voto_dual.copy()
    voto_dual["secc_id"] = voto_dual["secc_id"].astype(str).str.zfill(5)
    gdf_mapa = gdf.merge(voto_dual[["secc_id", "indicador_voto_dual_pp"]], on="secc_id", how="inner")
    _mapa_variable(gdf_mapa, "indicador_voto_dual_pp", "Voto dual del PP (pts)",
                   "Mapa del voto dual del PP por sección")

    st.subheader("Secciones con mayor voto dual del PP a recuperar")
    st.dataframe(cargar_csv("cap09_ranking_secciones.csv").head(20), hide_index=True,
                 alt="Secciones con mayor voto dual del PP")

st.warning(
    "Una relación entre variables por sección describe una relación entre secciones, nunca el "
    "comportamiento de una persona concreta (falacia ecológica).",
    icon=":material/info:",
)
