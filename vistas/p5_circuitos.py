import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# ── Colores globales ──────────────────────────────────────────────────────────
ROJO   = "#e10600"
FONDO  = "#0f0f0f"
CARD   = "#17191c"
CARD_2 = "#1b1e22"
TEXTO  = "#f0f0f0"
GRIS   = "#9fa6ad"
GRIS_2 = "#7f8790"
BLANCO = "#ffffff"
AZUL   = "#0088ff"

PLOTLY_LAYOUT = dict(
    paper_bgcolor=CARD,
    plot_bgcolor=CARD,
    font=dict(family="Roboto", color=TEXTO, size=12),
    margin=dict(l=16, r=16, t=40, b=16),
    colorway=[ROJO, "#ff6b6b", "#ff9e9e", "#ffd0d0",
              "#ffffff", "#aaaaaa", "#666666"],
)

# ── Mapeo de nacionalidades a banderas ────────────────────────────────────────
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

COUNTRY_TO_FLAG = {
    "UK": "🇬🇧", "Germany": "🇩🇪", "Spain": "🇪🇸", "Finland": "🇫🇮",
    "Brazil": "🇧🇷", "France": "🇫🇷", "Australia": "🇦🇺", "Netherlands": "🇳🇱",
    "Mexico": "🇲🇽", "Monaco": "🇲🇨", "Canada": "🇨🇦", "Italy": "🇮🇹",
    "Austria": "🇦🇹", "USA": "🇺🇸", "Japan": "🇯🇵", "China": "🇨🇳",
    "Russia": "🇷🇺", "Denmark": "🇩🇰", "Hungary": "🇭🇺", "Belgium": "🇧🇪",
    "Portugal": "🇵🇹", "Argentina": "🇦🇷", "South Africa": "🇿🇦",
    "Singapore": "🇸🇬", "Malaysia": "🇲🇾", "Bahrain": "🇧🇭",
    "Saudi Arabia": "🇸🇦", "UAE": "🇦🇪", "Azerbaijan": "🇦🇿",
    "Qatar": "🇶🇦", "Vietnam": "🇻🇳", "Morocco": "🇲🇦", "South Korea": "🇰🇷",
    "India": "🇮🇳", "Sweden": "🇸🇪", "Switzerland": "🇨🇭",
}

def get_flag(nationality):
    return NAT_TO_FLAG.get(nationality, "🏁")

def get_country_flag(country):
    return COUNTRY_TO_FLAG.get(str(country), "🏁")


