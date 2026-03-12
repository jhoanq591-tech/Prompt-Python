"""
=============================================================================
SISTEMA DE GESTIÓN DE INVENTARIO — Streamlit Edition
=============================================================================
Descripción:
    Aplicación web de gestión de inventario con interfaz gráfica (Streamlit)
    y base de datos local (SQLite3). Todos los datos se guardan en el archivo
    'inventario.bd' que se crea automáticamente al primer arranque.

Cómo correr (con hot reload activo):
    streamlit run inventario_streamlit.py

Dependencias:
    pip install streamlit pandas
=============================================================================
"""

import streamlit as st
import sqlite3
import pandas as pd


# =============================================================================
# CONFIGURACIÓN DE PÁGINA
# Debe ser la primera instrucción de Streamlit en el archivo
# =============================================================================
st.set_page_config(
    page_title="Gestión de Inventario",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =============================================================================
# ESTILOS CSS PERSONALIZADOS
# Se importa la fuente DM Sans desde Google Fonts y se definen los estilos
# para encabezado, métricas, botones e inputs
# =============================================================================
st.markdown("""
<style>
/* Importar fuente DM Sans desde Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* Aplicar fuente a toda la app */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Fondo principal */
.stApp { background-color: #F8FAFC; }

/* ── Encabezado con gradiente azul ── */
.header-box {
    background: linear-gradient(135deg, #1E40AF 0%, #3B82F6 100%);
    border-radius: 16px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 8px 32px rgba(59, 130, 246, 0.25);
}
.header-box h1 { color: white; margin: 0; font-size: 1.9rem; font-weight: 700; }
.header-box p  { color: #BFDBFE; margin: 6px 0 0; font-size: 0.9rem; }

/* ── Tarjetas de métricas ── */
.metric-card {
    background: white;
    border-radius: 12px;
    padding: 20px 24px;
    box-shadow: 0 1px 8px rgba(0, 0, 0, 0.07);
    border-left: 4px solid #3B82F6;
    height: 100%;
}
.metric-card.alert { border-left-color: #EF4444; }
.metric-card.ok    { border-left-color: #22C55E; }
.metric-card.money { border-left-color: #F59E0B; }
.metric-num   {
    font-size: 2rem;
    font-weight: 700;
    color: #1E293B;
    line-height: 1;
}
.metric-label {
    font-size: 0.8rem;
    color: #64748B;
    margin-top: 4px;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

/* ── Botones con efecto hover ── */
.stButton > button {
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.2s ease !important;
    border: none !important;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
}

/* ── Sidebar con fondo blanco ── */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

/* ── Separadores ── */
hr { border: none; border-top: 1px solid #E2E8F0; margin: 16px 0; }

/* ── Inputs redondeados ── */
.stTextInput input, .stNumberInput input {
    border-radius: 8px !important;
    border: 1.5px solid #E2E8F0 !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextInput input:focus, .stNumberInput input:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
}
</style>
""", unsafe_allow_html=True)


# =============================================================================
# CAPA DE DATOS — SQLite3
# Todas las funciones de base de datos están agrupadas aquí.
# El archivo 'inventario.bd' se crea automáticamente si no existe.
# =============================================================================
DB_FILE = "inventario.bd"   # Nombre del archivo de base de datos


def get_conn():
    """
    Retorna una conexión al archivo inventario.bd.
    SQLite crea el archivo automáticamente si no existe.
    """
    return sqlite3.connect(DB_FILE)


def init_db():
    """
    Crea la tabla 'productos' dentro de inventario.bd si no existe.
    Se ejecuta cada vez que arranca la app de forma segura gracias a
    'CREATE TABLE IF NOT EXISTS'.
    """
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre    TEXT    NOT NULL,
                precio    REAL    NOT NULL,
                cantidad  INTEGER NOT NULL,
                stock_min INTEGER NOT NULL
            )
        """)


def db_agregar(nombre, precio, cantidad, stock_min):
    """
    Inserta un nuevo producto en inventario.bd.

    Parámetros:
        nombre    (str):   Nombre del producto
        precio    (float): Precio en COP
        cantidad  (int):   Unidades disponibles
        stock_min (int):   Nivel mínimo de stock antes de alertar
    """
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO productos (nombre, precio, cantidad, stock_min) VALUES (?,?,?,?)",
            (nombre, precio, cantidad, stock_min)
        )


def db_actualizar(id_, nombre, precio, cantidad, stock_min):
    """
    Actualiza todos los campos de un producto existente por su ID.

    Parámetros:
        id_       (int):   ID del producto a modificar
        nombre    (str):   Nuevo nombre
        precio    (float): Nuevo precio en COP
        cantidad  (int):   Nueva cantidad disponible
        stock_min (int):   Nuevo stock mínimo
    """
    with get_conn() as conn:
        conn.execute(
            "UPDATE productos SET nombre=?, precio=?, cantidad=?, stock_min=? WHERE id=?",
            (nombre, precio, cantidad, stock_min, id_)
        )


def db_eliminar(id_):
    """
    Elimina un producto de inventario.bd por su ID.

    Parámetros:
        id_ (int): ID del producto a eliminar
    """
    with get_conn() as conn:
        conn.execute("DELETE FROM productos WHERE id=?", (id_,))


def db_todos():
    """
    Retorna todos los productos de inventario.bd como DataFrame de pandas.
    Ordenados alfabéticamente por nombre.
    """
    with get_conn() as conn:
        return pd.read_sql(
            "SELECT id, nombre, precio, cantidad, stock_min FROM productos ORDER BY nombre",
            conn
        )


def db_stock_bajo():
    """
    Retorna los productos cuya cantidad actual es menor o igual al stock mínimo.
    Estos son los productos que necesitan reabastecimiento urgente.
    """
    with get_conn() as conn:
        return pd.read_sql(
            """SELECT id, nombre, precio, cantidad, stock_min
               FROM productos
               WHERE cantidad <= stock_min
               ORDER BY cantidad ASC""",
            conn
        )


# =============================================================================
# INICIALIZACIÓN DE LA BASE DE DATOS
# Se ejecuta al arrancar la app. Crea inventario.bd y la tabla si no existen.
# =============================================================================
init_db()


# =============================================================================
# ESTADO DE SESIÓN (st.session_state)
# Streamlit re-ejecuta el script completo en cada interacción del usuario.
# session_state permite conservar valores entre esas re-ejecuciones.
# =============================================================================
# Valores por defecto del estado de sesión
defaults = {
    "edit_id":       None,   # ID del producto en edición (None = modo agregar)
    "edit_nombre":   "",     # Nombre cargado en el formulario de edición
    "edit_precio":   0.0,    # Precio cargado en el formulario de edición
    "edit_cantidad": 0,      # Cantidad cargada en el formulario de edición
    "edit_stock":    0,      # Stock mínimo cargado en el formulario de edición
    "show_alert":    False,  # Controla si se muestra la sección de alertas
}

# Solo inicializa los valores que aún no existen en session_state
for clave, valor in defaults.items():
    if clave not in st.session_state:
        st.session_state[clave] = valor


# =============================================================================
# ENCABEZADO PRINCIPAL
# =============================================================================
st.markdown("""
<div class="header-box">
    <h1>📦 Sistema de Gestión de Inventario</h1>
    <p>Precios en COP &nbsp;·&nbsp; Datos guardados en <strong>inventario.bd</strong> &nbsp;·&nbsp; Hot reload activo</p>
