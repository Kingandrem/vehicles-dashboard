# Vehicles Dashboard - Análisis de Anuncios de Venta de Coches

## Descripción del proyecto

Este proyecto es una aplicación web interactiva desarrollada con Streamlit que permite explorar un conjunto de datos de anuncios de venta de coches usados en Estados Unidos. El dashboard proporciona visualizaciones dinámicas construidas con Plotly Express para analizar las principales características del mercado de vehículos de segunda mano.

## Funcionalidad de la aplicación

La aplicación web ofrece las siguientes funcionalidades interactivas:

- **Histograma de distribución del odómetro**: al presionar un botón, se genera un histograma que muestra cómo se distribuye el kilometraje de los vehículos anunciados.

- **Gráfico de dispersión precio vs kilometraje**: mediante una casilla de verificación, el usuario puede visualizar la relación entre el precio y el kilometraje de los coches, lo que permite identificar patrones y outliers en el mercado.

Todos los gráficos son interactivos: el usuario puede hacer zoom, desplazarse y consultar valores específicos pasando el mouse sobre los elementos.

## Tecnologías utilizadas

- Python 3.11
- Streamlit - Framework para construir la aplicación web
- Pandas - Manipulación y análisis de datos
- Plotly Express - Generación de visualizaciones interactivas

## Estructura del proyecto

vehicles-dashboard/
- notebooks/EDA.ipynb (Análisis exploratorio de datos)
- app.py (Aplicación web principal)
- vehicles_us.csv (Dataset de anuncios de coches)
- requirements.txt (Dependencias del proyecto)
- README.md (Este archivo)

## Cómo ejecutar el proyecto localmente

1. Clonar el repositorio desde GitHub
2. Crear un entorno virtual con conda: `conda create -n vehicles_env python=3.11`
3. Activar el entorno: `conda activate vehicles_env`
4. Instalar dependencias: `pip install -r requirements.txt`
5. Ejecutar la aplicación: `streamlit run app.py`
6. Abrir el navegador en http://localhost:8501

## Despliegue

La aplicación está desplegada en Render y es accesible públicamente en la siguiente URL:

https://vehicles-dashboard-wo2x.onrender.com

