
# 🌎 Dashboard de Calidad del Aire en Colombia

## Descripción del proyecto

Dashboard interactivo desarrollado mediante Python y Streamlit
para analizar las concentraciones de material particulado PM10
en Colombia durante el periodo 2011-2025.

El proyecto utiliza el conjunto de datos Calidad del Aire en
Colombia (Promedio Anual), disponible en el portal de Datos
Abiertos de Colombia.

Su propósito es facilitar la interpretación de los resultados
del análisis exploratorio realizado en la Tarea 3, mediante
indicadores estadísticos, filtros dinámicos y visualizaciones
interactivas dirigidas a una audiencia no técnica.

## Dashboard en línea

🔗 Pendiente de publicación en Streamlit Community Cloud.

## Captura del dashboard

![Dashboard interactivo](images/01_dashboard.png)

## Funcionalidades

- Filtro por departamento.
- Filtro por periodo.
- Filtro por concentración de PM10.
- Indicadores estadísticos dinámicos.
- Exploración y descarga de datos filtrados.
- Visualizaciones interactivas.
- Prueba estadística t de Welch.
- Hallazgos y recomendaciones.

## Principales hallazgos

- Se analizaron 5.706 registros válidos de PM10.
- La concentración promedio fue de 37,20 µg/m³.
- Se identificó una tendencia general descendente
  en las concentraciones registradas.
- Bogotá D.C. presentó un promedio superior al de Antioquia.
- Se identificó una asociación positiva entre el promedio
  y la mediana de las concentraciones de PM10.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Git y GitHub

## Instalación y ejecución local

### Clonar el repositorio

```bash
git clone https://github.com/juan232001-jg/dashboard-calidad-aire-colombia.git
```

### Ingresar al proyecto

```bash
cd dashboard-calidad-aire-colombia
```

### Crear el entorno virtual

```bash
python -m venv venv
```

### Activar el entorno virtual en Windows CMD

```cmd
venv\Scripts\activate.bat
```

### Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### Ejecutar el dashboard

```bash
python -m streamlit run app.py
```

Abrir en el navegador:

http://localhost:8501

## Fuente de datos

Datos Abiertos de Colombia – Calidad del Aire en Colombia
(Promedio Anual).

https://www.datos.gov.co/d/kekd-7v7h

## Información académica

- Autor: Juan Gabriel Almeida Martínez.
- Universidad: Universidad Nacional Abierta y a Distancia.
- Curso: Programación para el análisis de datos.
- Código del curso: 203008069.
- Actividad: Tarea 4 - Comunicación de resultados mediante
  dashboard interactivo.
- Fecha: Noviembre de 2026.
