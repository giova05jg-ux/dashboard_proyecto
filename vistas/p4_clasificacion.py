import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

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

def get_flag(nationality):
    return NAT_TO_FLAG.get(nationality, "🏁")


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
        font-size: 0.88rem; letter-spacing: 2.8px;
        text-transform: uppercase; color: #ff4d4d;
        font-weight: 700; margin-bottom: 10px;
    }}
    .page-title {{
        font-size: 2.1rem; font-weight: 800;
        letter-spacing: 1.8px; color: {BLANCO}; line-height: 1.05;
    }}

    /* ─────────────────────────────────────────────
       PREGUNTA ANALÍTICA (card estilizada)
    ───────────────────────────────────────────── */
    .analytical-card {{
        position: relative;
        background:
            linear-gradient(135deg, rgba(225,6,0,0.06), rgba(255,255,255,0.01)),
            linear-gradient(180deg, {CARD_2}, {CARD});
        border: 1px solid rgba(225,6,0,0.30);
        border-left: 4px solid {ROJO};
        border-radius: 14px;
        padding: 16px 20px 14px 20px;
        margin-bottom: 20px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.22), 0 0 20px rgba(225,6,0,0.06);
    }}
    .analytical-card-label {{
        font-size: 0.75rem; letter-spacing: 2px; text-transform: uppercase;
        color: {ROJO}; font-weight: 800; margin-bottom: 6px;
    }}
    .analytical-card-text {{
        font-size: 1.0rem; color: {TEXTO}; font-weight: 500; line-height: 1.4;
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

    /* Selectbox / Multiselect */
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

    /* Tags multiselect */
    [data-testid="stSidebar"] span[data-baseweb="tag"] {{
        background: linear-gradient(135deg, rgba(225,6,0,0.34), rgba(90,10,10,0.42)) !important;
        border: 1px solid rgba(255,95,95,0.42) !important;
        color: #ffffff !important; border-radius: 999px !important;
        font-weight: 700 !important; box-shadow: 0 0 10px rgba(225,6,0,0.18) !important;
    }}
    [data-testid="stSidebar"] span[data-baseweb="tag"] span {{ color: #ffffff !important; }}

    /* Dropdown abierto */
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

    /* Espaciado sidebar */
    [data-testid="stSidebar"] .stMultiSelect  {{ margin-bottom: 18px !important; }}
    [data-testid="stSidebar"] .stSelectSlider {{ margin-bottom: 8px !important; }}
    [data-testid="stSidebar"] .stSlider       {{ margin-bottom: 18px !important; }}

    /* Botones */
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

        # Slider de posición de salida máxima con label personalizado
        st.markdown(
            '<p style="color:#cccccc; font-size:11px; font-weight:600; '
            'letter-spacing:1px; text-transform:uppercase; margin-bottom:2px;">'
            'Posición de salida máxima</p>',
            unsafe_allow_html=True
        )
        grid_max = st.slider(
            "Posición de salida máxima", 1, 20, 20,
            label_visibility="collapsed"
        )

    # Aplicar filtros
    df = df_master[
        (df_master["year"] >= rango[0]) &
        (df_master["year"] <= rango[1])
    ].dropna(subset=["grid", "position"]).copy()

    df = df[(df["grid"] > 0) & (df["position"] > 0) & (df["grid"] <= grid_max)]

    if equipo_sel:
        df = df[df["constructor_name"].isin(equipo_sel)]

    return df, rango, grid_max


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
        <div class="page-title">CLASIFICACIÓN VS RESULTADO</div>
    </div>
    """, unsafe_allow_html=True)

    # ── PREGUNTA ANALÍTICA ────────────────────────────────────────────────────
    st.markdown("""
    <div class="analytical-card">
        <div class="analytical-card-label">Pregunta Analítica</div>
        <div class="analytical-card-text">
            ¿Salir primero en clasificación realmente aumenta las probabilidades de ganar?
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── FILTROS ───────────────────────────────────────────────────────────────
    df, rango, grid_max = render_filtros_sidebar(df_master, tablas)

    # ── KPI CARDS ─────────────────────────────────────────────────────────────
    poles      = df[df["grid"] == 1]
    tasa_pole  = round(poles["is_win"].mean() * 100, 1)  if len(poles)                        > 0 else 0
    top3_sal   = df[df["grid"] <= 3]
    tasa_top3  = round(top3_sal["is_win"].mean() * 100, 1) if len(top3_sal)                   > 0 else 0
    fuera_top5 = df[df["grid"] > 5]
    tasa_fuera = round(fuera_top5["is_win"].mean() * 100, 1) if len(fuera_top5)               > 0 else 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{tasa_pole}%</div>
            <div class="kpi-label">Tasa Victoria desde Pole</div>
            <div class="kpi-sub">Salida desde posición 1</div>
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{tasa_top3}%</div>
            <div class="kpi-label">Tasa Victoria desde Top 3</div>
            <div class="kpi-sub">Salida desde posición 1–3</div>
        </div>""", unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{tasa_fuera}%</div>
            <div class="kpi-label">Tasa Victoria desde P6+</div>
            <div class="kpi-sub">Salida desde posición 6 en adelante</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── SCATTER PLOT ──────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Scatter Plot · Posición de Salida vs Resultado Final</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Cada punto es una carrera · color indica escudería (top 6)</div>',
                unsafe_allow_html=True)

    top6 = (
        df.groupby("constructor_name")["is_win"].sum()
        .nlargest(6).index.tolist()
    )
    df_scatter = df[df["constructor_name"].isin(top6)].copy()

    fig_scatter = px.scatter(
        df_scatter,
        x="grid", y="position",
        color="constructor_name",
        opacity=0.5,
        labels={
            "grid":             "Posición de Salida (Grid)",
            "position":         "Posición Final",
            "constructor_name": "Escudería"
        },
        color_discrete_sequence=[ROJO, "#ff6b6b", "#ffffff", "#aaaaaa", AZUL, "#00cc44"],
        hover_data=["driver_name", "race_name", "year"]
    )
    fig_scatter.add_trace(go.Scatter(
        x=[1, 20], y=[1, 20],
        mode="lines",
        line=dict(color="#444", dash="dash", width=1),
        name="Referencia", showlegend=False
    ))
    fig_scatter.update_layout(
        **PLOTLY_LAYOUT, height=420,
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02,
            bgcolor="rgba(0,0,0,0)", font=dict(color=TEXTO, size=11)
        ),
        xaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS),
                   title="Posición de Salida", range=[0.5, grid_max + 0.5]),
        yaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS),
                   title="Posición Final", autorange="reversed"),
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── HEATMAP ───────────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Heatmap · Tasa de Victoria por Posición de Salida</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-sub">% de victorias obtenidas desde cada posición de salida</div>',
                unsafe_allow_html=True)

    heatmap_data = (
        df[df["grid"] <= 10]
        .groupby("grid")
        .agg(total=("raceId", "count"), victorias=("is_win", "sum"))
        .reset_index()
        .assign(tasa=lambda x: (x["victorias"] / x["total"] * 100).round(1))
    )
    pivot = heatmap_data.set_index("grid")["tasa"].reindex(range(1, 11), fill_value=0)

    fig_heat = go.Figure(data=go.Heatmap(
        z=[pivot.values],
        x=[f"P{i}" for i in range(1, 11)],
        y=["Tasa Victoria %"],
        colorscale=[[0, "#0f0f0f"], [0.3, "#3a0000"], [1, ROJO]],
        text=[[f"{v:.1f}%" for v in pivot.values]],
        texttemplate="%{text}",
        textfont=dict(size=13, color="white"),
        showscale=True,
        colorbar=dict(
            tickfont=dict(color=TEXTO),
            title=dict(text="%", font=dict(color=TEXTO))
        )
    ))
    fig_heat.update_layout(
        **PLOTLY_LAYOUT, height=160,
        xaxis=dict(tickfont=dict(color=TEXTO, size=13)),
        yaxis=dict(tickfont=dict(color=GRIS)),
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── BOXPLOT ───────────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">Boxplot · Distribución de Resultados por Posición de Salida</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Posiciones de salida 1 al 10 · dispersión de resultados finales</div>',
                unsafe_allow_html=True)

    df_box = df[df["grid"] <= 10].copy()
    df_box["grid_label"] = "P" + df_box["grid"].astype(int).astype(str)
    orden = [f"P{i}" for i in range(1, 11)]

    fig_box = px.box(
        df_box,
        x="grid_label", y="position",
        category_orders={"grid_label": orden},
        labels={"grid_label": "Posición de Salida", "position": "Posición Final"},
        color="grid_label",
        color_discrete_sequence=[
            ROJO, "#ff4444", "#ff6666", "#ff8888", "#ffaaaa",
            "#aaaaaa", "#888888", "#666666", "#444444", "#333333"
        ],
    )
    fig_box.update_traces(
        marker=dict(size=3, opacity=0.5),
        line=dict(width=1.5)
    )
    fig_box.update_layout(
        **PLOTLY_LAYOUT, height=380,
        showlegend=False,
        xaxis=dict(gridcolor="#222", tickfont=dict(color=TEXTO)),
        yaxis=dict(gridcolor="#222", tickfont=dict(color=GRIS),
                   title="Posición Final", autorange="reversed"),
    )
    st.plotly_chart(fig_box, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── CONCLUSIÓN ANALÍTICA ──────────────────────────────────────────────────
    st.markdown('<div class="section-title">Conclusión Analítica</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Resumen estadístico del impacto de la posición de salida</div>',
                unsafe_allow_html=True)

    victorias_desde_top3 = int(df[df["grid"] <= 3]["is_win"].sum())
    total_victorias      = int(df["is_win"].sum())
    pct_top3             = round(victorias_desde_top3 / total_victorias * 100, 1) if total_victorias > 0 else 0
    victorias_desde_pole = int(df[df["grid"] == 1]["is_win"].sum())
    pct_pole             = round(victorias_desde_pole / total_victorias * 100, 1) if total_victorias > 0 else 0
    ventaja              = round(tasa_pole - tasa_fuera, 1)

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{pct_pole}%</div>
            <div class="kpi-label">De victorias vienen de Pole</div>
            <div class="kpi-sub">{victorias_desde_pole} de {total_victorias} victorias</div>
        </div>""", unsafe_allow_html=True)

    with col_b:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{pct_top3}%</div>
            <div class="kpi-label">De victorias vienen del Top 3</div>
            <div class="kpi-sub">{victorias_desde_top3} de {total_victorias} victorias</div>
        </div>""", unsafe_allow_html=True)

    with col_c:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">+{ventaja}pp</div>
            <div class="kpi-label">Ventaja Pole vs P6+</div>
            <div class="kpi-sub">Puntos porcentuales de diferencia</div>
        </div>""", unsafe_allow_html=True)

    # ── PIE DE PÁGINA ─────────────────────────────────────────────────────────
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    render_footer()