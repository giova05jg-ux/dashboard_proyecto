import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import pandas as pd

# ── Colores globales ──────────────────────────────────────────────────────────
ROJO    = "#e10600"
FONDO   = "#0f0f0f"
CARD    = "#17191c"
CARD_2  = "#1b1e22"
TEXTO   = "#f0f0f0"
GRIS    = "#9fa6ad"
GRIS_2  = "#7f8790"
BLANCO  = "#ffffff"
AZUL    = "#0088ff"

PLOTLY_LAYOUT = dict(
    paper_bgcolor=CARD,
    plot_bgcolor=CARD,
    font=dict(family="Roboto", color=TEXTO, size=12),
    margin=dict(l=16, r=16, t=40, b=16),
    colorway=[ROJO, "#ff6b6b", "#ff9e9e", "#ffd0d0",
              "#ffffff", "#aaaaaa", "#666666"],
)

# ── Mapeo de nacionalidades a códigos de bandera (emoji unicode flags) ─────────
NAT_TO_FLAG = {
    "British":      "🇬🇧", "German":       "🇩🇪", "Spanish":      "🇪🇸",
    "Finnish":      "🇫🇮", "Brazilian":    "🇧🇷", "French":       "🇫🇷",
    "Australian":   "🇦🇺", "Dutch":        "🇳🇱", "Mexican":      "🇲🇽",
    "Monegasque":   "🇲🇨", "Canadian":     "🇨🇦", "Italian":      "🇮🇹",
    "Austrian":     "🇦🇹", "American":     "🇺🇸", "Japanese":     "🇯🇵",
    "Chinese":      "🇨🇳", "Russian":      "🇷🇺", "Danish":       "🇩🇰",
    "Thai":         "🇹🇭", "Swedish":      "🇸🇪", "Polish":       "🇵🇱",
    "Swiss":        "🇨🇭", "Belgian":      "🇧🇪", "New Zealander":"🇳🇿",
    "Argentine":    "🇦🇷", "South African":"🇿🇦", "Colombian":    "🇨🇴",
    "Venezuelan":   "🇻🇪", "Hungarian":    "🇭🇺", "Portuguese":   "🇵🇹",
    "Czech":        "🇨🇿", "Indonesian":   "🇮🇩", "Indian":       "🇮🇳",
    "Malaysian":    "🇲🇾", "Singaporean":  "🇸🇬", "Estonian":     "🇪🇪",
    "Irish":        "🇮🇪", "Chilean":      "🇨🇱", "Romanian":     "🇷🇴",
    "Uruguayan":    "🇺🇾",
}

def get_flag(nationality):
    return NAT_TO_FLAG.get(nationality, "🏁")


