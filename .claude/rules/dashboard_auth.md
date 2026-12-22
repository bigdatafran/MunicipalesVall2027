---
paths:
  - "dashboard/lib/auth.py"
  - "dashboard/.streamlit/secrets.toml"
---
# Dashboard — autenticación

**Decisión deliberada:** el usuario pidió explícitamente un sistema de usuario/contraseña con
SQLite, en vez del `st.login()` con OIDC que recomienda por defecto la skill de Streamlit (ver
`references/authentication.md` de la skill `developing-with-streamlit`). Es una app interna
pequeña, sin proveedor de identidad corporativo (Google Workspace/Microsoft 365) ya montado, así
que se opta por un gate propio, pero hecho correctamente: contraseñas con **hash bcrypt**
(nunca en texto plano ni comparadas contra una cadena fija), una fila por usuario real en SQLite,
y gate en `st.session_state`, no una contraseña única compartida.

**Limitación aceptada:** esto no es autenticación federada (no hay MFA, ni recuperación de
contraseña automática, ni expiración de sesión por proveedor). Para esta app y esta audiencia
(un grupo pequeño y de confianza dentro del partido) se considera un compromiso razonable.

## Persistencia: Streamlit Community Cloud es efímero

Un usuario añadido solo dentro de la app (por ejemplo desde un hipotético panel de admin) se
perdería en el próximo reinicio o redespliegue del contenedor. Por eso la lista de usuarios
**vive en `st.secrets`**, no se edita desde la app:

- En local: `dashboard/.streamlit/secrets.toml` (gitignored).
- En Community Cloud: panel "Secrets" de la propia app (ahí sí es persistente, es parte de la
  configuración de la app, no del sistema de ficheros del contenedor).

Formato de `secrets.toml` (una tabla `[usuarios]`, claves = nombre de usuario, valores = hash
bcrypt de su contraseña):

```toml
[usuarios]
candidato = "$2b$12$ejemplodehashbcrypt........................"
secretario_organizacion = "$2b$12$otrohashbcrypt............."
```

El hash se genera una vez (fuera de la app, con un script auxiliar o con un REPL rápido:
`bcrypt.hashpw(b"la_contrasena", bcrypt.gensalt()).decode()`), nunca se guarda la contraseña en
claro en ningún sitio.

## `lib/auth.py`

1. `inicializar_bd(ruta_bd: Path) -> None`: crea (si no existe) una tabla `usuarios(usuario TEXT
   PRIMARY KEY, hash TEXT)` en SQLite, y la **sincroniza** en cada arranque de la app con
   `st.secrets["usuarios"]`: añade o actualiza (`INSERT OR REPLACE`) cada usuario de los secrets,
   y **borra de la tabla** cualquier fila cuyo usuario ya no esté en los secrets (`DELETE ...
   WHERE usuario NOT IN (...)`, o se vacía la tabla entera si no hay ningún usuario en los
   secrets). Es necesario borrar y no solo dejar de sembrar: si una fila vieja se quedara en
   SQLite con su hash, esa persona seguiría pudiendo entrar con su contraseña antigua aunque se
   la hubiera quitado de los Secrets. Los Secrets son la única fuente de verdad, sin
   migraciones manuales. La ruta de la base de datos es `dashboard/usuarios.db` (gitignored: se
   reconstruye siempre desde los secrets, nunca hace falta versionarla).
2. `verificar_credenciales(usuario: str, contrasena: str) -> bool`: busca el hash en SQLite y
   compara con `bcrypt.checkpw`. Si el usuario no existe, devuelve `False` sin revelar si el fallo
   es por usuario inexistente o contraseña incorrecta (mismo mensaje de error en el formulario).
3. `formulario_login() -> None`: pinta un `st.form` con usuario y contraseña
   (`type="password"`), botón "Entrar". Al enviarse, llama a `verificar_credenciales`; si es
   correcto, pone `st.session_state.autenticado = True` y `st.session_state.usuario_actual =
   usuario`, y hace `st.rerun()`. Si falla, `st.error("Usuario o contraseña incorrectos")`. Todo
   el formulario va dentro de la columna central de `st.columns([1, 2, 1])`: con
   `layout="wide"` (ver `dashboard_general.md`) un formulario sin esto se estira a todo el ancho
   de la pantalla, que queda feo en monitores grandes. En móvil las columnas vacías de los lados
   se apilan y desaparecen, así que el formulario ocupa el ancho disponible igual que antes.
4. Nunca se guarda la contraseña en claro en `st.session_state` ni se imprime en ningún log.