</div>
""", unsafe_allow_html=True)


# =============================================================================
# MÉTRICAS EN TIEMPO REAL
# Se consulta la base de datos en cada carga para mostrar datos actualizados
# =============================================================================
df_todos = db_todos()    # Todos los productos
df_bajo  = db_stock_bajo()  # Solo productos con stock bajo

total_productos  = len(df_todos)
total_stock_bajo = len(df_bajo)
productos_ok     = total_productos - total_stock_bajo
# Valor total del inventario = suma de (precio × cantidad) de todos los productos
valor_inventario = (df_todos["precio"] * df_todos["cantidad"]).sum() if not df_todos.empty else 0

# Mostrar 4 métricas en columnas
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-num">{total_productos}</div>
        <div class="metric-label">Total de Productos</div>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card alert">
        <div class="metric-num" style="color:#EF4444">{total_stock_bajo}</div>
        <div class="metric-label">Stock Bajo ⚠️</div>
    </div>""", unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card ok">
        <div class="metric-num" style="color:#22C55E">{productos_ok}</div>
        <div class="metric-label">Productos OK ✅</div>
    </div>""", unsafe_allow_html=True)

with col4:
    valor_fmt = f"$ {valor_inventario:,.0f}"
    st.markdown(f"""
    <div class="metric-card money">
        <div class="metric-num" style="color:#F59E0B;font-size:1.35rem">{valor_fmt}</div>
        <div class="metric-label">Valor del Inventario</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# =============================================================================