def inyectar_estilos_resumen():
    st.markdown(f"""
    <style>
    /* ─────────────────────────────────────────────
       LIMPIEZA GENERAL / QUITAR FRANJA BLANCA
    ───────────────────────────────────────────── */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 0rem !important;
    }}

    [data-testid="stToolbar"] {{
        visibility: hidden !important;
        height: 0px !important;
    }}

    [data-testid="stDecoration"] {{
        display: none !important;
    }}

    .block-container {{
        padding-top: 1.2rem !important;
    }}

    /* ─────────────────────────────────────────────
       HEADER
    ───────────────────────────────────────────── */
    .page-header {{
        position: relative;
        background:
            linear-gradient(135deg, rgba(255,255,255,0.035), rgba(255,255,255,0.012)),
            linear-gradient(180deg, rgba(255,255,255,0.015), rgba(255,255,255,0.006));
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 22px;
        padding: 24px 28px 22px 28px;
        margin-bottom: 18px;
        overflow: hidden;
        box-shadow: 0 12px 30px rgba(0,0,0,0.28);
    }}

    .page-header::after {{
        content: "";
        position: absolute;
        left: 0;
        bottom: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%,
            rgba(225,6,0,0.95) 14%,
            rgba(255,92,92,1) 50%,
            rgba(225,6,0,0.95) 86%,
            rgba(225,6,0,0.0) 100%);
        box-shadow: 0 0 14px rgba(225,6,0,0.42);
    }}

    .page-breadcrumb {{
        font-size: 0.88rem;
        letter-spacing: 2.8px;
        text-transform: uppercase;
        color: #ff4d4d;
        font-weight: 700;
        margin-bottom: 10px;
    }}

    .page-title {{
        font-size: 2.1rem;
        font-weight: 800;
        letter-spacing: 1.8px;
        color: {BLANCO};
        line-height: 1.05;
    }}

    /* ─────────────────────────────────────────────
       KPI CARDS
    ───────────────────────────────────────────── */
    .kpi-card {{
        position: relative;
        background:
            linear-gradient(135deg, rgba(255,255,255,0.035), rgba(255,255,255,0.014)),
            linear-gradient(180deg, {CARD_2}, {CARD});
        border: 1px solid rgba(255,255,255,0.075);
        border-radius: 18px;
        padding: 26px 18px 22px 18px;
        text-align: center;
        min-height: 152px;
        overflow: hidden;
        box-shadow:
            0 12px 28px rgba(0,0,0,0.28),
            inset 0 1px 0 rgba(255,255,255,0.035);
    }}

    .kpi-card::before {{
        content: "";
        position: absolute;
        left: 0;
        top: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.05) 0%,
            rgba(225,6,0,0.95) 18%,
            rgba(255,100,100,1) 50%,
            rgba(225,6,0,0.95) 82%,
            rgba(225,6,0,0.05) 100%);
        box-shadow: 0 0 12px rgba(225,6,0,0.38);
    }}

    .kpi-value {{
        font-size: 38px;
        font-weight: 800;
        color: {BLANCO};
        font-variant-numeric: tabular-nums;
        line-height: 1;
        margin-bottom: 10px;
    }}

    .kpi-label {{
        font-size: 0.95rem;
        color: #c7cdd3;
        letter-spacing: 1.4px;
        text-transform: uppercase;
        font-weight: 650;
        margin-top: 6px;
    }}

    .kpi-sub {{
        font-size: 0.86rem;
        color: #8f98a3;
        margin-top: 10px;
        font-weight: 500;
    }}

    .red-divider {{
        width: 100%;
        height: 2px;
        margin: 18px 0 22px 0;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%,
            rgba(225,6,0,0.95) 15%,
            rgba(255,92,92,1) 50%,
            rgba(225,6,0,0.95) 85%,
            rgba(225,6,0,0.0) 100%);
        border-radius: 999px;
        box-shadow: 0 0 12px rgba(225,6,0,0.35);
    }}

    .section-title {{
        font-size: 1.55rem;
        font-weight: 750;
        color: {BLANCO};
        margin-bottom: 2px;
    }}

    .section-sub {{
        font-size: 0.92rem;
        color: #9fa6ad;
        margin-bottom: 10px;
    }}

    /* ─────────────────────────────────────────────
       SIDEBAR GENERAL
    ───────────────────────────────────────────── */
    [data-testid="stSidebar"] {{
        background:
            linear-gradient(180deg, #151515 0%, #101010 100%) !important;
        border-right: 1px solid rgba(225,6,0,0.65) !important;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        padding-top: 1.5rem !important;
    }}

    [data-testid="stSidebar"] label {{
        color: #d3d7dc !important;
        font-size: 12px !important;
        font-weight: 800 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }}

    [data-testid="stSidebar"] p {{
        color: #cfd4da !important;
    }}

    /* ─────────────────────────────────────────────
       MULTISELECT / SELECTBOX OSCURO
    ───────────────────────────────────────────── */
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {{
        background:
            linear-gradient(180deg, #202327 0%, #17191c 100%) !important;
        border: 1px solid rgba(255,255,255,0.11) !important;
        border-radius: 14px !important;
        color: #f4f4f4 !important;
        min-height: 48px !important;
        box-shadow:
            0 8px 18px rgba(0,0,0,0.24),
            inset 0 1px 0 rgba(255,255,255,0.04) !important;
        transition: all 0.18s ease !important;
    }}

    [data-testid="stSidebar"] div[data-baseweb="select"] > div:hover {{
        border: 1px solid rgba(225,6,0,0.75) !important;
        box-shadow:
            0 0 0 1px rgba(225,6,0,0.28),
            0 10px 24px rgba(0,0,0,0.30),
            0 0 16px rgba(225,6,0,0.16) !important;
        transform: translateY(-1px);
    }}

    [data-testid="stSidebar"] div[data-baseweb="select"] > div:focus-within {{
        border: 1px solid rgba(255,77,77,0.95) !important;
        box-shadow:
            0 0 0 1px rgba(225,6,0,0.45),
            0 0 20px rgba(225,6,0,0.22) !important;
    }}

    /* Placeholder */
    [data-testid="stSidebar"] div[data-baseweb="select"] span {{
        color: #aeb5bd !important;
        font-weight: 500 !important;
    }}

    /* Texto seleccionado */
    [data-testid="stSidebar"] div[data-baseweb="select"] input {{
        color: #ffffff !important;
    }}

    /* Flecha del dropdown */
    [data-testid="stSidebar"] div[data-baseweb="select"] svg {{
        fill: #cfd4da !important;
        color: #cfd4da !important;
    }}

    [data-testid="stSidebar"] div[data-baseweb="select"]:hover svg {{
        fill: #ff4d4d !important;
        color: #ff4d4d !important;
    }}

    /* Tags seleccionados en multiselect */
    [data-testid="stSidebar"] span[data-baseweb="tag"] {{
        background:
            linear-gradient(135deg, rgba(225,6,0,0.34), rgba(90,10,10,0.42)) !important;
        border: 1px solid rgba(255,95,95,0.42) !important;
        color: #ffffff !important;
        border-radius: 999px !important;
        font-weight: 700 !important;
        box-shadow: 0 0 10px rgba(225,6,0,0.18) !important;
    }}

    [data-testid="stSidebar"] span[data-baseweb="tag"] span {{
        color: #ffffff !important;
    }}

    /* ─────────────────────────────────────────────
       DROPDOWN ABIERTO / OPCIONES
    ───────────────────────────────────────────── */
    div[data-baseweb="popover"] {{
        background: transparent !important;
        z-index: 999999 !important;
    }}

    div[data-baseweb="popover"] > div {{
        background:
            linear-gradient(180deg, #202327 0%, #151719 100%) !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 14px !important;
        box-shadow:
            0 18px 42px rgba(0,0,0,0.55),
            0 0 24px rgba(225,6,0,0.10) !important;
        overflow: hidden !important;
    }}

    ul[role="listbox"] {{
        background:
            linear-gradient(180deg, #202327 0%, #151719 100%) !important;
        padding: 6px !important;
    }}

    li[role="option"] {{
        background: transparent !important;
        color: #d8dde3 !important;
        border-radius: 10px !important;
        margin: 3px 0 !important;
        transition: all 0.14s ease !important;
        font-weight: 550 !important;
    }}

    li[role="option"]:hover {{
        background:
            linear-gradient(90deg, rgba(225,6,0,0.26), rgba(255,255,255,0.035)) !important;
        color: #ffffff !important;
        transform: translateX(3px);
        box-shadow: inset 3px 0 0 #e10600 !important;
    }}

    li[aria-selected="true"] {{
        background:
            linear-gradient(90deg, rgba(225,6,0,0.34), rgba(255,255,255,0.04)) !important;
        color: #ffffff !important;
        box-shadow: inset 3px 0 0 #ff4d4d !important;
    }}

    /* Scrollbar del menú desplegable */
    div[data-baseweb="popover"] ::-webkit-scrollbar {{
        width: 8px;
    }}

    div[data-baseweb="popover"] ::-webkit-scrollbar-track {{
        background: #111315;
    }}

    div[data-baseweb="popover"] ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, #e10600, #6b0707);
        border-radius: 999px;
    }}

    /* ─────────────────────────────────────────────
       SLIDER TEMPORADA
    ───────────────────────────────────────────── */
    [data-testid="stSidebar"] [data-testid="stSlider"] label {{
        color: #d3d7dc !important;
        font-size: 12px !important;
        font-weight: 800 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }}

    /* Valores del slider */
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-testid="stTickBar"] {{
        color: #cfd4da !important;
    }}

    [data-testid="stSidebar"] [data-testid="stSlider"] div {{
        color: #cfd4da !important;
    }}

    /* Línea base */
    [data-testid="stSidebar"] div[data-baseweb="slider"] > div {{
        color: #cfd4da !important;
    }}

    /* Track activo aproximado */
    [data-testid="stSidebar"] div[data-baseweb="slider"] div[role="presentation"] > div:nth-child(3) {{
        background: linear-gradient(90deg, #00c853, #e10600) !important;
        height: 4px !important;
        border-radius: 999px !important;
        box-shadow: 0 0 10px rgba(225,6,0,0.30) !important;
    }}

    /* Thumb izquierdo: salida */
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="slider"] div[role="slider"]:first-of-type {{
        background: #00c853 !important;
        border: 2px solid #00ff6a !important;
        box-shadow: 0 0 12px rgba(0,200,83,0.78) !important;
        width: 20px !important;
        height: 20px !important;
    }}

    /* Thumb derecho: bandera de cuadros */
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="slider"] div[role="slider"]:last-of-type {{
        background: repeating-conic-gradient(#fff 0% 25%, #111 0% 50%) 0 0 / 8px 8px !important;
        border: 2px solid #ffffff !important;
        box-shadow: 0 0 12px rgba(255,255,255,0.45) !important;
        width: 20px !important;
        height: 20px !important;
    }}

    /* Tooltip del slider */
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="tooltip"],
    div[data-baseweb="tooltip"] {{
        background: #17191c !important;
        border: 1px solid rgba(225,6,0,0.8) !important;
        color: #ffffff !important;
        border-radius: 8px !important;
        box-shadow: 0 0 14px rgba(225,6,0,0.25) !important;
    }}

    /* ─────────────────────────────────────────────
       ESPACIADO ENTRE FILTROS
    ───────────────────────────────────────────── */
    [data-testid="stSidebar"] .stMultiSelect {{
        margin-bottom: 18px !important;
    }}

    [data-testid="stSidebar"] .stSelectSlider {{
        margin-bottom: 8px !important;
    }}

    /* ─────────────────────────────────────────────
       BOTONES / DETALLES NATIVOS
    ───────────────────────────────────────────── */
    button[kind="secondary"] {{
        background: #1b1e22 !important;
        color: #f4f4f4 !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        border-radius: 12px !important;
    }}

    button[kind="secondary"]:hover {{
        border-color: rgba(225,6,0,0.85) !important;
        color: #ffffff !important;
        box-shadow: 0 0 14px rgba(225,6,0,0.18) !important;
    }}

    </style>
    """, unsafe_allow_html=True)

