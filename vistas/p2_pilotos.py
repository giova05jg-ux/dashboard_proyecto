import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import pandas as pd

# ── Colores globales (idénticos al sistema F1) ────────────────────────────────
ROJO    = "#e10600"
FONDO   = "#0f0f0f"
CARD    = "#17191c"
CARD_2  = "#1b1e22"
TEXTO   = "#f0f0f0"
GRIS    = "#9fa6ad"
GRIS_2  = "#7f8790"
BLANCO  = "#ffffff"
AZUL    = "#0088ff"
VERDE   = "#00cc44"
AMBAR   = "#ffaa00"
DORADO  = "#f4c542"
AZUL_F1 = "#6c8cff"

PLOTLY_LAYOUT = dict(
    paper_bgcolor=CARD,
    plot_bgcolor=CARD,
    font=dict(family="Roboto", color=TEXTO, size=12),
    margin=dict(l=16, r=16, t=40, b=16),
)

# ── Nacionalidades ────────────────────────────────────────────────────────────
NACIONALIDAD_MAP = {
    "American": ("Estadounidense", "🇺🇸"), "Argentine": ("Argentino", "🇦🇷"),
    "Australian": ("Australiano", "🇦🇺"), "Austrian": ("Austriaco", "🇦🇹"),
    "Belgian": ("Belga", "🇧🇪"), "Brazilian": ("Brasileño", "🇧🇷"),
    "British": ("Británico", "🇬🇧"), "Canadian": ("Canadiense", "🇨🇦"),
    "Chilean": ("Chileno", "🇨🇱"), "Chinese": ("Chino", "🇨🇳"),
    "Colombian": ("Colombiano", "🇨🇴"), "Czech": ("Checo", "🇨🇿"),
    "Danish": ("Danés", "🇩🇰"), "Dutch": ("Neerlandés", "🇳🇱"),
    "Finnish": ("Finlandés", "🇫🇮"), "French": ("Francés", "🇫🇷"),
    "German": ("Alemán", "🇩🇪"), "Hungarian": ("Húngaro", "🇭🇺"),
    "Indian": ("Indio", "🇮🇳"), "Irish": ("Irlandés", "🇮🇪"),
    "Italian": ("Italiano", "🇮🇹"), "Japanese": ("Japonés", "🇯🇵"),
    "Malaysian": ("Malasio", "🇲🇾"), "Mexican": ("Mexicano", "🇲🇽"),
    "Monegasque": ("Monegasco", "🇲🇨"), "New Zealander": ("Neozelandés", "🇳🇿"),
    "Polish": ("Polaco", "🇵🇱"), "Portuguese": ("Portugués", "🇵🇹"),
    "Rhodesian": ("Rodesiano", "🇿🇼"), "Russian": ("Ruso", "🇷🇺"),
    "South African": ("Sudafricano", "🇿🇦"), "Spanish": ("Español", "🇪🇸"),
    "Swedish": ("Sueco", "🇸🇪"), "Swiss": ("Suizo", "🇨🇭"),
    "Thai": ("Tailandés", "🇹🇭"), "Uruguayan": ("Uruguayo", "🇺🇾"),
    "Venezuelan": ("Venezolano", "🇻🇪"),
}

def traducir_nacionalidad(nac):
    return NACIONALIDAD_MAP.get(nac, (nac, "🏳️"))[0]

def bandera_nacionalidad(nac):
    return NACIONALIDAD_MAP.get(nac, (nac, "🏳️"))[1]