def inyectar_estilos():
    st.markdown(f"""
    <style>
    /* ─────────────────────────────────────────────
       LIMPIEZA GENERAL
    ───────────────────────────────────────────── */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 0rem !important;
    }}
    [data-testid="stToolbar"]    {{ visibility: hidden !important; height: 0px !important; }}
    [data-testid="stDecoration"] {{ display: none !important; }}
    .block-container             {{ padding-top: 1.2rem !important; }}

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
        position: absolute; left: 0; bottom: 0;
        width: 100%; height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.95) 14%,
            rgba(255,92,92,1) 50%, rgba(225,6,0,0.95) 86%,
            rgba(225,6,0,0.0) 100%);
        box-shadow: 0 0 14px rgba(225,6,0,0.42);
    }}
    .page-breadcrumb {{
        font-size: 0.88rem; letter-spacing: 2.8px;
        text-transform: uppercase; color: #ff4d4d;
        font-weight: 700; margin-bottom: 10px;
    }}
    .page-title {{
        font-size: 2.1rem; font-weight: 800;
        letter-spacing: 1.8px; color: {BLANCO}; line-height: 1.05;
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
        box-shadow: 0 12px 28px rgba(0,0,0,0.28),
                    inset 0 1px 0 rgba(255,255,255,0.035);
    }}
    .kpi-card::before {{
        content: "";
        position: absolute; left: 0; top: 0;
        width: 100%; height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.05) 0%, rgba(225,6,0,0.95) 18%,
            rgba(255,100,100,1) 50%, rgba(225,6,0,0.95) 82%,
            rgba(225,6,0,0.05) 100%);
        box-shadow: 0 0 12px rgba(225,6,0,0.38);
    }}
    .kpi-value {{
        font-size: 38px; font-weight: 800; color: {BLANCO};
        font-variant-numeric: tabular-nums; line-height: 1; margin-bottom: 10px;
    }}
    .kpi-label {{
        font-size: 0.95rem; color: #c7cdd3;
        letter-spacing: 1.4px; text-transform: uppercase;
        font-weight: 650; margin-top: 6px;
    }}
    .kpi-sub {{
        font-size: 0.86rem; color: #8f98a3; margin-top: 10px; font-weight: 500;
    }}

    /* ─────────────────────────────────────────────
       DIVIDER / SECCIÓN
    ───────────────────────────────────────────── */
    .red-divider {{
        width: 100%; height: 2px; margin: 18px 0 22px 0;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.95) 15%,
            rgba(255,92,92,1) 50%, rgba(225,6,0,0.95) 85%,
            rgba(225,6,0,0.0) 100%);
        border-radius: 999px;
        box-shadow: 0 0 12px rgba(225,6,0,0.35);
    }}
    .section-title {{
        font-size: 1.55rem; font-weight: 750; color: {BLANCO}; margin-bottom: 2px;
    }}
    .section-sub {{
        font-size: 0.92rem; color: #9fa6ad; margin-bottom: 10px;
    }}

    /* ─────────────────────────────────────────────
       SELECTBOX CIRCUITO (fuera del sidebar)
    ───────────────────────────────────────────── */
    div[data-baseweb="select"] > div {{
        background: linear-gradient(180deg, #202327 0%, #17191c 100%) !important;
        border: 1px solid rgba(255,255,255,0.11) !important;
        border-radius: 14px !important; color: #f4f4f4 !important;
        min-height: 48px !important;
        box-shadow: 0 8px 18px rgba(0,0,0,0.24) !important;
        transition: all 0.18s ease !important;
    }}
    div[data-baseweb="select"] > div:hover {{
        border: 1px solid rgba(225,6,0,0.75) !important;
        box-shadow: 0 0 0 1px rgba(225,6,0,0.28), 0 10px 24px rgba(0,0,0,0.30),
                    0 0 16px rgba(225,6,0,0.16) !important;
        transform: translateY(-1px);
    }}
    div[data-baseweb="select"] > div:focus-within {{
        border: 1px solid rgba(255,77,77,0.95) !important;
        box-shadow: 0 0 0 1px rgba(225,6,0,0.45), 0 0 20px rgba(225,6,0,0.22) !important;
    }}
    div[data-baseweb="select"] input {{ color: #ffffff !important; }}
    div[data-baseweb="select"] svg   {{ fill: #cfd4da !important; }}

    /* ─────────────────────────────────────────────
       SIDEBAR
    ───────────────────────────────────────────── */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #151515 0%, #101010 100%) !important;
        border-right: 1px solid rgba(225,6,0,0.65) !important;
    }}
    [data-testid="stSidebar"] > div:first-child {{ padding-top: 1.5rem !important; }}
    [data-testid="stSidebar"] label {{
        color: #d3d7dc !important; font-size: 12px !important;
        font-weight: 800 !important; letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }}
    [data-testid="stSidebar"] p {{ color: #cfd4da !important; }}

    [data-testid="stSidebar"] div[data-baseweb="select"] > div {{
        background: linear-gradient(180deg, #202327 0%, #17191c 100%) !important;
        border: 1px solid rgba(255,255,255,0.11) !important;
        border-radius: 14px !important; color: #f4f4f4 !important;
        min-height: 48px !important;
        box-shadow: 0 8px 18px rgba(0,0,0,0.24), inset 0 1px 0 rgba(255,255,255,0.04) !important;
        transition: all 0.18s ease !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"] > div:hover {{
        border: 1px solid rgba(225,6,0,0.75) !important;
        box-shadow: 0 0 0 1px rgba(225,6,0,0.28), 0 10px 24px rgba(0,0,0,0.30),
                    0 0 16px rgba(225,6,0,0.16) !important;
        transform: translateY(-1px);
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"] > div:focus-within {{
        border: 1px solid rgba(255,77,77,0.95) !important;
        box-shadow: 0 0 0 1px rgba(225,6,0,0.45), 0 0 20px rgba(225,6,0,0.22) !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"] span  {{ color: #aeb5bd !important; font-weight: 500 !important; }}
    [data-testid="stSidebar"] div[data-baseweb="select"] input {{ color: #ffffff !important; }}
    [data-testid="stSidebar"] div[data-baseweb="select"] svg   {{ fill: #cfd4da !important; color: #cfd4da !important; }}
    [data-testid="stSidebar"] div[data-baseweb="select"]:hover svg {{ fill: #ff4d4d !important; color: #ff4d4d !important; }}

    [data-testid="stSidebar"] span[data-baseweb="tag"] {{
        background: linear-gradient(135deg, rgba(225,6,0,0.34), rgba(90,10,10,0.42)) !important;
        border: 1px solid rgba(255,95,95,0.42) !important;
        color: #ffffff !important; border-radius: 999px !important;
        font-weight: 700 !important; box-shadow: 0 0 10px rgba(225,6,0,0.18) !important;
    }}
    [data-testid="stSidebar"] span[data-baseweb="tag"] span {{ color: #ffffff !important; }}

    div[data-baseweb="popover"]       {{ background: transparent !important; z-index: 999999 !important; }}
    div[data-baseweb="popover"] > div {{
        background: linear-gradient(180deg, #202327 0%, #151719 100%) !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 14px !important;
        box-shadow: 0 18px 42px rgba(0,0,0,0.55), 0 0 24px rgba(225,6,0,0.10) !important;
        overflow: hidden !important;
    }}
    ul[role="listbox"] {{
        background: linear-gradient(180deg, #202327 0%, #151719 100%) !important;
        padding: 6px !important;
    }}
    li[role="option"] {{
        background: transparent !important; color: #d8dde3 !important;
        border-radius: 10px !important; margin: 3px 0 !important;
        transition: all 0.14s ease !important; font-weight: 550 !important;
    }}
    li[role="option"]:hover {{
        background: linear-gradient(90deg, rgba(225,6,0,0.26), rgba(255,255,255,0.035)) !important;
        color: #ffffff !important; transform: translateX(3px);
        box-shadow: inset 3px 0 0 #e10600 !important;
    }}
    li[aria-selected="true"] {{
        background: linear-gradient(90deg, rgba(225,6,0,0.34), rgba(255,255,255,0.04)) !important;
        color: #ffffff !important; box-shadow: inset 3px 0 0 #ff4d4d !important;
    }}
    div[data-baseweb="popover"] ::-webkit-scrollbar       {{ width: 8px; }}
    div[data-baseweb="popover"] ::-webkit-scrollbar-track {{ background: #111315; }}
    div[data-baseweb="popover"] ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, #e10600, #6b0707); border-radius: 999px;
    }}

    /* Slider */
    [data-testid="stSidebar"] [data-testid="stSlider"] label {{
        color: #d3d7dc !important; font-size: 12px !important;
        font-weight: 800 !important; letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="slider"] div[role="presentation"] > div:nth-child(3) {{
        background: linear-gradient(90deg, #00c853, #e10600) !important;
        height: 4px !important; border-radius: 999px !important;
        box-shadow: 0 0 10px rgba(225,6,0,0.30) !important;
    }}
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="slider"] div[role="slider"]:first-of-type {{
        background: #00c853 !important; border: 2px solid #00ff6a !important;
        box-shadow: 0 0 12px rgba(0,200,83,0.78) !important;
        width: 20px !important; height: 20px !important;
    }}
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="slider"] div[role="slider"]:last-of-type {{
        background: repeating-conic-gradient(#fff 0% 25%, #111 0% 50%) 0 0 / 8px 8px !important;
        border: 2px solid #ffffff !important;
        box-shadow: 0 0 12px rgba(255,255,255,0.45) !important;
        width: 20px !important; height: 20px !important;
    }}
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="tooltip"],
    div[data-baseweb="tooltip"] {{
        background: #17191c !important; border: 1px solid rgba(225,6,0,0.8) !important;
        color: #ffffff !important; border-radius: 8px !important;
        box-shadow: 0 0 14px rgba(225,6,0,0.25) !important;
    }}

    [data-testid="stSidebar"] .stMultiSelect  {{ margin-bottom: 18px !important; }}
    [data-testid="stSidebar"] .stSelectSlider {{ margin-bottom: 8px !important; }}

    button[kind="secondary"] {{
        background: #1b1e22 !important; color: #f4f4f4 !important;
        border: 1px solid rgba(255,255,255,0.12) !important; border-radius: 12px !important;
    }}
    button[kind="secondary"]:hover {{
        border-color: rgba(225,6,0,0.85) !important; color: #ffffff !important;
        box-shadow: 0 0 14px rgba(225,6,0,0.18) !important;
    }}
    </style>
    """, unsafe_allow_html=True)


