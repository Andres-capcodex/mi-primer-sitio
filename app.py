import streamlit as st

st.set_page_config(page_title="Mi Primer Sitio", layout="wide")

st.title("🌍 Mi Primer Sitio Web en Python")
st.subheader("Creado con Streamlit y publicado gratis")

st.write("""
¡Bienvenido a mi página!  
Este es mi primer sitio web hecho en Python y publicado en Internet sin gastar un peso.
""")

nombre = st.text_input("Escribe tu nombre")
if nombre:
    st.success(f"Hola {nombre}, ¡gracias por visitar mi sitio!")

st.write("Aquí tienes un gráfico de ejemplo:")

import pandas as pd
import numpy as np
import plotly.express as px

# Datos aleatorios
df = pd.DataFrame({
    "x": np.arange(1, 11),
    "y": np.random.randint(10, 100, 10)
})

fig = px.line(df, x="x", y="y", title="Gráfico de ejemplo")
st.plotly_chart(fig)
