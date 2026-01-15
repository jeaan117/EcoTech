import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="EcoTech Ledger - Univ. Proyect", page_icon="🌱")

# 1. Base de Datos Local (Pequeña para el proyecto)
data = {
    "Producto": ["iPhone 15", "Samsung Galaxy S23", "MacBook Air M2", "Dell XPS 13", "Sony WH-1000XM5"],
    "Marca": ["Apple", "Samsung", "Apple", "Dell", "Sony"],
    "Huella_CO2_kg": [66, 70, 147, 220, 21],
    "Reparabilidad": [4.5, 3.5, 3.0, 7.0, 5.0],
    "Material_Reciclado_%": [20, 15, 40, 25, 30]
}

df = pd.DataFrame(data)

# 2. Lógica del Sistema de Información (Algoritmo)
def calcular_score(row):
    # Fórmula: + peso al reciclaje y reparabilidad, - peso al CO2
    score = (row['Reparabilidad'] * 10) + (row['Material_Reciclado_%'] / 2) - (row['Huella_CO2_kg'] * 0.1)
    return max(0, min(100, round(score + 50))) # Normalizado a 100

df['Eco_Score'] = df.apply(calcular_score, axis=1)

# 3. Interfaz de Usuario (Frontend)
st.title("🌱 EcoTech Ledger")
st.subheader("Sistema de Información de Impacto Ambiental")

# Buscador
busqueda = st.selectbox("Selecciona un dispositivo para analizar:", df['Producto'])

# Mostrar resultados al seleccionar
if busqueda:
    producto_info = df[df['Producto'] == busqueda].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Eco-Score", f"{producto_info['Eco_Score']}/100")
    col2.metric("Huella CO2", f"{producto_info['Huella_CO2_kg']} kg")
    col3.metric("Reparabilidad", f"{producto_info['Reparabilidad']}/10")

    st.write(f"**Análisis:** El {busqueda} de la marca **{producto_info['Marca']}** tiene un impacto basado en {producto_info['Material_Reciclado_%']}% de materiales reciclados.")

    # Comparativa visual
    st.bar_chart(df.set_index('Producto')['Eco_Score'])