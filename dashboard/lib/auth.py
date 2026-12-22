"""Autenticacion del dashboard: usuario/contrasena con SQLite + bcrypt.

La lista de usuarios vive en st.secrets (en Cloud, el panel "Secrets" de la
app), no en la base de datos: la base de datos se reconstruye desde los
secrets en cada arranque, asi que sobrevive a los reinicios del contenedor.
Ver .claude/rules/dashboard_auth.md para el porque de este diseno.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import bcrypt
import streamlit as st

RUTA_BD = Path(__file__).resolve().parents[1] / "usuarios.db"


def _conectar(ruta_bd: Path = RUTA_BD) -> sqlite3.Connection:
    conexion = sqlite3.connect(ruta_bd)
    conexion.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT PRIMARY KEY, hash TEXT NOT NULL)"
    )
    return conexion


def inicializar_bd(ruta_bd: Path = RUTA_BD) -> None:
    """Sincroniza la tabla de usuarios con st.secrets['usuarios'].

    Se llama en cada arranque de la app. Los secrets son la unica fuente de
    verdad: un usuario que ya no este ahi se borra de la base de datos (no
    basta con dejar de sembrarlo, porque su fila y su hash antiguo seguirian
    permitiendo entrar con la contrasena vieja).
    """
    usuarios_secretos = dict(st.secrets.get("usuarios", {}))
    with _conectar(ruta_bd) as conexion:
        for usuario, hash_bcrypt in usuarios_secretos.items():
            conexion.execute(
                "INSERT OR REPLACE INTO usuarios (usuario, hash) VALUES (?, ?)",
                (usuario, hash_bcrypt),
            )
        if usuarios_secretos:
            marcadores = ", ".join("?" for _ in usuarios_secretos)
            conexion.execute(
                f"DELETE FROM usuarios WHERE usuario NOT IN ({marcadores})",
                tuple(usuarios_secretos.keys()),
            )
        else:
            conexion.execute("DELETE FROM usuarios")


def verificar_credenciales(usuario: str, contrasena: str, ruta_bd: Path = RUTA_BD) -> bool:
    """Comprueba usuario/contrasena contra el hash bcrypt guardado."""
    with _conectar(ruta_bd) as conexion:
        fila = conexion.execute(
            "SELECT hash FROM usuarios WHERE usuario = ?", (usuario,)
        ).fetchone()
    if fila is None:
        return False
    hash_guardado = fila[0]
    return bcrypt.checkpw(contrasena.encode("utf-8"), hash_guardado.encode("utf-8"))


def formulario_login() -> None:
    """Pinta el formulario de acceso. No devuelve nada: actualiza session_state.

    Centrado en una columna estrecha: con `layout="wide"` (ver streamlit_app.py),
    sin esto el formulario se estiraria a todo el ancho de la pantalla. En
    movil las columnas vacias de los lados simplemente desaparecen al apilarse,
    asi que el formulario sigue ocupando el ancho disponible igual que antes.
    """
    _, columna_centro, _ = st.columns([1, 2, 1])
    with columna_centro:
        st.title("Análisis electoral Valladolid 2027", icon=":material/how_to_vote:")
        st.caption("Documento interno – Confidencial")
        with st.form("formulario_login"):
            usuario = st.text_input("Usuario")
            contrasena = st.text_input("Contraseña", type="password")
            enviado = st.form_submit_button("Entrar", width="stretch")
    if enviado:
        if verificar_credenciales(usuario, contrasena):
            st.session_state.autenticado = True
            st.session_state.usuario_actual = usuario
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos.")


def requerir_login() -> None:
    """Gate principal: siembra la BD, muestra el login si hace falta y para la app."""
    inicializar_bd()
    if not st.session_state.get("autenticado", False):
        formulario_login()
        st.stop()