def render_tabla_dominantes(df_tabla):
    """Tabla HTML custom para escudería dominante por circuito."""

    filas_html = ""
    for _, row in df_tabla.iterrows():
        bandera = get_country_flag(str(row["País"]))
        filas_html += f"""
        <tr>
            <td class="circ-col">{row['Circuito']}</td>
            <td class="pais-col">{bandera} {row['País']}</td>
            <td class="escud-col">{row['Escudería Dominante']}</td>
            <td class="num-col">{int(row['Victorias'])}</td>
            <td class="num-col">{int(row['GPs Totales'])}</td>
        </tr>"""

    html = f"""
    <!DOCTYPE html><html><head><meta charset="utf-8">
    <style>
        body {{ margin:0; padding:0; background:transparent; font-family:'Roboto',sans-serif; }}
        .custom-table-wrapper {{
            position: relative;
            background: linear-gradient(180deg, #1b1e22, #17191c);
            border: 1px solid rgba(255,255,255,0.07);
            border-radius: 16px; overflow: hidden;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.03);
        }}
        .custom-table-wrapper::before {{
            content: ""; display: block; height: 2px;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.05) 0%, rgba(225,6,0,0.9) 18%,
                rgba(255,100,100,1) 50%, rgba(225,6,0,0.9) 82%,
                rgba(225,6,0,0.05) 100%);
            box-shadow: 0 0 10px rgba(225,6,0,0.3);
        }}
        table {{ width:100%; border-collapse:collapse; font-size:0.85rem; }}
        thead tr {{ background: rgba(225,6,0,0.10); }}
        thead th {{
            padding: 12px 14px; text-align: left;
            font-size: 0.73rem; letter-spacing: 1.6px;
            text-transform: uppercase; color: #9fa6ad;
            font-weight: 700; border-bottom: 1px solid rgba(255,255,255,0.06);
        }}
        thead th:first-child {{ padding-left: 20px; }}
        thead th.right {{ text-align: right; }}
        tbody tr {{ border-bottom: 1px solid rgba(255,255,255,0.04); transition: background 0.15s; }}
        tbody tr:last-child  {{ border-bottom: none; }}
        tbody tr:hover       {{ background: rgba(255,255,255,0.04); }}
        tbody td {{ padding: 10px 14px; color: #f0f0f0; font-weight: 500; }}
        .circ-col  {{ padding-left: 20px !important; color: #ffffff !important; font-weight: 600 !important; white-space: nowrap; }}
        .pais-col  {{ color: #9fa6ad; font-size: 0.82rem; white-space: nowrap; }}
        .escud-col {{ color: #d0d5da; font-weight: 600; }}
        .num-col   {{ text-align: right; font-variant-numeric: tabular-nums; color: #9fa6ad; }}
    </style></head><body>
    <div class="custom-table-wrapper">
        <table>
            <thead><tr>
                <th>Circuito</th>
                <th>País</th>
                <th>Escudería Dominante</th>
                <th class="right">Victorias</th>
                <th class="right">GPs Totales</th>
            </tr></thead>
            <tbody>{filas_html}</tbody>
        </table>
    </div>
    </body></html>"""

    altura = len(df_tabla) * 43 + 60
    components.html(html, height=altura, scrolling=False)


