
# 🌎 Dashboard interactivo de calidad del aire en Colombia

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado
con Python y Streamlit para analizar las concentraciones de
material particulado PM10 en Colombia durante el periodo
2011-2025.

El conjunto de datos proviene del portal de Datos Abiertos
de Colombia y contiene información sobre las mediciones
realizadas por estaciones de monitoreo ambiental.

El propósito del dashboard es facilitar la interpretación
de los resultados mediante indicadores, filtros interactivos,
visualizaciones y pruebas estadísticas, permitiendo que
usuarios sin conocimientos especializados puedan comprender
la información y apoyar la toma de decisiones ambientales.

## 🚀 Dashboard publicado

[Acceder al dashboard interactivo](https://dashboard-calidad-aire-colombia.streamlit.app/)

## 📸 Vista previa

![Dashboard de calidad del aire](images/01_dashboard.png)

## 📊 Funcionalidades

- Filtro por departamento.
- Filtro por periodo de análisis.
- Filtro por concentración de PM10.
- Indicadores estadísticos dinámicos.
- Tabla interactiva de registros.
- Descarga de datos filtrados en formato CSV.
- Evolución anual de las concentraciones.
- Ranking de concentraciones por departamento.
- Comparación entre Antioquia y Bogotá D.C.
- Gráficos estadísticos complementarios.
- Prueba t de Welch.
- Hallazgos y recomendaciones ambientales.

## 🧹 Limpieza y calidad de los datos

Como parte del proceso de mejoramiento del dashboard,
se realizaron las siguientes correcciones:

- Normalización de los nombres de los departamentos.
- Eliminación de tildes y espacios innecesarios.
- Eliminación de registros duplicados.
- Conversión de variables a formatos numéricos.
- Eliminación de registros con valores inválidos.
- Recálculo de los indicadores estadísticos.
- Actualización de la prueba t de Welch.

| Indicador | Antes | Después |
|---|---:|---:|
| Registros | 5.706 | 3.277 |
| Registros duplicados | 2.429 | 0 |
| Departamentos | 29 | 24 |

## 🔍 Principales hallazgos

1. La eliminación de registros duplicados permitió mejorar
   la calidad y confiabilidad del conjunto de datos.

2. La normalización de los departamentos permitió evitar
   agrupaciones incorrectas por diferencias ortográficas.

3. Las mediciones disponibles muestran una disminución
   de las concentraciones promedio de PM10 entre el
   primer y último año del periodo analizado.

4. El promedio y la mediana presentan una asociación
   positiva, lo que indica un comportamiento similar
   entre ambos indicadores, sin establecer causalidad.

5. La comparación entre Antioquia y Bogotá D.C. permite
   identificar diferencias en las concentraciones promedio
   mediante la prueba t de Welch.

Los resultados numéricos actualizados se encuentran
disponibles en la sección Hallazgos del dashboard.

## ⚠️ Consideraciones estadísticas

- La cobertura de las estaciones puede variar entre años
  y departamentos.
- Los resultados representan las mediciones disponibles
  y no necesariamente todo el territorio colombiano.
- Los niveles Bajo, Medio y Alto corresponden a terciles
  estadísticos y no a límites ambientales oficiales.
- Las mediciones repetidas de una misma estación pueden
  afectar el supuesto de independencia de la prueba de Welch.
- La correlación no implica causalidad.

## 🛠️ Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python | Lenguaje de programación |
| Streamlit | Desarrollo del dashboard |
| Pandas | Limpieza y procesamiento de datos |
| Plotly | Visualizaciones interactivas |
| SciPy | Análisis estadístico |
| GitHub | Control de versiones |
| Streamlit Cloud | Publicación de la aplicación |

## 📁 Estructura del proyecto

```text
dashboard-calidad-aire-colombia/
│
├── .streamlit/
│   └── config.toml
├── data/
│   └── dataset.csv
├── images/
│   └── 01_dashboard.png
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/juan232001-jg/dashboard-calidad-aire-colombia.git
```

### 2. Ingresar al proyecto

```bash
cd dashboard-calidad-aire-colombia
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual en Windows CMD

```cmd
venv\Scripts\activate.bat
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el dashboard

```bash
python -m streamlit run app.py
```

La aplicación estará disponible en:

http://localhost:8501

## 📚 Fuente de los datos

Instituto de Hidrología, Meteorología y Estudios
Ambientales (IDEAM).

Calidad del Aire en Colombia (Promedio Anual).

[Consultar conjunto de datos](https://www.datos.gov.co/d/kekd-7v7h)

## 🎓 Información académica

- **Estudiante:** Juan Gabriel Almeida Martínez.
- **Programa:** Ingeniería de Sistemas.
- **Curso:** Programación para el análisis de datos.
- **Código del curso:** 203008069.
- **Actividad:** Tarea 4 - Comunicación de resultados
  mediante dashboard interactivo.
- **Universidad:** Universidad Nacional Abierta y a Distancia
  (UNAD).
- **Fecha:** Diciembre de 2026.

---

Proyecto académico desarrollado con fines educativos
y de análisis de información ambiental.