# SIDEBAR — FORMULARIO CRUD
# El sidebar cambia entre modo "Agregar" y modo "Editar" según session_state
# =============================================================================
with st.sidebar:
    # Determina si estamos editando un producto existente
    es_edicion  = st.session_state.edit_id is not None
    titulo_form = "✏️ Editar Producto" if es_edicion else "➕ Nuevo Producto"

    st.markdown(f"### {titulo_form}")
    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Campos del formulario ──────────────────────────────────────────────
    # En modo edición se pre-cargan con los valores del producto seleccionado
    nombre = st.text_input(
        "Nombre del producto *",
        value=st.session_state.edit_nombre,
        placeholder="Ej: Arroz Diana 500g"
    )
    precio = st.number_input(
        "Precio (COP) *",
        min_value=0.0,
        value=float(st.session_state.edit_precio),
        step=100.0,
        format="%.0f"
    )
    cantidad = st.number_input(
        "Cantidad disponible *",
        min_value=0,
        value=int(st.session_state.edit_cantidad),
        step=1
    )
    stock_min = st.number_input(
        "Stock mínimo *",
        min_value=0,
        value=int(st.session_state.edit_stock),
        step=1
    )

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── MODO AGREGAR: botón para crear nuevo producto ──────────────────────
    if not es_edicion:
        if st.button("➕  Agregar Producto", use_container_width=True, type="primary"):
            # Validación: el nombre no puede estar vacío
            if not nombre.strip():
                st.error("El nombre del producto no puede estar vacío.")
            else:
                db_agregar(nombre.strip(), precio, cantidad, stock_min)
                st.success(f"✅ '{nombre}' guardado en inventario.bd")
                st.rerun()  # Recarga la app para mostrar el nuevo producto

    # ── MODO EDITAR: botones para guardar cambios o cancelar ──────────────
    else:
        col_guardar, col_cancelar = st.columns(2)

        with col_guardar:
            if st.button("💾 Guardar", use_container_width=True, type="primary"):
                if not nombre.strip():
                    st.error("El nombre no puede estar vacío.")
                else:
                    db_actualizar(
                        st.session_state.edit_id,
                        nombre.strip(), precio, cantidad, stock_min
                    )
                    st.success(f"✅ '{nombre}' actualizado en inventario.bd")
                    # Limpia el estado de edición y vuelve al modo agregar
                    for clave, valor in defaults.items():
                        st.session_state[clave] = valor
                    st.rerun()

        with col_cancelar:
            if st.button("✖ Cancelar", use_container_width=True):
                # Cancela la edición sin guardar cambios
                for clave, valor in defaults.items():
                    st.session_state[clave] = valor
                st.rerun()

    st.markdown("---")

    # ── BOTÓN DE ALERTA DE STOCK BAJO ─────────────────────────────────────
    # Alterna la visibilidad de la sección de alertas en el panel principal
    label_alerta = "🔕  Ocultar Alertas" if st.session_state.show_alert else "⚠️  Ver Stock Bajo"
    if st.button(label_alerta, use_container_width=True):
        st.session_state.show_alert = not st.session_state.show_alert
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("💾 Base de datos: **inventario.bd**")
    st.caption("* Campos obligatorios")