def render_filtros_sidebar(df_master, tablas):
    with st.sidebar:
        st.markdown(
            '<p style="color:#cccccc; font-size:13px; font-weight:600; '
            'letter-spacing:1.5px; text-transform:uppercase; margin-bottom:8px;">FILTROS</p>',
            unsafe_allow_html=True
        )

        años = sorted(tablas["races"]["year"].dropna().unique().astype(int))

        st.markdown(
            '<p style="color:#cccccc; font-size:11px; font-weight:600; '
            'letter-spacing:1px; text-transform:uppercase; margin-bottom:2px; margin-top:4px;">'
            'Temporada</p>',
            unsafe_allow_html=True
        )
        rango = st.select_slider(
            "Temporada", options=años,
            value=(min(años), max(años)),
            label_visibility="collapsed"
        )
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

        # Filtro de escuderías con bandera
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

    # Aplicar filtros
    df = df_master[
        (df_master["year"] >= rango[0]) &
        (df_master["year"] <= rango[1])
    ].copy()
    if equipo_sel:
        df = df[df["constructor_name"].isin(equipo_sel)]

    return df, rango


def render_footer():
    footer_html = """
    <!DOCTYPE html><html><head><meta charset="utf-8">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { background: transparent; font-family: 'Roboto', sans-serif; padding: 28px; }
        .footer-wrapper { position: relative; }
        .footer-card {
            position: relative;
            background: linear-gradient(135deg, rgba(255,255,255,0.028), rgba(255,255,255,0.012)),
                        linear-gradient(180deg, #1b1e22, #17191c);
            border: 1px solid rgba(255,255,255,0.09);
            border-radius: 18px; padding: 20px 32px; text-align: center;
            box-shadow: 0 10px 28px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.04);
        }
        .footer-card::before {
            content: ""; position: absolute; left: 0; top: 0;
            width: 100%; height: 2px; border-radius: 18px 18px 0 0;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.9) 15%,
                rgba(255,92,92,1) 50%, rgba(225,6,0,0.9) 85%,
                rgba(225,6,0,0.0) 100%);
            box-shadow: 0 0 14px rgba(225,6,0,0.4);
        }
        .footer-text {
            font-size: 0.95rem; font-weight: 600; letter-spacing: 0.6px;
            background: linear-gradient(90deg, #ff5555 0%, #ffffff 35%, #ffffff 65%, #ff5555 100%);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
        }
        .footer-sep { color: #e10600; -webkit-text-fill-color: #e10600; margin: 0 10px; font-weight: 700; }
        #car-mover {
            position: absolute; width: 48px; height: 22px;
            pointer-events: none; z-index: 10; top: 0; left: 0;
            filter: drop-shadow(0 0 7px rgba(225,6,0,0.9));
        }
    </style></head><body>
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
        var car = document.getElementById('car-mover');
        var wrapper = document.getElementById('footer-wrapper');
        var CAR_W = 48, CAR_H = 22, RADIUS = 20;
        function perimeter(W, H) { return 2*(W-2*RADIUS)+2*(H-2*RADIUS)+2*Math.PI*RADIUS; }
        function getPoint(W, H, dist) {
            var P = perimeter(W,H); dist = ((dist%P)+P)%P;
            var s1=W-2*RADIUS, arc=Math.PI/2*RADIUS, s2=H-2*RADIUS;
            var x,y,angle;
            if (dist<s1){x=RADIUS+dist;y=0;angle=0;}
            else if(dist<s1+arc){var t=(dist-s1)/arc*(Math.PI/2);x=W-RADIUS+Math.sin(t)*RADIUS;y=RADIUS-Math.cos(t)*RADIUS;angle=t*180/Math.PI;}
            else if(dist<s1+arc+s2){var dd=dist-s1-arc;x=W;y=RADIUS+dd;angle=90;}
            else if(dist<s1+arc+s2+arc){var t=(dist-s1-arc-s2)/arc*(Math.PI/2);x=W-RADIUS+Math.cos(t)*RADIUS;y=H-RADIUS+Math.sin(t)*RADIUS;angle=90+t*180/Math.PI;}
            else if(dist<s1+arc+s2+arc+s1){var dd=dist-s1-arc-s2-arc;x=W-RADIUS-dd;y=H;angle=180;}
            else if(dist<s1+arc+s2+arc+s1+arc){var t=(dist-s1-arc-s2-arc-s1)/arc*(Math.PI/2);x=RADIUS-Math.sin(t)*RADIUS;y=H-RADIUS+Math.cos(t)*RADIUS;angle=180+t*180/Math.PI;}
            else if(dist<s1+arc+s2+arc+s1+arc+s2){var dd=dist-s1-arc-s2-arc-s1-arc;x=0;y=H-RADIUS-dd;angle=270;}
            else{var t=(dist-s1-arc-s2-arc-s1-arc-s2)/arc*(Math.PI/2);x=RADIUS-Math.cos(t)*RADIUS;y=RADIUS-Math.sin(t)*RADIUS;angle=270+t*180/Math.PI;}
            return {x:x,y:y,angle:angle};
        }
        var startTime=null, DURATION=5500;
        function animate(ts){
            if(!startTime)startTime=ts;
            var rect=wrapper.getBoundingClientRect(),W=rect.width,H=rect.height;
            var elapsed=(ts-startTime)%DURATION;
            var dist=(elapsed/DURATION)*perimeter(W,H);
            var p=getPoint(W,H,dist);
            car.style.left=(p.x-CAR_W/2)+'px';
            car.style.top=(p.y-CAR_H/2)+'px';
            car.style.transform='rotate('+p.angle+'deg)';
            requestAnimationFrame(animate);
        }
        requestAnimationFrame(animate);
    })();
    </script>
    </body></html>"""
    components.html(footer_html, height=130, scrolling=False)


