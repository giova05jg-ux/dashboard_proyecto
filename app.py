import streamlit as st

st.set_page_config(
    page_title="F1 Analytics Dashboard",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── ESTILOS GLOBALES ────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Roboto', sans-serif;
}

/* Fondo general */
.stApp {
    background-color: #0f0f0f;
    color: #f2f2f2;
}

/* Quitar franja blanca superior */
header[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stToolbar"] {
    display: none !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

[data-testid="stStatusWidget"] {
    display: none !important;
}

/* Reducir espacio superior del contenido */
.block-container {
    padding-top: 2.2rem !important;
    padding-bottom: 2rem !important;
}

/* ───────────────── SIDEBAR ───────────────── */

[data-testid="stSidebar"] {
    background:
        radial-gradient(circle at top left, rgba(225, 6, 0, 0.13), transparent 28%),
        linear-gradient(180deg, #181818 0%, #111111 100%) !important;
    border-right: 1.5px solid rgba(225, 6, 0, 0.85);
    box-shadow: 8px 0 28px rgba(0, 0, 0, 0.45);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 3rem;
}

/* Título principal */
.sidebar-title {
    font-size: 23px;
    font-weight: 900;
    letter-spacing: 3px;
    margin-bottom: 8px;
    line-height: 1;
    background: linear-gradient(90deg, #ff1f1f 0%, #e10600 42%, #ff6b5f 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 20px rgba(225, 6, 0, 0.22);
}

/* Subtítulo */
.sidebar-sub {
    color: #a9adb7;
    font-size: 11px;
    letter-spacing: 1.8px;
    margin-bottom: 28px;
    text-transform: uppercase;
}

/* Separador */
.red-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent 0%, #e10600 12%, rgba(225, 6, 0, 0.5) 60%, transparent 100%);
    margin: 24px 0 26px 0;
}

/* Título navegación */
.nav-title {
    color: #d7d9df !important;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.7px;
    text-transform: uppercase;
    margin: 0 0 12px 0;
    padding-left: 2px;
}

/* Ocultar por completo el label nativo del radio */
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    min-height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* Evita que el texto del label se vea como botón */
[data-testid="stSidebar"] [data-testid="stRadio"] > label p {
    display: none !important;
}

/* Contenedor de opciones */
[data-testid="stSidebar"] [data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    gap: 10px !important;
}

/* Opción normal */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    min-height: 42px !important;
    padding: 11px 16px !important;
    margin: 0 !important;
    border-radius: 13px !important;
    border: 1px solid transparent !important;
    border-left: 3px solid transparent !important;
    background: transparent !important;
    color: #cfd2da !important;
    cursor: pointer !important;
    transition: all 0.22s ease !important;
    box-shadow: none !important;
}

/* Quitar círculo nativo */
[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
    display: none !important;
}

/* Texto de cada página */
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #d8dbe3 !important;
    font-size: 12.5px !important;
    font-weight: 800 !important;
    letter-spacing: 0.9px !important;
    text-transform: uppercase !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* Hover de páginas */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: linear-gradient(90deg, rgba(225, 6, 0, 0.16), rgba(255, 255, 255, 0.025)) !important;
    border-left: 3px solid rgba(225, 6, 0, 0.95) !important;
    border-color: rgba(225, 6, 0, 0.25) !important;
    transform: translateX(4px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.22);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover p {
    color: #ffffff !important;
}

/* Página activa */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[aria-checked="true"]) {
    background:
        linear-gradient(135deg, rgba(225, 6, 0, 0.26), rgba(255, 255, 255, 0.045)) !important;
    border-left: 4px solid #ff1a1a !important;
    border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-right: 1px solid rgba(225, 6, 0, 0.25) !important;
    border-bottom: 1px solid rgba(225, 6, 0, 0.2) !important;
    box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.08),
        0 12px 26px rgba(0, 0, 0, 0.35),
        0 0 16px rgba(225, 6, 0, 0.13);
    transform: translateX(2px);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[aria-checked="true"]) p {
    color: #ffffff !important;
    font-weight: 900 !important;
}

/* ───────────────── FILTROS ───────────────── */

.filters-title {
    color: #d7d9df;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 1.7px;
    text-transform: uppercase;
    margin-bottom: 18px;
}

/* Labels de filtros */
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] [data-testid="stSlider"] label {
    color: #d7d9df !important;
    font-size: 11px !important;
    font-weight: 800 !important;
    letter-spacing: 1.4px !important;
    text-transform: uppercase !important;
}

