"""Carga cacheada de los datos del informe para el dashboard.

Todo lo que se lee aqui ya esta calculado y aprobado en resultados/; este
modulo no recalcula nada, solo carga y, cuando hace falta, une con la
cartografia. Ver .claude/rules/dashboard_general.md.
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import pandas as pd
import streamlit as st

RAIZ = Path(__file__).resolve().parents[2]
RESULTADOS = RAIZ / "resultados"
RUTA_SECCIONES_252 = Path(__file__).resolve().parents[1] / "data" / "secciones_valladolid_252.gpkg"

# Colores de bloque, coherentes con la paleta de los mapas del informe.
COLOR_BLOQUE = {
    "PP": "#1569C7",
    "PSOE": "#E30613",
    "Vox": "#63BE21",
    "izquierda_alternativa": "#7B2C8E",
    "Cs_historico": "#F5A623",
    "otros": "#9E9E9E",
}

COLOR_NIVEL = {
    "alta": "#1569C7",
    "media": "#8FB8E8",
    "mantenimiento": "#D9D9D9",
}


def _ruta(nombre_fichero: str) -> Path:
    return RESULTADOS / nombre_fichero


@st.cache_data(show_spinner=False)
def cargar_csv(nombre_fichero: str) -> pd.DataFrame:
    """Carga cualquier CSV de resultados/ (separador ';', UTF-8)."""
    return pd.read_csv(_ruta(nombre_fichero), sep=";")


@st.cache_data(show_spinner="Cargando cartografía de secciones…")
def cargar_secciones_256() -> gpd.GeoDataFrame:
    """Geometria de las 256 secciones del 29N para el mapa de priorizacion.

    Las 252 secciones oficiales usan su propia geometria; las 4 nuevas del
    29N (04042, 11044, 11045, 11046) reutilizan la geometria de su seccion
    de origen (columna `secc_id_origen` de cap12_priorizacion.csv), igual
    que hizo el capitulo 12 del informe: no existe un poligono oficial para
    ellas todavia.
    """
    secciones_252 = gpd.read_file(RUTA_SECCIONES_252)
    priorizacion = cargar_csv("cap12_priorizacion.csv")
    priorizacion = priorizacion.copy()
    priorizacion["secc_id"] = priorizacion["secc_id"].astype(str).str.zfill(5)
    priorizacion["secc_id_origen"] = priorizacion["secc_id_origen"].astype(str).str.zfill(5)
    secciones_252["secc_id"] = secciones_252["secc_id"].astype(str).str.zfill(5)

    geometria_por_origen = secciones_252.set_index("secc_id")["geometry"]
    gdf_256 = gpd.GeoDataFrame(
        priorizacion,
        geometry=priorizacion["secc_id_origen"].map(geometria_por_origen),
        crs=secciones_252.crs,
    )
    return gdf_256.to_crs(epsg=4326)


def geojson_secciones_256(columnas_extra: list[str] | None = None) -> dict:
    """Devuelve el GeoJSON (dict) de las 256 secciones con las columnas pedidas.

    pydeck necesita coordenadas en WGS84 (EPSG:4326) y un dict GeoJSON, no un
    GeoDataFrame directamente.
    """
    gdf = cargar_secciones_256()
    columnas = ["secc_id", "distrito", "barrio", "electores", "indice", "nivel",
                "motivo_principal", "nucleo_duro", "geometry"]
    if columnas_extra:
        columnas = columnas + [c for c in columnas_extra if c not in columnas]
    return gdf[columnas].__geo_interface__
