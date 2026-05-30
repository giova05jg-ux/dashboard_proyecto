import pandas as pd
import streamlit as st
import plotly.express as px

BG = "#07080C"
PANEL = "#10131D"
TEXT = "#F5F7FB"
MUTED = "#9AA3B2"

RED = "#E10600"
GOLD = "#F7C948"
CYAN = "#2DD4BF"
BLUE = "#60A5FA"
VIOLET = "#A78BFA"
GREEN = "#34D399"
ORANGE = "#FB923C"

COLORWAY = [
    CYAN,
    GOLD,
    BLUE,
    VIOLET,
    GREEN,
    ORANGE,
    "#F472B6",
    "#A3E635"
]

PLOTLY_LAYOUT = dict(
    paper_bgcolor=PANEL,
    plot_bgcolor=PANEL,
    font=dict(family="Inter", color=TEXT, size=12),
    margin=dict(l=18, r=18, t=52, b=24),
    colorway=COLORWAY,
    hoverlabel=dict(
        bgcolor="#0B0D14",
        font_size=12,
        font_family="Inter"
    ),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    )
)


def hero(title, subtitle, crumb="F1 PODIUM INTELLIGENCE"):
    st.markdown(
        f"""
        <div class="hero">
            <div class="crumb">{crumb}</div>
            <div class="title">{title}</div>
            <div class="subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def kpi(label, value, sub="", accent=CYAN):
    st.markdown(
        f"""
        <div class="kpi-card" style="--accent:{accent};">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section(title, sub=""):
    st.markdown(
        f"""
        <div class="section-head">
            <div>
                <div class="section-title">{title}</div>
                <div class="section-sub">{sub}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def insight(text):
    st.markdown(
        f'<div class="insight-box">{text}</div>',
        unsafe_allow_html=True
    )


def question(text):
    st.markdown(
        f"""
        <div class="question-box">
            <b>Pregunta analítica</b><br>
            {text}
        </div>
        """,
        unsafe_allow_html=True
    )


def common_filters(
    df_master,
    tablas,
    key_prefix="",
    include_driver=False,
    include_team=True,
    include_circuit=False,
    include_nat=False
):
    years = sorted(tablas["races"]["year"].dropna().astype(int).unique())

    rango = st.sidebar.select_slider(
        "Temporada",
        options=years,
        value=(min(years), max(years)),
        key=f"{key_prefix}_years"
    )

    df = df_master[
        (df_master["year"] >= rango[0]) &
        (df_master["year"] <= rango[1])
    ].copy()

    selected = {"rango": rango}

    if include_driver:
        vals = sorted(df["driver_name"].dropna().unique())
        sel = st.sidebar.multiselect(
            "Piloto",
            vals,
            placeholder="Todos",
            key=f"{key_prefix}_driver"
        )
        if sel:
            df = df[df["driver_name"].isin(sel)]
        selected["pilotos"] = sel

    if include_team:
        vals = sorted(df["constructor_name"].dropna().unique())
        sel = st.sidebar.multiselect(
            "Escudería",
            vals,
            placeholder="Todas",
            key=f"{key_prefix}_team"
        )
        if sel:
            df = df[df["constructor_name"].isin(sel)]
        selected["equipos"] = sel

    if include_circuit:
        vals = sorted(df["circuit_name"].dropna().unique())
        sel = st.sidebar.multiselect(
            "Circuito",
            vals,
            placeholder="Todos",
            key=f"{key_prefix}_circuit"
        )
        if sel:
            df = df[df["circuit_name"].isin(sel)]
        selected["circuitos"] = sel

    if include_nat:
        vals = sorted(df["driver_nationality"].dropna().unique())
        sel = st.sidebar.multiselect(
            "Nacionalidad piloto",
            vals,
            placeholder="Todas",
            key=f"{key_prefix}_nat"
        )
        if sel:
            df = df[df["driver_nationality"].isin(sel)]
        selected["nacionalidades"] = sel

    return df, selected


def empty_state():
    st.warning(
        "No hay datos para los filtros seleccionados. Ajusta temporada, piloto, escudería o circuito."
    )