# =============================================================================
# PANEL PRINCIPAL — SECCIÓN DE ALERTAS DE STOCK BAJO
# Solo se muestra si el usuario activó la vista de alertas
# =============================================================================
if st.session_state.show_alert:
    st.markdown("### ⚠️ Productos con Stock Bajo")

    if df_bajo.empty:
        # No hay productos en alerta
        st.success("🎉 ¡Todos los productos tienen stock suficiente!")
    else:
        # Prepara la tabla de alertas con columna de déficit calculado
        df_alerta = df_bajo.copy()
        df_alerta["déficit"] = df_alerta["stock_min"] - df_alerta["cantidad"]
        df_alerta["precio"]  = df_alerta["precio"].apply(lambda x: f"$ {x:,.0f}")
        df_alerta = df_alerta.rename(columns={
            "id":       "ID",
            "nombre":   "Producto",
            "precio":   "Precio (COP)",
            "cantidad": "Cantidad Actual",
            "stock_min":"Stock Mínimo",
            "déficit":  "Déficit"
        })
        st.dataframe(
            df_alerta[["ID", "Producto", "Precio (COP)", "Cantidad Actual", "Stock Mínimo", "Déficit"]],
            use_container_width=True,
            hide_index=True,
        )
        st.warning(f"Se encontraron **{len(df_bajo)}** productos que necesitan reabastecimiento.")

    st.markdown("---")


# =============================================================================
# PANEL PRINCIPAL — TABLA DE INVENTARIO COMPLETO
# =============================================================================
st.markdown("### 📋 Inventario Completo")

if df_todos.empty:
    # Mensaje cuando no hay productos registrados
    st.info("No hay productos registrados aún. Agrega tu primer producto desde el panel izquierdo.")
else:
    # Prepara los datos para mostrar con formato y columna de estado
    df_display = df_todos.copy()
    df_display["precio"] = df_display["precio"].apply(lambda x: f"$ {x:,.0f}")
    df_display["estado"] = df_display.apply(
        # Marca como "Stock bajo" si cantidad <= stock_min
        lambda r: "⚠️ Stock bajo" if r["cantidad"] <= r["stock_min"] else "✅ OK",
        axis=1
    )
    df_display = df_display.rename(columns={
        "id":       "ID",
        "nombre":   "Producto",
        "precio":   "Precio (COP)",
        "cantidad": "Cantidad",
        "stock_min":"Stock Mín.",
        "estado":   "Estado"
    })

    # Muestra la tabla completa del inventario
    st.dataframe(
        df_display[["ID", "Producto", "Precio (COP)", "Cantidad", "Stock Mín.", "Estado"]],
        use_container_width=True,
        hide_index=True,
    )

    # =========================================================================
    # SECCIÓN EDITAR / ELIMINAR
    # Usa un selectbox con formato "ID — Nombre" para seleccionar el producto.
    # Nunca se usa number_input para evitar confusión al presionar Enter.
    # =========================================================================
    st.markdown("#### Editar o Eliminar un Producto")

    # Construye el diccionario de opciones: "ID — Nombre" → ID numérico
    opciones = {
        f"{int(row['id'])} — {row['nombre']}": int(row['id'])
        for _, row in df_todos.iterrows()
    }

    col_sel, col_editar, col_eliminar = st.columns([2, 1, 1])

    with col_sel:
        # Selector desplegable con todos los productos disponibles
        seleccion = st.selectbox(
            "Selecciona un producto",
            options=list(opciones.keys()),
            label_visibility="collapsed",
            placeholder="— Selecciona un producto —",
            index=None
        )

    # ID seleccionado (None si no hay selección)
    id_accion = opciones[seleccion] if seleccion else None

    with col_editar:
        if st.button("✏️  Editar", use_container_width=True):
            if id_accion is None:
                st.warning("Selecciona un producto primero.")
            else:
                # Carga los datos del producto en el formulario del sidebar
                fila = df_todos[df_todos["id"] == id_accion].iloc[0]
                st.session_state.edit_id       = int(fila["id"])
                st.session_state.edit_nombre   = fila["nombre"]
                st.session_state.edit_precio   = float(fila["precio"])
                st.session_state.edit_cantidad = int(fila["cantidad"])
                st.session_state.edit_stock    = int(fila["stock_min"])
                st.rerun()

    with col_eliminar:
        if st.button("🗑️  Eliminar", use_container_width=True):
            if id_accion is None:
                st.warning("Selecciona un producto primero.")
            else:
                nombre_del = df_todos[df_todos["id"] == id_accion].iloc[0]["nombre"]
                db_eliminar(id_accion)
                st.success(f"🗑️ '{nombre_del}' eliminado de inventario.bd")
                st.rerun()
