import streamlit as st
import pandas as pd
import datetime
import os

# CONFIGURACIÓN DE IDENTIDAD DEL SISTEMA
st.set_page_config(page_title="Habit Tracker - Sistema de Potencia", layout="wide")
st.title("🥾 Sistema de Trackeo de Hábitos: Modo Ejecución")

# 1. GESTIÓN DE DATOS (PERSISTENCIA)
DATA_FILE = "habit_logs.csv"

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Fecha", "Habito", "Completado"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

df_logs = load_data()

# 2. DEFINICIÓN DE LA RUTA (TUS HÁBITOS)
# Aquí defines tus variables de entrada
mis_habitos = ["Escalada/Entrenamiento", "Lectura Técnica", "Deep Work (GHL/Sistemas)", "Meditación/Foco"]

# 3. INTERFAZ DE LOGGING (EL "CHECK-IN" DIARIO)
with st.sidebar:
    st.header("Entrada de Datos")
    fecha_hoy = st.date_input("Fecha de registro", datetime.date.today())
    
    with st.form("habit_form"):
        st.write(f"Registro para: {fecha_hoy}")
        status = {}
        for h in mis_habitos:
            status[h] = st.checkbox(h)
        
        if st.form_submit_button("Guardar Ejecución"):
            new_entries = []
            for h, val in status.items():
                new_entries.append({"Fecha": str(fecha_hoy), "Habito": h, "Completado": val})
            
            # Evitar duplicados para la misma fecha
            df_logs = df_logs[df_logs['Fecha'] != str(fecha_hoy)]
            df_logs = pd.concat([df_logs, pd.DataFrame(new_entries)], ignore_index=True)
            save_data(df_logs)
            st.success("Semaforización actualizada.")

# 4. DASHBOARD DE MÉTRICAS (VISUALIZACIÓN DE POTENCIA)
st.header("📊 Métricas de Estabilidad Operativa")

if not df_logs.empty:
    df_logs['Fecha'] = pd.to_datetime(df_logs['Fecha'])
    
    # KPIs Principales
    col1, col2, col3 = st.columns(3)
    
    total_dias = df_logs['Fecha'].nunique()
    cumplimiento_total = (df_logs[df_logs['Completado'] == True].shape[0] / df_logs.shape[0]) * 100
    
    col1.metric("Días Activos", total_dias)
    col2.metric("Tasa de Adherencia", f"{cumplimiento_total:.1f}%")
    col3.metric("Status del Sistema", "ESTABLE" if cumplimiento_total > 70 else "CRÍTICO")

    # Gráfico de Progreso Temporal
    st.subheader("Análisis de Consistencia")
    df_daily = df_logs.groupby('Fecha')['Completado'].mean().reset_index()
    st.line_chart(data=df_daily, x='Fecha', y='Completado')

    # Desglose por Hábito
    st.subheader("Rendimiento por Categoría")
    df_habitos = df_logs.groupby('Habito')['Completado'].mean().sort_values() * 100
    st.bar_chart(df_habitos)

else:
    st.info("Esperando entrada de datos para generar lectura de ruta...")