def mostrar(df_master, tablas):

    inyectar_estilos()

    # ── ENCABEZADO ────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="page-header">
        <div class="page-breadcrumb">FÓRMULA 1 · ANALYTICS</div>
        <div class="page-title">CIRCUITOS</div>
    </div>
    """, unsafe_allow_html=True)

    # ── FILTROS ───────────────────────────────────────────────────────────────
    df, rango = render_filtros_sidebar(df_master, tablas)

    # ── KPI CARDS ─────────────────────────────────────────────────────────────
    total_circuitos = df["circuit_name"].nunique()
    paises          = df["country"].nunique()
    circuito_activo = df.groupby("circuit_name")["raceId"].nunique().idxmax() \
                      if total_circuitos > 0 else "-"
    carreras_max    = int(df.groupby("circuit_name")["raceId"].nunique().max()) \
                      if total_circuitos > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_circuitos}</div>
            <div class="kpi-label">Circuitos Únicos</div>
            <div class="kpi-sub">{rango[0]} – {rango[1]}</div>
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{paises}</div>
            <div class="kpi-label">Países</div>
            <div class="kpi-sub">Con al menos un GP</div>
        </div>""", unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{carreras_max}</div>
            <div class="kpi-label">Carreras · Circuito Más Usado</div>
            <div class="kpi-sub">{circuito_activo}</div>
        </div>""", unsafe_allow_html=True)

    # 4ta card: continente/región con más GPs
    total_gps = df["raceId"].nunique()
    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_gps}</div>
            <div class="kpi-label">GPs Totales</div>
            <div class="kpi-sub">En el período seleccionado</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── MAPA MUNDIAL ──────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Mapa Mundial de Circuitos</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Tamaño del punto = carreras realizadas · color = escudería dominante</div>',
                unsafe_allow_html=True)

    circuitos_info = tablas["circuits"][["circuitId", "name", "country", "lat", "lng"]].copy()
    circuitos_info["lat"] = pd.to_numeric(circuitos_info["lat"], errors="coerce")
    circuitos_info["lng"] = pd.to_numeric(circuitos_info["lng"], errors="coerce")

    carreras_por_circuito = (
        df.groupby("circuit_name")
        .agg(carreras=("raceId", "nunique"), victorias=("is_win", "sum"))
        .reset_index()
    )

    dominante = (
        df[df["is_win"] == 1]
        .groupby(["circuit_name", "constructor_name"])["is_win"].sum()
        .reset_index()
    )
    dominante = (
        dominante.loc[dominante.groupby("circuit_name")["is_win"].idxmax()]
        .rename(columns={"constructor_name": "equipo_dominante", "is_win": "victorias_dominante"})
    )

    df_mapa = (
        carreras_por_circuito
        .merge(dominante[["circuit_name", "equipo_dominante", "victorias_dominante"]],
               on="circuit_name", how="left")
        .merge(circuitos_info.rename(columns={"name": "circuit_name"})[
                   ["circuit_name", "lat", "lng", "country"]],
               on="circuit_name", how="left")
        .dropna(subset=["lat", "lng"])
    )

    fig_mapa = px.scatter_geo(
        df_mapa,
        lat="lat", lon="lng",
        size="carreras",
        color="equipo_dominante",
        hover_name="circuit_name",
        hover_data={
            "country": True, "carreras": True,
            "equipo_dominante": True, "victorias_dominante": True,
            "lat": False, "lng": False,
        },
        size_max=20,
        color_discrete_sequence=[
            ROJO, "#ff6b6b", BLANCO, "#aaaaaa",
            AZUL, "#00cc44", "#ffaa00", "#aa00ff",
            "#00cccc", "#ff6600"
        ],
        projection="natural earth",
    )
    fig_mapa.update_geos(
        bgcolor=CARD,
        landcolor="#1e1e1e",
        oceancolor="#0a0a0a",
        showocean=True, showland=True,
        showcountries=True, countrycolor="#333",
        showcoastlines=True, coastlinecolor="#333",
        framecolor="#333",
    )
    fig_mapa.update_layout(
        **PLOTLY_LAYOUT, height=480,
        geo=dict(bgcolor=CARD),
        legend=dict(
            orientation="v",
            bgcolor="rgba(0,0,0,0.5)",
            font=dict(color=TEXTO, size=10),
            title=dict(text="Equipo Dominante", font=dict(color=GRIS))
        ),
    )
    st.plotly_chart(fig_mapa, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── FILA: Carreras por circuito + Tabla dominantes ────────────────────────
    col_izq, col_der = st.columns([1, 1])

    with col_izq:
        st.markdown('<div class="section-title">Carreras Realizadas por Circuito</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Top 20 circuitos con más GPs</div>', unsafe_allow_html=True)

        top_circuitos = (
            df.groupby("circuit_name")["raceId"].nunique()
            .nlargest(20).reset_index()
            .sort_values("raceId")
            .rename(columns={"raceId": "Carreras", "circuit_name": "Circuito"})
        )
        fig_circ = px.bar(
            top_circuitos, x="Carreras", y="Circuito",
            orientation="h",
            color="Carreras",
            color_continuous_scale=[[0, "#001a33"], [1, AZUL]],
            labels={"Circuito": ""}
        )
        fig_circ.update_layout(
            **PLOTLY_LAYOUT, height=500,
            showlegend=False, coloraxis_showscale=False,
            xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO, size=11)),
        )
        st.plotly_chart(fig_circ, use_container_width=True)

    with col_der:
        st.markdown('<div class="section-title">Escudería Dominante por Circuito</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Equipo con más victorias en cada pista · Top 20</div>',
                    unsafe_allow_html=True)

        dom_top20 = df_mapa.nlargest(20, "victorias_dominante")[
            ["circuit_name", "country", "equipo_dominante", "victorias_dominante", "carreras"]
        ].rename(columns={
            "circuit_name":        "Circuito",
            "country":             "País",
            "equipo_dominante":    "Escudería Dominante",
            "victorias_dominante": "Victorias",
            "carreras":            "GPs Totales",
        }).reset_index(drop=True)

        render_tabla_dominantes(dom_top20)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── DETALLE CIRCUITO SELECCIONADO ─────────────────────────────────────────
    st.markdown('<div class="section-title">Detalle por Circuito</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Selecciona un circuito para ver sus ganadores históricos</div>',
                unsafe_allow_html=True)

    circuitos_lista = sorted(df["circuit_name"].dropna().unique())
    circuito_sel = st.selectbox(
        "Circuito",
        circuitos_lista,
        label_visibility="collapsed"
    )

    df_circ = df[df["circuit_name"] == circuito_sel]

    col_a, col_b = st.columns(2)

    with col_a:
        ganadores = (
            df_circ[df_circ["is_win"] == 1]
            .groupby("driver_name")["is_win"].sum()
            .nlargest(10).reset_index()
            .sort_values("is_win")
            .rename(columns={"driver_name": "Piloto", "is_win": "Victorias"})
        )
        fig_gan = px.bar(
            ganadores, x="Victorias", y="Piloto",
            orientation="h",
            color="Victorias",
            color_continuous_scale=[[0, "#3a0000"], [1, ROJO]],
            labels={"Piloto": ""}
        )
        fig_gan.update_layout(
            **PLOTLY_LAYOUT, height=300,
            title=dict(text="Pilotos más ganadores", font=dict(color=TEXTO, size=14)),
            showlegend=False, coloraxis_showscale=False,
            xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO)),
        )
        st.plotly_chart(fig_gan, use_container_width=True)

    with col_b:
        equipos_circ = (
            df_circ[df_circ["is_win"] == 1]
            .groupby("constructor_name")["is_win"].sum()
            .nlargest(10).reset_index()
            .sort_values("is_win")
            .rename(columns={"constructor_name": "Escudería", "is_win": "Victorias"})
        )
        fig_eq = px.bar(
            equipos_circ, x="Victorias", y="Escudería",
            orientation="h",
            color="Victorias",
            color_continuous_scale=[[0, "#001a33"], [1, AZUL]],
            labels={"Escudería": ""}
        )
        fig_eq.update_layout(
            **PLOTLY_LAYOUT, height=300,
            title=dict(text="Escuderías más ganadoras", font=dict(color=TEXTO, size=14)),
            showlegend=False, coloraxis_showscale=False,
            xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO)),
        )
        st.plotly_chart(fig_eq, use_container_width=True)

    # ── PIE DE PÁGINA ─────────────────────────────────────────────────────────
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    render_footer()