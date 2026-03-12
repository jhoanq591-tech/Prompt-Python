# 📦 Sistema de Gestión de Inventario

Aplicación web de gestión de inventario desarrollada en **Python**, con interfaz gráfica construida en **Streamlit** y base de datos local **SQLite3**. Todos los datos se guardan persistentemente en el archivo `inventario.bd`.

---

## 🖥️ Vista General

La aplicación cuenta con:
- Panel lateral izquierdo (sidebar) para agregar y editar productos
- Panel principal con métricas en tiempo real y tabla del inventario completo
- Sistema de alertas para identificar productos con stock bajo
- Hot reload: los cambios en el código se reflejan automáticamente en el navegador

---

## ⚙️ Requisitos del Sistema

- Windows 10 / 11
- Python **3.10 o superior**
- Conexión a internet (solo para la instalación inicial de dependencias)

---

## 📦 Dependencias

| Librería | Versión mínima | Uso |
|----------|---------------|-----|
| `streamlit` | >= 1.30 | Interfaz gráfica web |
| `pandas` | >= 2.0 | Manejo y visualización de datos |
| `sqlite3` | Incluida en Python | Base de datos local embebida |

---

## 🚀 Instalación paso a paso

### 1. Instalar Python

Descarga Python desde [python.org/downloads](https://python.org/downloads) e instálalo.

> ⚠️ Durante la instalación marca la casilla **"Add Python to PATH"**

Verifica la instalación abriendo una terminal y ejecutando:
```bash
python --version
```

---

### 2. Ubicar el proyecto

Copia los archivos del proyecto en una carpeta local, por ejemplo:
```
C:\Proyectos\Inventario\
```

> ⚠️ **IMPORTANTE — No uses OneDrive ni carpetas sincronizadas en la nube**
>
> SQLite3 puede corromperse si el archivo `inventario.bd` es sincronizado por OneDrive, Google Drive u otro servicio mientras la aplicación está en uso. Guarda siempre el proyecto en una ruta local como `C:\Proyectos\` o `C:\Users\TuUsuario\Proyectos\`.

La estructura de carpetas debe quedar así:
```
Inventario/
├── .streamlit/
│   └── config.toml        ← configuración del tema visual
├── inventario_streamlit.py ← código principal
└── inventario.bd           ← se crea automáticamente al correr
```

---

### 3. Instalar las dependencias

Abre una terminal dentro de la carpeta del proyecto y ejecuta:
```bash
pip install streamlit pandas
```

---

### 4. Configurar el tema visual

Crea la carpeta `.streamlit` dentro del proyecto y dentro de ella el archivo `config.toml` con el siguiente contenido:

```toml
[theme]
base = "light"
primaryColor = "#2563EB"
backgroundColor = "#F8FAFC"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#1F2937"
```

Esto garantiza que la app se vea con fondo blanco en cualquier computador, independientemente del tema del sistema operativo o del navegador.

---

### 5. Correr la aplicación

Abre una terminal dentro de la carpeta del proyecto y ejecuta:
```bash
streamlit run inventario_streamlit.py
```

La aplicación se abrirá automáticamente en el navegador en:
```
http://localhost:8501
```

> ⚠️ **Nunca uses el botón ▶ Run de VS Code** para correr archivos de Streamlit.
> Ese botón ejecuta el archivo como Python normal y produce errores.
> Siempre usa el comando `streamlit run` desde la terminal integrada (`Ctrl+J`).

---

## 📋 Funcionalidades del Sistema

### ➕ Agregar Producto
Desde el panel lateral izquierdo, completa todos los campos y haz clic en **Agregar Producto**:
- **Nombre del producto**: texto descriptivo del artículo
- **Precio (COP)**: precio en pesos colombianos
- **Cantidad disponible**: unidades actuales en inventario
- **Stock mínimo**: nivel mínimo antes de generar alerta de reabastecimiento

### ✏️ Editar Producto
1. En la sección **"Editar o Eliminar un Producto"**, despliega el selector y elige el producto por nombre
2. Haz clic en **Editar** — los datos se cargan automáticamente en el formulario del sidebar
3. Modifica los campos que necesites y haz clic en **Guardar**
4. Para cancelar sin guardar, haz clic en **Cancelar**

### 🗑️ Eliminar Producto
1. Selecciona el producto del desplegable (formato: `ID — Nombre`)
2. Haz clic en **Eliminar**
3. El producto se borra permanentemente de `inventario.bd`

### ⚠️ Alerta de Stock Bajo
Haz clic en el botón **Ver Stock Bajo** en el sidebar para mostrar únicamente los productos cuya cantidad actual es **menor o igual al stock mínimo** definido. La tabla muestra el déficit calculado (stock_min - cantidad) para facilitar las decisiones de reabastecimiento. Haz clic nuevamente en **Ocultar Alertas** para cerrar la sección.

---

## 📊 Métricas en Tiempo Real

La parte superior de la app muestra siempre actualizado:

| Métrica | Descripción |
|---------|-------------|
| **Total de Productos** | Número total de productos registrados en inventario |
| **Stock Bajo** | Cantidad de productos que necesitan reabastecimiento |
| **Productos OK** | Cantidad de productos con stock suficiente |
| **Valor del Inventario** | Suma total de (precio × cantidad) de todos los productos en COP |

---

## 🗄️ Base de Datos

Toda la información se almacena en el archivo **`inventario.bd`** (SQLite3) que se crea automáticamente en la misma carpeta del proyecto la primera vez que se ejecuta la aplicación.

Estructura de la tabla `productos`:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INTEGER | Identificador único autoincremental (clave primaria) |
| `nombre` | TEXT | Nombre del producto |
| `precio` | REAL | Precio en pesos colombianos (COP) |
| `cantidad` | INTEGER | Unidades disponibles en inventario |
| `stock_min` | INTEGER | Nivel mínimo de stock antes de generar alerta |

---

## 🔄 Hot Reload

Con la app corriendo, cualquier cambio guardado en `inventario_streamlit.py` se refleja automáticamente en el navegador sin necesidad de reiniciar. Ideal para desarrollo y personalización.

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Rol |
|------------|---------|-----|
| Python | 3.10+ | Lenguaje principal |
| Streamlit | >= 1.30 | Interfaz gráfica web con hot reload |
| SQLite3 | Incluida en Python | Base de datos local embebida |
| Pandas | >= 2.0 | Lectura y manipulación de datos tabulares |

---

## 👨‍💻 Chat IA (Claude.ai)

https://claude.ai/share/97722a6e-bb5c-4192-9ae5-3f30ef5b41db
