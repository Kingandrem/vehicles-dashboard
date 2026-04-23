import pandas as pd
import plotly.express as px
import streamlit as st

# Cargar el dataset
car_data = pd.read_csv('vehicles_us.csv')

# ============================================
# ENCABEZADOS
# ============================================
st.header('Análisis de anuncios de venta de coches')
st.write('Aplicación interactiva para explorar el conjunto de datos de anuncios de venta de coches usados en EE.UU.')

# ============================================
# HISTOGRAMA CON BOTÓN
# ============================================
st.subheader('Distribución del odómetro')

hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
    
    # Crear histograma
    fig = px.histogram(car_data, x='odometer', 
                       title='Distribución del odómetro',
                       nbins=50)
    
    # Mostrar el gráfico en la app
    st.plotly_chart(fig, use_container_width=True)

# ============================================
# GRÁFICO DE DISPERSIÓN CON CASILLA DE VERIFICACIÓN
# ============================================
st.subheader('Relación entre precio y kilometraje')

build_scatter = st.checkbox('Construir gráfico de dispersión')

if build_scatter:
    st.write('Creación de un gráfico de dispersión entre precio y kilometraje')
    
    # Crear gráfico de dispersión
    fig = px.scatter(car_data, x='odometer', y='price',
                 title='Precio vs Kilometraje',
                 opacity=0.5,
                 render_mode='svg')
    
    # Mostrar el gráfico en la app
    st.plotly_chart(fig, use_container_width=True)