# ── Estilos globales F1 ───────────────────────────────────────────────────────
def inyectar_estilos():
    st.markdown(f"""
    <style>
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

    /* ── HEADER ── */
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
        left: 0; bottom: 0;
        width: 100%; height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.95) 14%,
            rgba(255,92,92,1) 50%, rgba(225,6,0,0.95) 86%,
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
    .page-description {{
        font-size: 0.97rem;
        color: #b0b8c1;
        margin-top: 10px;
        line-height: 1.6;
        max-width: 720px;
    }}

    /* ── KPI CARDS ── */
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
        left: 0; top: 0;
        width: 100%; height: 2px;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.05) 0%, rgba(225,6,0,0.95) 18%,
            rgba(255,100,100,1) 50%, rgba(225,6,0,0.95) 82%,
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

    /* ── DIVISORES Y SECCIONES ── */
    .red-divider {{
        width: 100%;
        height: 2px;
        margin: 18px 0 22px 0;
        background: linear-gradient(90deg,
            rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.95) 15%,
            rgba(255,92,92,1) 50%, rgba(225,6,0,0.95) 85%,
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
        color: {GRIS};
        margin-bottom: 10px;
    }}

    /* ── SIDEBAR ── */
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

    /* ── MULTISELECT / SELECTBOX ── */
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
    [data-testid="stSidebar"] div[data-baseweb="select"] span {{
        color: #aeb5bd !important;
        font-weight: 500 !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"] input {{
        color: #ffffff !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"] svg {{
        fill: #cfd4da !important;
        color: #cfd4da !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="select"]:hover svg {{
        fill: #ff4d4d !important;
        color: #ff4d4d !important;
    }}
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

    /* ── DROPDOWN ABIERTO ── */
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
    div[data-baseweb="popover"] ::-webkit-scrollbar {{ width: 8px; }}
    div[data-baseweb="popover"] ::-webkit-scrollbar-track {{ background: #111315; }}
    div[data-baseweb="popover"] ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, #e10600, #6b0707);
        border-radius: 999px;
    }}

    /* ── SLIDER ── */
    [data-testid="stSidebar"] [data-testid="stSlider"] label {{
        color: #d3d7dc !important;
        font-size: 12px !important;
        font-weight: 800 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }}
    [data-testid="stSidebar"] div[data-baseweb="slider"] div[role="presentation"] > div:nth-child(3) {{
        background: linear-gradient(90deg, #00c853, #e10600) !important;
        height: 4px !important;
        border-radius: 999px !important;
        box-shadow: 0 0 10px rgba(225,6,0,0.30) !important;
    }}
    [data-testid="stSidebar"] [data-testid="stSlider"] div[data-baseweb="slider"] div[role="slider"]:first-of-type {{
        background: #00c853 !important;
        border: 2px solid #00ff6a !important;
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
        background: #17191c !important;
        border: 1px solid rgba(225,6,0,0.8) !important;
        color: #ffffff !important;
        border-radius: 8px !important;
        box-shadow: 0 0 14px rgba(225,6,0,0.25) !important;
    }}
    [data-testid="stSidebar"] .stMultiSelect {{ margin-bottom: 18px !important; }}
    [data-testid="stSidebar"] .stSlider {{ margin-bottom: 18px !important; }}

    /* ── BOTONES ── */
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


# ── Filtros sidebar ───────────────────────────────────────────────────────────
def render_filtros_sidebar(df_master, tablas):
    with st.sidebar:
        st.markdown(
            '<p style="color:#cccccc; font-size:13px; font-weight:600; '
            'letter-spacing:1.5px; text-transform:uppercase; margin-bottom:8px;">'
            'FILTROS</p>',
            unsafe_allow_html=True
        )

        años = sorted(tablas["races"]["year"].dropna().unique().astype(int))
        año_min, año_max = min(años), max(años)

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

        # Escudería
        equipos_disp = sorted(df_master["constructor_name"].dropna().unique())
        equipo_sel = st.multiselect(
            "ESCUDERÍA",
            options=equipos_disp,
            placeholder="Todas las escuderías"
        )

        # Nacionalidad con bandera
        nacionalidades_orig = sorted(df_master["driver_nationality"].dropna().unique())
        nac_opciones = {
            nac: f"{bandera_nacionalidad(nac)}  {traducir_nacionalidad(nac)}"
            for nac in nacionalidades_orig
        }
        nac_sel = st.multiselect(
            "NACIONALIDAD",
            options=list(nac_opciones.keys()),
            format_func=lambda x: nac_opciones.get(x, x),
            placeholder="Todas las nacionalidades"
        )

    df = df_master[
        (df_master["year"] >= rango[0]) &
        (df_master["year"] <= rango[1])
    ].copy()
    if equipo_sel:
        df = df[df["constructor_name"].isin(equipo_sel)]
    if nac_sel:
        df = df[df["driver_nationality"].isin(nac_sel)]

    df["Nacionalidad_ES"]     = df["driver_nationality"].apply(traducir_nacionalidad)
    df["Bandera"]             = df["driver_nationality"].apply(bandera_nacionalidad)
    df["Nacionalidad Visual"] = df["Bandera"] + "  " + df["Nacionalidad_ES"]

    return df, rango


# ── Tabla HTML pilotos con diseño F1 ─────────────────────────────────────────
def render_tabla_pilotos(df_tabla):
    filas_html = ""
    for i, row in df_tabla.iterrows():
        wr = row.get("Win Rate %", 0)
        bar_w = min(max(float(wr), 0), 100)
        win_rate_cell = (
            '<div style="display:flex;align-items:center;gap:8px;justify-content:flex-end;">'
            '<div style="width:60px;height:5px;border-radius:3px;background:rgba(255,255,255,0.08);overflow:hidden;">'
            f'<div style="width:{bar_w}%;height:100%;background:#e10600;border-radius:3px;"></div>'
            '</div>'
            f'<span>{wr}%</span>'
            '</div>'
        )
        filas_html += (
            "<tr>"
            f'<td class="piloto-col">{row["Piloto"]}</td>'
            f'<td class="nac-col">{row["Nacionalidad"]}</td>'
            f'<td class="num-col">{int(row["Carreras"])}</td>'
            f'<td class="vic-col">{int(row["Victorias"])}</td>'
            f'<td class="num-col">{int(row["Podios"])}</td>'
            f'<td class="num-col">{row["Pts/Carrera"]}</td>'
            f'<td class="num-col">{win_rate_cell}</td>'
            "</tr>"
        )

    css = """
        body { margin:0; padding:0; background:transparent; font-family:'Roboto',sans-serif; }
        .custom-table-wrapper {
            position: relative;
            background: linear-gradient(180deg, #1b1e22, #17191c);
            border: 1px solid rgba(255,255,255,0.07);
            border-radius: 16px;
            overflow: auto;
            max-height: 460px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.03);
        }
        .custom-table-wrapper::before {
            content:""; display:block; height:2px;
            position: sticky; top:0; z-index:3;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.05) 0%, rgba(225,6,0,0.9) 18%,
                rgba(255,100,100,1) 50%, rgba(225,6,0,0.9) 82%,
                rgba(225,6,0,0.05) 100%);
            box-shadow: 0 0 10px rgba(225,6,0,0.3);
        }
        table { width:100%; border-collapse:collapse; font-size:0.86rem; }
        thead { position:sticky; top:2px; z-index:2; }
        thead tr { background: rgba(225,6,0,0.10); }
        thead th {
            padding:12px 14px; text-align:left;
            font-size:0.72rem; letter-spacing:1.6px;
            text-transform:uppercase; color:#9fa6ad; font-weight:700;
            border-bottom:1px solid rgba(255,255,255,0.06);
            white-space:nowrap;
        }
        thead th:first-child { padding-left:20px; }
        thead th:not(:first-child):not(:nth-child(2)) { text-align:right; }
        tbody tr { border-bottom:1px solid rgba(255,255,255,0.04); transition: background 0.15s ease; }
        tbody tr:last-child { border-bottom:none; }
        tbody tr:hover { background: rgba(255,255,255,0.04); }
        tbody td { padding:10px 14px; color:#f0f0f0; font-weight:500; white-space:nowrap; }
        .piloto-col { padding-left:20px !important; color:#ffffff !important; font-weight:700 !important; }
        .nac-col { color:#c8cdd2 !important; font-weight:500 !important; }
        .num-col { text-align:right; font-variant-numeric:tabular-nums; color:#9fa6ad; }
        .vic-col { color:#d0d5da !important; font-weight:700 !important; text-align:right; }
    """

    html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<style>" + css + "</style>"
        "</head><body>"
        "<div class='custom-table-wrapper'>"
        "<table>"
        "<thead><tr>"
        "<th>Piloto</th><th>Nacionalidad</th><th>Carreras</th>"
        "<th>Victorias</th><th>Podios</th><th>Pts/Car.</th><th>Win Rate</th>"
        "</tr></thead>"
        "<tbody>" + filas_html + "</tbody>"
        "</table></div>"
        "</body></html>"
    )
    components.html(html, height=480, scrolling=False)


# ── Footer animado (idéntico al sistema F1) ───────────────────────────────────
def render_footer():
    footer_css = """
        * { box-sizing:border-box; margin:0; padding:0; }
        body { background:transparent; font-family:'Roboto',sans-serif; padding:28px; }
        .footer-wrapper { position:relative; }
        .footer-card {
            position:relative;
            background: linear-gradient(135deg, rgba(255,255,255,0.028), rgba(255,255,255,0.012)),
                        linear-gradient(180deg, #1b1e22, #17191c);
            border:1px solid rgba(255,255,255,0.09);
            border-radius:18px;
            padding:20px 32px;
            text-align:center;
            box-shadow: 0 10px 28px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.04);
        }
        .footer-card::before {
            content:""; position:absolute; left:0; top:0;
            width:100%; height:2px; border-radius:18px 18px 0 0;
            background: linear-gradient(90deg,
                rgba(225,6,0,0.0) 0%, rgba(225,6,0,0.9) 15%,
                rgba(255,92,92,1) 50%, rgba(225,6,0,0.9) 85%,
                rgba(225,6,0,0.0) 100%);
            box-shadow: 0 0 14px rgba(225,6,0,0.4);
        }
        .footer-text {
            font-size:0.95rem; font-weight:600; letter-spacing:0.6px;
            background: linear-gradient(90deg, #ff5555 0%, #ffffff 35%, #ffffff 65%, #ff5555 100%);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;
        }
        .footer-sep { color:#e10600; -webkit-text-fill-color:#e10600; margin:0 10px; font-weight:700; }
        #car-mover {
            position:absolute; width:48px; height:22px;
            pointer-events:none; z-index:10; top:0; left:0;
            filter:drop-shadow(0 0 7px rgba(225,6,0,0.9));
        }
    """

    footer_js = """
    (function() {
        var car=document.getElementById('car-mover'), wrapper=document.getElementById('footer-wrapper');
        var CAR_W=48, CAR_H=22, RADIUS=20;
        function perimeter(W,H){return 2*(W-2*RADIUS)+2*(H-2*RADIUS)+2*Math.PI*RADIUS;}
        function getPoint(W,H,dist){
            var P=perimeter(W,H); dist=((dist%P)+P)%P;
            var s1=W-2*RADIUS, arc=Math.PI/2*RADIUS, s2=H-2*RADIUS, x,y,angle;
            if(dist<s1){x=RADIUS+dist;y=0;angle=0;}
            else if(dist<s1+arc){var t=(dist-s1)/arc*(Math.PI/2);x=W-RADIUS+Math.sin(t)*RADIUS;y=RADIUS-Math.cos(t)*RADIUS;angle=t*180/Math.PI;}
            else if(dist<s1+arc+s2){x=W;y=RADIUS+(dist-s1-arc);angle=90;}
            else if(dist<s1+arc+s2+arc){var t=(dist-s1-arc-s2)/arc*(Math.PI/2);x=W-RADIUS+Math.cos(t)*RADIUS;y=H-RADIUS+Math.sin(t)*RADIUS;angle=90+t*180/Math.PI;}
            else if(dist<s1+arc+s2+arc+s1){x=W-RADIUS-(dist-s1-arc-s2-arc);y=H;angle=180;}
            else if(dist<s1+arc+s2+arc+s1+arc){var t=(dist-s1-arc-s2-arc-s1)/arc*(Math.PI/2);x=RADIUS-Math.sin(t)*RADIUS;y=H-RADIUS+Math.cos(t)*RADIUS;angle=180+t*180/Math.PI;}
            else if(dist<s1+arc+s2+arc+s1+arc+s2){x=0;y=H-RADIUS-(dist-s1-arc-s2-arc-s1-arc);angle=270;}
            else{var t=(dist-s1-arc-s2-arc-s1-arc-s2)/arc*(Math.PI/2);x=RADIUS-Math.cos(t)*RADIUS;y=RADIUS-Math.sin(t)*RADIUS;angle=270+t*180/Math.PI;}
            return{x:x,y:y,angle:angle};
        }
        var startTime=null, DURATION=5500;
        function animate(ts){
            if(!startTime)startTime=ts;
            var rect=wrapper.getBoundingClientRect(), W=rect.width, H=rect.height;
            var dist=((ts-startTime)%DURATION)/DURATION*perimeter(W,H);
            var p=getPoint(W,H,dist);
            car.style.left=(p.x-CAR_W/2)+'px'; car.style.top=(p.y-CAR_H/2)+'px';
            car.style.transform='rotate('+p.angle+'deg)';
            requestAnimationFrame(animate);
        }
        requestAnimationFrame(animate);
    })();
    """

    footer_html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<style>" + footer_css + "</style>"
        "</head><body>"
        "<div class='footer-wrapper' id='footer-wrapper'>"
        "<div id='car-mover'>"
        "<svg viewBox='0 0 48 22' fill='none' xmlns='http://www.w3.org/2000/svg' width='48' height='22'>"
        "<rect x='2' y='7' width='38' height='9' rx='4' fill='#e10600'/>"
        "<rect x='13' y='3' width='16' height='8' rx='3' fill='#cc0000'/>"
        "<rect x='0' y='5' width='6' height='3' rx='1.5' fill='#ffffff'/>"
        "<rect x='1' y='3' width='4' height='6' rx='1' fill='#bbbbbb'/>"
        "<rect x='40' y='6' width='7' height='3' rx='1.5' fill='#ffffff'/>"
        "<circle cx='10' cy='16' r='4' fill='#1a1a1a'/>"
        "<circle cx='10' cy='16' r='2' fill='#444'/>"
        "<circle cx='35' cy='16' r='4' fill='#1a1a1a'/>"
        "<circle cx='35' cy='16' r='2' fill='#444'/>"
        "<rect x='17' y='4.5' width='8' height='1.5' rx='0.75' fill='rgba(255,255,255,0.3)'/>"
        "<circle cx='39' cy='10' r='1.5' fill='#ffcc00'/>"
        "</svg></div>"
        "<div class='footer-card'>"
        "<div class='footer-text'>"
        "Proyecto Visualización de Datos"
        "<span class='footer-sep'>|</span>"
        "Pablo Cendales &nbsp;&#8211;&nbsp; Giovanni Jiménez"
        "</div></div></div>"
        "<script>" + footer_js + "</script>"
        "</body></html>"
    )
    components.html(footer_html, height=130, scrolling=False)


# ── Función principal ─────────────────────────────────────────────────────────
def mostrar(df_master, tablas):

    inyectar_estilos()

    # ── FILTROS ───────────────────────────────────────────────────────────────
    df, rango = render_filtros_sidebar(df_master, tablas)

    # ── ENCABEZADO ────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="page-header">
        <div class="page-breadcrumb">FÓRMULA 1 · ANALYTICS</div>
        <div class="page-title">PILOTOS</div>
        <div class="page-description">
            Análisis individual del desempeño histórico de los pilotos:
            victorias, podios, puntos acumulados y nacionalidades con mayor presencia
            en la lucha por el primer lugar.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs ──────────────────────────────────────────────────────────────────
    total_pilotos = df["driver_name"].nunique()
    top_piloto    = df.groupby("driver_name")["is_win"].sum().idxmax() \
                    if df["is_win"].sum() > 0 else "-"
    wins_top      = int(df.groupby("driver_name")["is_win"].sum().max()) \
                    if df["is_win"].sum() > 0 else 0
    tasa_pole     = round(
        df[df["grid"] == 1]["is_win"].mean() * 100, 1
    ) if len(df[df["grid"] == 1]) > 0 else 0
    nac_top       = (
        df[df["is_win"] == 1]
        .groupby("driver_nationality")["is_win"].sum().idxmax()
    ) if df["is_win"].sum() > 0 else "-"
    nac_top_es    = f"{bandera_nacionalidad(nac_top)} {traducir_nacionalidad(nac_top)}"

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_pilotos}</div>
            <div class="kpi-label">Pilotos Analizados</div>
            <div class="kpi-sub">{rango[0]} – {rango[1]}</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{wins_top}</div>
            <div class="kpi-label">Victorias · Líder</div>
            <div class="kpi-sub">{top_piloto}</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{tasa_pole}%</div>
            <div class="kpi-label">Tasa Pole → Victoria</div>
            <div class="kpi-sub">Período seleccionado</div>
        </div>""", unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{nac_top_es}</div>
            <div class="kpi-label">Nac. más ganadora</div>
            <div class="kpi-sub">Por victorias totales</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── FILA 1: TOP VICTORIAS Y PODIOS ────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-title">Top 15 · Victorias</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Pilotos con más primeros lugares en el período</div>',
                    unsafe_allow_html=True)
        top_vic = (
            df.groupby("driver_name")["is_win"]
            .sum().nlargest(15).reset_index().sort_values("is_win")
        )
        fig_vic = px.bar(
            top_vic, x="is_win", y="driver_name", orientation="h",
            labels={"is_win": "Victorias", "driver_name": ""}, text="is_win"
        )
        fig_vic.update_traces(
            marker_color=DORADO,
            textposition="outside",
            textfont=dict(color=BLANCO, size=11)
        )
        fig_vic.update_layout(
            **PLOTLY_LAYOUT, height=430, showlegend=False,
            xaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO))
        )
        st.plotly_chart(fig_vic, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">Top 15 · Podios</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Pilotos con más llegadas al podio</div>',
                    unsafe_allow_html=True)
        top_pod = (
            df.groupby("driver_name")["is_podium"]
            .sum().nlargest(15).reset_index().sort_values("is_podium")
        )
        fig_pod = px.bar(
            top_pod, x="is_podium", y="driver_name", orientation="h",
            labels={"is_podium": "Podios", "driver_name": ""}, text="is_podium"
        )
        fig_pod.update_traces(
            marker_color=AZUL_F1,
            textposition="outside",
            textfont=dict(color=BLANCO, size=11)
        )
        fig_pod.update_layout(
            **PLOTLY_LAYOUT, height=430, showlegend=False,
            xaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO))
        )
        st.plotly_chart(fig_pod, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── FILA 2: EVOLUCIÓN Y NACIONALIDADES ────────────────────────────────────
    col3, col4 = st.columns([3, 2])

    with col3:
        st.markdown('<div class="section-title">Evolución de Puntos</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Top 5 pilotos · puntos acumulados por temporada</div>',
                    unsafe_allow_html=True)
        top5_pilotos = (
            df.groupby("driver_name")["points"].sum().nlargest(5).index.tolist()
        )
        df_evol = (
            df[df["driver_name"].isin(top5_pilotos)]
            .groupby(["year", "driver_name"])["points"].sum().reset_index()
        )
        fig_evol = px.line(
            df_evol, x="year", y="points", color="driver_name", markers=True,
            labels={"year": "Temporada", "points": "Puntos", "driver_name": "Piloto"},
            color_discrete_sequence=[DORADO, BLANCO, "#b8b8b8", "#7e7e7e", ROJO]
        )
        fig_evol.update_layout(
            **PLOTLY_LAYOUT, height=360,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0,
                        bgcolor="rgba(0,0,0,0)", font=dict(color=TEXTO, size=11)),
            xaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickfont=dict(color=GRIS))
        )
        st.plotly_chart(fig_evol, use_container_width=True)

    with col4:
        st.markdown('<div class="section-title">Victorias por Nacionalidad</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Top 10 países · con bandera</div>',
                    unsafe_allow_html=True)
        nac_vic = (
            df[df["is_win"] == 1]
            .groupby("Nacionalidad Visual")["is_win"].sum()
            .nlargest(10).reset_index().sort_values("is_win")
            .rename(columns={"Nacionalidad Visual": "País", "is_win": "Victorias"})
        )
        fig_nac = px.bar(
            nac_vic, x="Victorias", y="País", orientation="h",
            labels={"País": ""}, text="Victorias"
        )
        fig_nac.update_traces(
            marker_color=VERDE,
            textposition="outside",
            textfont=dict(color=BLANCO, size=11)
        )
        fig_nac.update_layout(
            **PLOTLY_LAYOUT, height=360, showlegend=False,
            xaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickfont=dict(color=GRIS)),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(color=TEXTO))
        )
        st.plotly_chart(fig_nac, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── TABLA DETALLE ─────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Tabla Detalle · Pilotos</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Estadísticas completas en el período seleccionado</div>',
                unsafe_allow_html=True)

    tabla_pilotos = (
        df.groupby(["driver_name", "driver_nationality"])
        .agg(
            Carreras=("raceId", "nunique"),
            Victorias=("is_win", "sum"),
            Podios=("is_podium", "sum"),
            Puntos=("points", "sum"),
        )
        .reset_index()
        .rename(columns={"driver_name": "Piloto", "driver_nationality": "Nacionalidad"})
        .sort_values("Victorias", ascending=False)
        .reset_index(drop=True)
    )
    tabla_pilotos["Nacionalidad"] = tabla_pilotos["Nacionalidad"].apply(
        lambda x: f"{bandera_nacionalidad(x)}  {traducir_nacionalidad(x)}"
    )
    tabla_pilotos["Pts/Carrera"] = (tabla_pilotos["Puntos"] / tabla_pilotos["Carreras"]).round(1)
    tabla_pilotos["Win Rate %"]  = (tabla_pilotos["Victorias"] / tabla_pilotos["Carreras"] * 100).round(1)
    tabla_pilotos = tabla_pilotos.drop(columns=["Puntos"])

    render_tabla_pilotos(tabla_pilotos)

    # ── PIE DE PÁGINA ─────────────────────────────────────────────────────────
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    render_footer()