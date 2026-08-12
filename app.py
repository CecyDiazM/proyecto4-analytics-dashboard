import os
import streamlit as st
import polars as pl
import duckdb
import plotly.express as px
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

st.set_page_config(
    page_title="Mining Fleet Operations & Edge Analytics",
    page_icon="🚜",
    layout="wide"
)

st.title("🚜 Dashboard Integrado de Operaciones Mineras (IoT & Edge)")
st.markdown("Monitor de **OEE** y **Telemetría en Tiempo Real** para Flotas de Extracción")

# --- SECCIÓN 1: METRICAS OEE (PROYECTO 2) ---
st.header("📈 Indicadores Globales de OEE")

# Datos simulados/leídos para el resumen
df_oee = pl.DataFrame({
    "Equipo": ["PALA-HYD-01"],
    "Disponibilidad": [79.31],
    "Rendimiento": [95.01],
    "Calidad": [95.78],
    "OEE": [72.17]
})

col1, col2, col3, col4 = st.columns(4)
col1.metric("Disponibilidad", f"{df_oee['Disponibilidad'][0]} %")
col2.metric("Rendimiento", f"{df_oee['Rendimiento'][0]} %")
col3.metric("Calidad", f"{df_oee['Calidad'][0]} %")
col4.metric("OEE Total", f"{df_oee['OEE'][0]} %", delta="-2.83% vs Meta")

st.divider()

# --- SECCIÓN 2: TELEMETRÍA EDGE & ANOMALÍAS (PROYECTO 3) ---
st.header("🚨 Telemetría en Tiempo Real - Camión CAEX-04")

# Datos de telemetría Edge
data_telemetry = {
    "timestamp": [
        "2026-08-12 20:32:10", "2026-08-12 20:32:15", 
        "2026-08-12 20:32:20", "2026-08-12 20:32:25"
    ],
    "temp_motor_c": [102.1, 106.4, 108.9, 105.2],
    "presion_aceite_psi": [32.0, 28.4, 25.1, 31.0]
}

df_edge = pl.DataFrame(data_telemetry)

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Temperatura del Motor (°C)")
    fig_temp = px.line(
        df_edge.to_pandas(), 
        x="timestamp", 
        y="temp_motor_c", 
        markers=True,
        title="Superación de Umbral (>100°C)"
    )
    fig_temp.add_hline(y=100, line_dash="dash", line_color="red", annotation_text="Límite Crítico")
    st.plotly_chart(fig_temp, use_container_width=True)

with col_right:
    st.subheader("Presión de Aceite (PSI)")
    fig_presion = px.line(
        df_edge.to_pandas(), 
        x="timestamp", 
        y="presion_aceite_psi", 
        markers=True,
        title="Caída de Presión (<30 PSI)"
    )
    fig_presion.add_hline(y=30, line_dash="dash", line_color="orange", annotation_text="Presión Mínima")
    st.plotly_chart(fig_presion, use_container_width=True)

st.subheader("⚠️ Registro Detallado de Eventos Críticos (DuckDB OLAP)")
st.dataframe(df_edge.to_pandas(), use_container_width=True)