/* Selectbox / Multiselect cerrado */
[data-testid="stSidebar"] .stSelectbox > div > div,
[data-testid="stSidebar"] .stMultiSelect > div > div {
    background: linear-gradient(135deg, #181a1f 0%, #101115 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.11) !important;
    color: #dfe2ea !important;
    border-radius: 12px !important;
    box-shadow:
        inset 0 1px 0 rgba(255,255,255,0.05),
        0 8px 18px rgba(0,0,0,0.20) !important;
    transition: all 0.22s ease !important;
}

[data-testid="stSidebar"] .stSelectbox > div > div:hover,
[data-testid="stSidebar"] .stMultiSelect > div > div:hover {
    border: 1px solid rgba(225, 6, 0, 0.85) !important;
    box-shadow:
        0 0 0 1px rgba(225, 6, 0, 0.25),
        0 10px 24px rgba(0,0,0,0.32) !important;
}

/* Texto dentro del select */
[data-testid="stSidebar"] .stSelectbox div,
[data-testid="stSidebar"] .stMultiSelect div {
    color: #dfe2ea !important;
}

/* Popover */
div[data-baseweb="popover"] {
    background: transparent !important;
}

div[data-baseweb="popover"] ul {
    background: #f6f7f9 !important;
    border: 1px solid rgba(225, 6, 0, 0.35) !important;
    border-radius: 14px !important;
    box-shadow: 0 18px 38px rgba(0,0,0,0.38) !important;
    padding: 6px !important;
}

/* Opciones desplegadas */
div[data-baseweb="popover"] li {
    color: #343944 !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    transition: all 0.18s ease !important;
}

/* Hover opción */
div[data-baseweb="popover"] li:hover {
    background: linear-gradient(90deg, rgba(225, 6, 0, 0.22), rgba(225, 6, 0, 0.06)) !important;
    color: #f2f2f2 !important;
}

/* Tags multiselect */
[data-testid="stSidebar"] span[data-baseweb="tag"] {
    background: rgba(225, 6, 0, 0.20) !important;
    border: 1px solid rgba(225, 6, 0, 0.55) !important;
    color: #ffffff !important;
    border-radius: 8px !important;
}

/* Slider */
[data-testid="stSidebar"] div[data-baseweb="slider"] [role="presentation"] > div:first-child {
    background: #353842 !important;
}

[data-testid="stSidebar"] div[data-baseweb="slider"] [role="presentation"] > div:nth-child(3) {
    background: linear-gradient(90deg, #00d66b 0%, #ff4b4b 100%) !important;
}

/* Thumb izquierdo */
[data-testid="stSidebar"] div[data-baseweb="slider"] div[role="slider"]:first-of-type {
    background: #00c853 !important;
    border: 2px solid #00ff7b !important;
    box-shadow: 0 0 12px rgba(0, 255, 123, 0.55) !important;
    width: 19px !important;
    height: 19px !important;
}

/* Thumb derecho tipo bandera cuadros */
[data-testid="stSidebar"] div[data-baseweb="slider"] div[role="slider"]:last-of-type {
    background: repeating-conic-gradient(#ffffff 0% 25%, #161616 0% 50%) 0 0 / 8px 8px !important;
    border: 2px solid #ffffff !important;
    box-shadow: 0 0 12px rgba(255,255,255,0.42) !important;
    width: 19px !important;
    height: 19px !important;
}

/* ───────────────── COMPONENTES GLOBALES ───────────────── */

.page-header {
    background:
        linear-gradient(135deg, rgba(255,255,255,0.035) 0%, rgba(255,255,255,0.012) 100%),
        #151515;
    border: 1px solid rgba(255,255,255,0.045);
    border-bottom: 1px solid transparent;
    border-image: linear-gradient(90deg, #e10600, rgba(225,6,0,0.25), transparent) 1;
    border-radius: 18px;
    padding: 24px 28px;
    margin-bottom: 28px;
    box-shadow:
        inset 0 1px 0 rgba(255,255,255,0.045),
        0 16px 30px rgba(0,0,0,0.26);
}

.page-breadcrumb {
    font-size: 11px;
    color: #ff2b2b;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    font-weight: 800;
    margin-bottom: 10px;
}

.page-title {
    font-size: 30px;
    font-weight: 900;
    color: #ffffff;
    letter-spacing: 3px;
    line-height: 1.1;
}

.kpi-card {
    background:
        linear-gradient(180deg, rgba(255,255,255,0.045) 0%, rgba(255,255,255,0.018) 100%),
        #171717;
    border: 1px solid rgba(255,255,255,0.08);
    border-top: 3px solid transparent;
    border-image: linear-gradient(90deg, #e10600, #ff4b4b, rgba(225,6,0,0.2)) 1;
    border-radius: 16px;
    padding: 24px 18px;
    text-align: center;
    box-shadow:
        inset 0 1px 0 rgba(255,255,255,0.045),
        0 14px 28px rgba(0,0,0,0.24);
}

.kpi-value {
    font-size: 38px;
    font-weight: 900;
    color: #ffffff;
    font-variant-numeric: tabular-nums;
    line-height: 1;
}

.kpi-label {
    font-size: 12px;
    color: #c8cbd3;
    letter-spacing: 1.4px;
    margin-top: 10px;
    text-transform: uppercase;
    font-weight: 700;
}

.kpi-sub {
    font-size: 11px;
    color: #8d929c;
    margin-top: 8px;
}

.section-title {
    font-size: 20px;
    font-weight: 900;
    color: #ffffff;
    letter-spacing: 1px;
    margin-bottom: 6px;
}

.section-sub {
    font-size: 13px;
    color: #9da2ad;
    margin-bottom: 16px;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #111111;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #e10600, #5b0000);
    border-radius: 999px;
}

/* Botones */
.stButton > button {
    background: linear-gradient(90deg, #e10600, #ff3434) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 800 !important;
    letter-spacing: 1px !important;
}

.stButton > button:hover {
    filter: brightness(1.12);
    box-shadow: 0 0 18px rgba(225, 6, 0, 0.32);
}

</style>
""", unsafe_allow_html=True)


# ─── CARGA DE DATOS ───────────────────────────────────────────────────────────
@st.cache_data
def cargar_datos():
    import pandas as pd
    import numpy as np
    import os

    carpeta = "DatosF1"
    archivos = [f for f in os.listdir(carpeta) if f.endswith(".csv")]

    tablas = {}
    for archivo in archivos:
        nombre = archivo.replace(".csv", "")
        tablas[nombre] = pd.read_csv(os.path.join(carpeta, archivo))

    for nombre, df in tablas.items():
        df.replace("\\N", np.nan, inplace=True)

    tablas["results"]["position"] = pd.to_numeric(
        tablas["results"]["position"], errors="coerce"
    )
    tablas["results"]["grid"] = pd.to_numeric(
        tablas["results"]["grid"], errors="coerce"
    )
    tablas["results"]["points"] = pd.to_numeric(
        tablas["results"]["points"], errors="coerce"
    )

    tablas["qualifying"]["position"] = pd.to_numeric(
        tablas["qualifying"]["position"], errors="coerce"
    )

    tablas["drivers"]["driver_name"] = (
        tablas["drivers"]["forename"] + " " + tablas["drivers"]["surname"]
    )

    return tablas


tablas = cargar_datos()


# ─── TABLA MAESTRA ────────────────────────────────────────────────────────────
@st.cache_data
def construir_master(_tablas):
    results = _tablas["results"]
    races = _tablas["races"]
    circuits = _tablas["circuits"]
    drivers = _tablas["drivers"]
    constructors = _tablas["constructors"]
    status = _tablas["status"]

    df = (
        results
        .merge(
            races[["raceId", "year", "circuitId", "name"]].rename(
                columns={"name": "race_name"}
            ),
            on="raceId",
            how="left"
        )
        .merge(
            circuits[["circuitId", "name", "country", "lat", "lng"]].rename(
                columns={"name": "circuit_name"}
            ),
            on="circuitId",
            how="left"
        )
        .merge(
            drivers[["driverId", "driver_name", "nationality"]].rename(
                columns={"nationality": "driver_nationality"}
            ),
            on="driverId",
            how="left"
        )
        .merge(
            constructors[["constructorId", "name", "nationality"]].rename(
                columns={
                    "name": "constructor_name",
                    "nationality": "constructor_nationality"
                }
            ),
            on="constructorId",
            how="left"
        )
        .merge(
            status[["statusId", "status"]],
            on="statusId",
            how="left"
        )
    )

    df["is_win"] = (df["position"] == 1).astype(int)
    df["is_podium"] = (df["position"] <= 3).astype(int)

    return df


df_master = construir_master(tablas)


# ─── OPCIONES DE NAVEGACIÓN ───────────────────────────────────────────────────
NAV_OPCIONES = [
    "Resumen Ejecutivo",
    "Pilotos",
    "Escuderías",
    "Clasificación vs Resultado",
    "Circuitos",
    "Hallazgos",
]


# ─── SIDEBAR ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<div class="sidebar-title">F1 ANALYTICS</div>',
        unsafe_allow_html=True
    )

    años_disponibles = sorted(tablas["races"]["year"].dropna().unique().astype(int))
    año_min = min(años_disponibles)
    año_max = max(años_disponibles)

    st.markdown(
        f'<div class="sidebar-sub">DASHBOARD · {año_min}–{año_max}</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="nav-title">NAVEGACIÓN</div>',
        unsafe_allow_html=True
    )

    pagina = st.radio(
        label="",
        options=NAV_OPCIONES,
        index=0,
        key="main_navigation",
        label_visibility="collapsed"
    )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)


# ─── ENRUTAMIENTO ─────────────────────────────────────────────────────────────
if pagina == "Resumen Ejecutivo":
    from vistas.p1_resumen import mostrar
    mostrar(df_master, tablas)

elif pagina == "Pilotos":
    from vistas.p2_pilotos import mostrar
    mostrar(df_master, tablas)

elif pagina == "Escuderías":
    from vistas.p3_escuderias import mostrar
    mostrar(df_master, tablas)

elif pagina == "Clasificación vs Resultado":
    from vistas.p4_clasificacion import mostrar
    mostrar(df_master, tablas)

elif pagina == "Circuitos":
    from vistas.p5_circuitos import mostrar
    mostrar(df_master, tablas)

elif pagina == "Hallazgos":
    from vistas.p6_hallazgos import mostrar
    mostrar(df_master, tablas)