def render_tabla(df_tabla):
    """Renderiza la tabla con st.components para evitar el escape de HTML."""

    filas_html = ""
    for i, row in df_tabla.iterrows():
        filas_html += f"""
        <tr>
            <td class="escuderia-col">{row['Escudería']}</td>
            <td class="num-col">{int(row['Carreras'])}</td>
            <td class="vic-col">{int(row['Victorias'])}</td>
            <td class="num-col">{int(row['Podios'])}</td>
            <td class="num-col">{row['Pts/Carrera']}</td>
        </tr>"""

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
        body {{
            margin: 0;
            padding: 0;
            background: transparent;
            font-family: 'Roboto', sans-serif;
        }}
        .custom-table-wrapper {{
            position: relative;
            background: linear-gradient(180deg, #1b1e22, #17191c);
            border: 1px solid rgba(255,255,255,0.07);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3),
                        inset 0 1px 0 rgba(255,255,255,0.03);
        }}
        .custom-table-wrapper::before {{
            content: "";
            display: block;
            height: 2px;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.05) 0%, rgba(225,6,0,0.9) 18%,
                rgba(255,100,100,1) 50%, rgba(225,6,0,0.9) 82%,
                rgba(225,6,0,0.05) 100%);
            box-shadow: 0 0 10px rgba(225,6,0,0.3);
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.88rem;
        }}
        thead tr {{
            background: rgba(225,6,0,0.10);
        }}
        thead th {{
            padding: 12px 14px;
            text-align: left;
            font-size: 0.75rem;
            letter-spacing: 1.6px;
            text-transform: uppercase;
            color: #9fa6ad;
            font-weight: 700;
            border-bottom: 1px solid rgba(255,255,255,0.06);
        }}
        thead th:first-child {{ padding-left: 20px; }}
        thead th:not(:first-child) {{ text-align: right; }}
        tbody tr {{
            border-bottom: 1px solid rgba(255,255,255,0.04);
            transition: background 0.15s ease;
        }}
        tbody tr:last-child {{ border-bottom: none; }}
        tbody tr:hover {{ background: rgba(255,255,255,0.04); }}
        tbody td {{
            padding: 11px 14px;
            color: #f0f0f0;
            font-weight: 500;
        }}
        .escuderia-col {{
            padding-left: 20px !important;
            color: #ffffff !important;
            font-weight: 600 !important;
        }}
        .num-col {{
            text-align: right;
            font-variant-numeric: tabular-nums;
            color: #9fa6ad;
        }}
        .vic-col {{
            color: #d0d5da !important;
            font-weight: 700 !important;
            text-align: right;
        }}
    </style>
    </head>
    <body>
    <div class="custom-table-wrapper">
        <table>
            <thead>
                <tr>
                    <th>Escudería</th>
                    <th>Carreras</th>
                    <th>Victorias</th>
                    <th>Podios</th>
                    <th>Pts/Car.</th>
                </tr>
            </thead>
            <tbody>
                {filas_html}
            </tbody>
        </table>
    </div>
    </body>
    </html>
    """
    altura = len(df_tabla) * 42 + 60
    components.html(html, height=altura, scrolling=False)


def render_filtros_sidebar(df_master, tablas):
    """
    Renderiza los filtros en el sidebar con el diseño F1 oscuro.
    Devuelve el dataframe filtrado.
    Nota: los filtros de piloto, escudería y circuito usan
    selectbox con imágenes/banderas cuando es posible.
    """
    with st.sidebar:
        # Título de filtros sin emoji, con contraste gris claro
        st.markdown(
            '<p style="color:#cccccc; font-size:13px; font-weight:600; '
            'letter-spacing:1.5px; text-transform:uppercase; margin-bottom:8px;">'
            'FILTROS</p>',
            unsafe_allow_html=True
        )

        # ── Slider de temporada con analogía de bandera ─────────────────
        años = sorted(tablas["races"]["year"].dropna().unique().astype(int))
        año_min, año_max = min(años), max(años)

        # Label personalizado con iconos bandera
        st.markdown(
            '<p style="color:#cccccc; font-size:11px; font-weight:600; '
            'letter-spacing:1px; text-transform:uppercase; margin-bottom:2px; margin-top:4px;">'
            'Temporada</p>',
            unsafe_allow_html=True
        )
        rango = st.select_slider(
            "Temporada",
            options=años,
            value=(año_min, año_max),
            label_visibility="collapsed"
        )
        # Indicadores de rango debajo del slider
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(
                f'<span style="color:#00c853; font-size:11px; font-weight:700;">▶ {rango[0]}</span>',
                unsafe_allow_html=True
            )
        with col_b:
            st.markdown(
                f'<span style="color:#cccccc; font-size:11px; font-weight:700; float:right;">⬛ {rango[1]}</span>',
                unsafe_allow_html=True
            )

        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

        # ── Filtro de pilotos ────────────────────────────────────────────
        # Construimos lista de pilotos con su nacionalidad para mostrar bandera
        pilotos_info = (
            df_master[["driver_name", "driver_nationality"]]
            .drop_duplicates("driver_name")
            .sort_values("driver_name")
        )
        pilotos_opciones = {
            row["driver_name"]: f"{get_flag(row['driver_nationality'])}  {row['driver_name']}"
            for _, row in pilotos_info.iterrows()
        }

        piloto_sel_labels = st.multiselect(
            "PILOTO",
            options=list(pilotos_opciones.keys()),
            format_func=lambda x: pilotos_opciones.get(x, x),
            placeholder="Todos los pilotos"
        )

        # ── Filtro de escuderías ─────────────────────────────────────────
        equipos_info = (
            df_master[["constructor_name", "constructor_nationality"]]
            .drop_duplicates("constructor_name")
            .sort_values("constructor_name")
        )
        equipos_opciones = {
            row["constructor_name"]: f"{get_flag(row['constructor_nationality'])}  {row['constructor_name']}"
            for _, row in equipos_info.iterrows()
        }

        equipo_sel = st.multiselect(
            "ESCUDERÍA",
            options=list(equipos_opciones.keys()),
            format_func=lambda x: equipos_opciones.get(x, x),
            placeholder="Todas las escuderías"
        )

        # ── Filtro de circuitos ──────────────────────────────────────────
        circuitos_info = (
            df_master[["circuit_name", "country"]]
            .drop_duplicates("circuit_name")
            .sort_values("circuit_name")
        )

        # Para circuitos usamos bandera del país del circuito
        COUNTRY_TO_NAT = {
            "UK": "British", "Germany": "German", "Spain": "Spanish",
            "Finland": "Finnish", "Brazil": "Brazilian", "France": "French",
            "Australia": "Australian", "Netherlands": "Dutch", "Mexico": "Mexican",
            "Monaco": "Monegasque", "Canada": "Canadian", "Italy": "Italian",
            "Austria": "Austrian", "USA": "American", "Japan": "Japanese",
            "China": "Chinese", "Russia": "Russian", "Denmark": "Danish",
            "Thailand": "Thai", "Sweden": "Swedish", "Poland": "Polish",
            "Switzerland": "Swiss", "Belgium": "Belgian",
            "New Zealand": "New Zealander", "Argentina": "Argentine",
            "South Africa": "South African", "Colombia": "Colombian",
            "Venezuela": "Venezuelan", "Hungary": "Hungarian",
            "Portugal": "Portuguese", "Czech Republic": "Czech",
            "Indonesia": "Indonesian", "India": "Indian",
            "Malaysia": "Malaysian", "Singapore": "Singaporean",
            "Estonia": "Estonian", "Ireland": "Irish", "Chile": "Chilean",
            "Romania": "Romanian", "Uruguay": "Uruguayan",
            "Bahrain": "🇧🇭", "Saudi Arabia": "🇸🇦", "UAE": "🇦🇪",
            "Azerbaijan": "🇦🇿", "Qatar": "🇶🇦", "Vietnam": "🇻🇳",
        }
        def get_circuit_flag(country):
            nat = COUNTRY_TO_NAT.get(country)
            if nat and nat.startswith("🇬"):
                return nat  # ya es emoji directo
            if nat:
                return get_flag(nat)
            # Países que mapeamos directo a emoji
            direct = {
                "Bahrain": "🇧🇭", "Saudi Arabia": "🇸🇦", "UAE": "🇦🇪",
                "Azerbaijan": "🇦🇿", "Qatar": "🇶🇦", "Vietnam": "🇻🇳",
                "Morocco": "🇲🇦", "South Korea": "🇰🇷",
            }
            return direct.get(country, "🏁")

        circuitos_opciones = {
            row["circuit_name"]: f"{get_circuit_flag(str(row['country']))}  {row['circuit_name']}"
            for _, row in circuitos_info.iterrows()
        }

        circuito_sel = st.multiselect(
            "CIRCUITO",
            options=list(circuitos_opciones.keys()),
            format_func=lambda x: circuitos_opciones.get(x, x),
            placeholder="Todos los circuitos"
        )

    # ── Aplicar filtros ───────────────────────────────────────────────────────
    df = df_master[
        (df_master["year"] >= rango[0]) &
        (df_master["year"] <= rango[1])
    ].copy()

    if piloto_sel_labels:
        df = df[df["driver_name"].isin(piloto_sel_labels)]
    if equipo_sel:
        df = df[df["constructor_name"].isin(equipo_sel)]
    if circuito_sel:
        df = df[df["circuit_name"].isin(circuito_sel)]

    return df, rango


def render_footer():
    footer_html = """
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background: transparent;
            font-family: 'Roboto', sans-serif;
            padding: 28px 28px 28px 28px;
        }
        .footer-wrapper {
            position: relative;
        }
        .footer-card {
            position: relative;
            background: linear-gradient(135deg, rgba(255,255,255,0.028), rgba(255,255,255,0.012)),
                        linear-gradient(180deg, #1b1e22, #17191c);
            border: 1px solid rgba(255,255,255,0.09);
            border-radius: 18px;
            padding: 20px 32px;
            text-align: center;
            box-shadow: 0 10px 28px rgba(0,0,0,0.35),
                        inset 0 1px 0 rgba(255,255,255,0.04);
        }
        .footer-card::before {
            content: "";
            position: absolute;
            left: 0; top: 0;
            width: 100%; height: 2px;
            border-radius: 18px 18px 0 0;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.9) 15%,
                rgba(255,92,92,1) 50%, rgba(225,6,0,0.9) 85%,
                rgba(225,6,0,0.0) 100%);
            box-shadow: 0 0 14px rgba(225,6,0,0.4);
        }
        .footer-text {
            font-size: 0.95rem;
            font-weight: 600;
            letter-spacing: 0.6px;
            background: linear-gradient(90deg, #ff5555 0%, #ffffff 35%, #ffffff 65%, #ff5555 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .footer-sep {
            color: #e10600;
            -webkit-text-fill-color: #e10600;
            margin: 0 10px;
            font-weight: 700;
        }
        #car-mover {
            position: absolute;
            width: 48px;
            height: 22px;
            pointer-events: none;
            z-index: 10;
            top: 0; left: 0;
            filter: drop-shadow(0 0 7px rgba(225,6,0,0.9));
        }
    </style>
    </head>
    <body>
    <div class="footer-wrapper" id="footer-wrapper">
        <div id="car-mover">
            <svg viewBox="0 0 48 22" fill="none" xmlns="http://www.w3.org/2000/svg" width="48" height="22">
                <rect x="2" y="7" width="38" height="9" rx="4" fill="#e10600"/>
                <rect x="13" y="3" width="16" height="8" rx="3" fill="#cc0000"/>
                <rect x="0" y="5" width="6" height="3" rx="1.5" fill="#ffffff"/>
                <rect x="1" y="3" width="4" height="6" rx="1" fill="#bbbbbb"/>
                <rect x="40" y="6" width="7" height="3" rx="1.5" fill="#ffffff"/>
                <circle cx="10" cy="16" r="4" fill="#1a1a1a"/>
                <circle cx="10" cy="16" r="2" fill="#444"/>
                <circle cx="35" cy="16" r="4" fill="#1a1a1a"/>
                <circle cx="35" cy="16" r="2" fill="#444"/>
                <rect x="17" y="4.5" width="8" height="1.5" rx="0.75" fill="rgba(255,255,255,0.3)"/>
                <circle cx="39" cy="10" r="1.5" fill="#ffcc00"/>
            </svg>
        </div>
        <div class="footer-card">
            <div class="footer-text">
                Proyecto Visualización de Datos
                <span class="footer-sep">|</span>
                Pablo Cendales &nbsp;–&nbsp; Giovanni Jiménez
            </div>
        </div>
    </div>
    <script>
    (function() {
        var car    = document.getElementById('car-mover');
        var wrapper = document.getElementById('footer-wrapper');
        var CAR_W  = 48;
        var CAR_H  = 22;
        var RADIUS = 20;
        function perimeter(W, H) {
            return 2*(W - 2*RADIUS) + 2*(H - 2*RADIUS) + 2*Math.PI*RADIUS;
        }
        function getPoint(W, H, dist) {
            var P  = perimeter(W, H);
            dist   = ((dist % P) + P) % P;
            var s1 = W - 2*RADIUS;
            var arc = Math.PI/2 * RADIUS;
            var s2 = H - 2*RADIUS;
            var x, y, angle;
            if (dist < s1) {
                x = RADIUS + dist; y = 0; angle = 0;
            } else if (dist < s1 + arc) {
                var t = (dist - s1) / arc * (Math.PI/2);
                x = W - RADIUS + Math.sin(t)*RADIUS;
                y = RADIUS - Math.cos(t)*RADIUS;
                angle = t*180/Math.PI;
            } else if (dist < s1 + arc + s2) {
                var dd = dist - s1 - arc;
                x = W; y = RADIUS + dd; angle = 90;
            } else if (dist < s1 + arc + s2 + arc) {
                var t = (dist - s1 - arc - s2) / arc * (Math.PI/2);
                x = W - RADIUS + Math.cos(t)*RADIUS;
                y = H - RADIUS + Math.sin(t)*RADIUS;
                angle = 90 + t*180/Math.PI;
            } else if (dist < s1 + arc + s2 + arc + s1) {
                var dd = dist - s1 - arc - s2 - arc;
                x = W - RADIUS - dd; y = H; angle = 180;
            } else if (dist < s1 + arc + s2 + arc + s1 + arc) {
                var t = (dist - s1 - arc - s2 - arc - s1) / arc * (Math.PI/2);
                x = RADIUS - Math.sin(t)*RADIUS;
                y = H - RADIUS + Math.cos(t)*RADIUS;
                angle = 180 + t*180/Math.PI;
            } else if (dist < s1 + arc + s2 + arc + s1 + arc + s2) {
                var dd = dist - s1 - arc - s2 - arc - s1 - arc;
                x = 0; y = H - RADIUS - dd; angle = 270;
            } else {
                var t = (dist - s1 - arc - s2 - arc - s1 - arc - s2) / arc * (Math.PI/2);
                x = RADIUS - Math.cos(t)*RADIUS;
                y = RADIUS - Math.sin(t)*RADIUS;
                angle = 270 + t*180/Math.PI;
            }
            return { x: x, y: y, angle: angle };
        }
        var startTime = null;
        var DURATION  = 5500;
        function animate(ts) {
            if (!startTime) startTime = ts;
            var rect    = wrapper.getBoundingClientRect();
            var W       = rect.width;
            var H       = rect.height;
            var elapsed = (ts - startTime) % DURATION;
            var dist    = (elapsed / DURATION) * perimeter(W, H);
            var p       = getPoint(W, H, dist);
            car.style.left      = (p.x - CAR_W/2) + 'px';
            car.style.top       = (p.y - CAR_H/2) + 'px';
            car.style.transform = 'rotate(' + p.angle + 'deg)';
            requestAnimationFrame(animate);
        }
        requestAnimationFrame(animate);
    })();
    </script>
    </body>
    </html>
    """
    components.html(footer_html, height=130, scrolling=False)


def mostrar(df_master, tablas):

    inyectar_estilos_resumen()

    # ── ENCABEZADO ────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="page-header">
        <div class="page-breadcrumb">FÓRMULA 1 · ANALYTICS</div>
        <div class="page-title">RESUMEN EJECUTIVO</div>
    </div>
    """, unsafe_allow_html=True)

    # ── FILTROS (sidebar) ─────────────────────────────────────────────────────
    df, rango = render_filtros_sidebar(df_master, tablas)

    # ── KPI CARDS ─────────────────────────────────────────────────────────────
    total_carreras  = df["raceId"].nunique()
    total_victorias = int(df["is_win"].sum())
    total_podios    = int(df["is_podium"].sum())

    poles = df[df["grid"] == 1]
    tasa_pole = round(poles["is_win"].sum() / len(poles) * 100, 1) if len(poles) > 0 else 0

    pts_constructor = (
        df.groupby("constructor_name")["points"].sum() /
        df.groupby("constructor_name")["raceId"].nunique()
    ).round(1)

    top_constructor = pts_constructor.idxmax() if len(pts_constructor) > 0 else "-"
    pts_max = pts_constructor.max() if len(pts_constructor) > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_carreras}</div>
            <div class="kpi-label">Carreras Analizadas</div>
            <div class="kpi-sub">{rango[0]} – {rango[1]}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_victorias}</div>
            <div class="kpi-label">Victorias Registradas</div>
            <div class="kpi-sub">Posición final = 1</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{tasa_pole}%</div>
            <div class="kpi-label">Tasa Pole → Victoria</div>
            <div class="kpi-sub">{len(poles)} poles en el período</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{pts_max}</div>
            <div class="kpi-label">Pts / Carrera · Líder</div>
            <div class="kpi-sub">{top_constructor}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── GRÁFICO PRINCIPAL ─────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Victorias por Temporada</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Top 5 constructores · evolución histórica</div>',
        unsafe_allow_html=True
    )

    top5 = (
        df.groupby("constructor_name")["is_win"].sum()
        .nlargest(5).index.tolist()
    )

    df_linea = (
        df[df["constructor_name"].isin(top5)]
        .groupby(["year", "constructor_name"])["is_win"].sum()
        .reset_index()
    )

    fig_linea = px.line(
        df_linea,
        x="year", y="is_win",
        color="constructor_name",
        markers=True,
        labels={"year": "Temporada", "is_win": "Victorias", "constructor_name": "Escudería"},
        color_discrete_sequence=[ROJO, "#ff6b6b", "#ffffff", "#aaaaaa", "#555555"]
    )

    fig_linea.update_layout(
        **PLOTLY_LAYOUT,
        height=340,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXTO, size=11)
        ),
        xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
        yaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
    )
    st.plotly_chart(fig_linea, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── FILA INFERIOR ─────────────────────────────────────────────────────────
    col_izq, col_der = st.columns([1, 1])

    with col_izq:
        st.markdown('<div class="section-title">Top 10 Pilotos</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-sub">Por victorias en el período seleccionado</div>',
            unsafe_allow_html=True
        )

        top_pilotos = (
            df.groupby("driver_name")["is_win"].sum()
            .nlargest(10).reset_index()
            .sort_values("is_win")
        )

        fig_bar = px.bar(
            top_pilotos,
            x="is_win", y="driver_name",
            orientation="h",
            labels={"is_win": "Victorias", "driver_name": ""},
            color="is_win",
            color_continuous_scale=[[0, "#001a33"], [1, AZUL]],
        )

        fig_bar.update_layout(
            **PLOTLY_LAYOUT,
            height=340,
            showlegend=False,
            coloraxis_showscale=False,
            xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO)),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_der:
        st.markdown('<div class="section-title">Tabla Resumen</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-sub">Estadísticas agregadas por escudería</div>',
            unsafe_allow_html=True
        )

        tabla_res = (
            df.groupby("constructor_name")
            .agg(
                Carreras=("raceId", "nunique"),
                Victorias=("is_win", "sum"),
                Podios=("is_podium", "sum"),
                Puntos=("points", "sum"),
            )
            .reset_index()
            .rename(columns={"constructor_name": "Escudería"})
            .sort_values("Victorias", ascending=False)
            .head(10)
            .reset_index(drop=True)
        )

        tabla_res["Pts/Carrera"] = (tabla_res["Puntos"] / tabla_res["Carreras"]).round(1)
        tabla_res = tabla_res.drop(columns=["Puntos"])

        render_tabla(tabla_res)

    # ── PIE DE PÁGINA ─────────────────────────────────────────────────────────
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    render_footer()