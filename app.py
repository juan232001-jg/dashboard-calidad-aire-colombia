
import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import ttest_ind
from pathlib import Path
import unicodedata

# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

def normalizar_departamento(nombre):
    nombre = str(nombre).strip().upper()

    return "".join(
        caracter
        for caracter in unicodedata.normalize("NFD", nombre)
        if unicodedata.category(caracter) != "Mn"
    )
st.set_page_config(
    page_title="Calidad del aire en Colombia",
    page_icon="🌎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CARGA Y LIMPIEZA DE DATOS
# ==========================================

@st.cache_data
def cargar_datos():

    ruta = Path(__file__).resolve().parent / "data" / "dataset.csv"

    df = pd.read_csv(ruta, low_memory=False)

    df["Año_num"] = pd.to_numeric(
        df["Año"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    for columna in ["Promedio", "Mediana", "Máximo", "Mínimo"]:
        df[columna + "_num"] = pd.to_numeric(
            df[columna],
            errors="coerce"
        )

    aire = df[
        (df["Variable"].str.strip().str.upper() == "PM10") &
        (df["Unidades"].str.strip().str.lower() == "ugm3")
    ].copy()

    aire = aire.dropna(
        subset=["Año_num", "Promedio_num"]
    )

    aire = aire[aire["Promedio_num"] >= 0].copy()

    registros_antes = len(aire)
    aire = aire.drop_duplicates().copy()
    duplicados = registros_antes - len(aire)
    aire["Año_num"] = aire["Año_num"].astype(int)

    aire["Departamento"] = (
        aire["Nombre del Departamento"]
        .fillna("SIN INFORMACIÓN")
        .apply(normalizar_departamento)
    )

    aire["Nivel_PM10"] = pd.qcut(
        aire["Promedio_num"],
        q=3,
        labels=["Bajo", "Medio", "Alto"]
    )

    return aire, duplicados


try:
    aire, duplicados = cargar_datos()

except Exception as error:
    st.error(f"Error al cargar los datos: {error}")
    st.stop()

if aire.empty:
    st.error("No hay registros válidos de PM10.")
    st.stop()

antioquia = aire.loc[aire["Departamento"] == "ANTIOQUIA", "Promedio_num"]
bogota = aire.loc[aire["Departamento"] == "BOGOTA, D.C.", "Promedio_num"]
estadistico, p_valor = (ttest_ind(antioquia, bogota, equal_var=False)
                        if min(len(antioquia), len(bogota)) >= 2 else (float("nan"), float("nan")))

def conclusion_temporal(tabla):
    inicio, fin = tabla.iloc[0], tabla.iloc[-1]
    if len(tabla) == 1:
        return f"En {int(inicio.Año_num)} el promedio fue {inicio.Promedio_num:.2f} µg/m³."
    cambio = fin.Promedio_num - inicio.Promedio_num
    return (f"Entre {int(inicio.Año_num)} y {int(fin.Año_num)}, el promedio pasó de "
            f"{inicio.Promedio_num:.2f} a {fin.Promedio_num:.2f} µg/m³ "
            f"(cambio: {cambio:+.2f} µg/m³). La cobertura de estaciones puede variar.")

# ==========================================
# FILTROS INTERACTIVOS
# ==========================================

with st.sidebar:

    st.title("🌎 Panel de control")

    st.header("Filtros")

    departamentos = sorted(
        aire["Departamento"].unique().tolist()
    )

    departamento = st.selectbox(
        "Seleccionar departamento",
        ["Todos"] + departamentos
    )

    anio_min = int(aire["Año_num"].min())
    anio_max = int(aire["Año_num"].max())

    periodo = st.slider(
        "Seleccionar periodo",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max)
    )

    pm_min = float(aire["Promedio_num"].min())
    pm_max = float(aire["Promedio_num"].max())

    concentracion = st.slider(
        "Concentración de PM10 (µg/m³)",
        min_value=pm_min,
        max_value=pm_max,
        value=(pm_min, pm_max)
    )

    st.divider()

    st.info("Los filtros actualizan los indicadores y gráficos exploratorios.")

    st.caption("UNAD - 2026")

# Aplicación de filtros

datos = aire[
    aire["Año_num"].between(periodo[0], periodo[1]) &
    aire["Promedio_num"].between(
        concentracion[0], concentracion[1]
    )
].copy()

if departamento != "Todos":
    datos = datos[
        datos["Departamento"] == departamento
    ]

# ==========================================
# ENCABEZADO PRINCIPAL
# ==========================================

st.title("🌎 Calidad del aire en Colombia")

st.subheader(
    "Dashboard interactivo de las concentraciones de PM10"
)

st.markdown("""
Exploración de las mediciones de material particulado PM10
en Colombia durante el periodo 2011-2025.
""")

if datos.empty:
    st.warning("No existen registros para los filtros seleccionados.")

# ==========================================
# INDICADORES PRINCIPALES
# ==========================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total de registros",
    f"{len(datos):,}"
)

col2.metric(
    "Promedio PM10",
    f"{datos['Promedio_num'].mean():.2f} µg/m³"
    if not datos.empty else "Sin datos"
)

col3.metric(
    "Desviación estándar",
    f"{datos['Promedio_num'].std():.2f} µg/m³"
    if len(datos) > 1 else "Sin datos suficientes"
)

col4.metric(
    "Departamentos",
    datos["Departamento"].nunique()
)

st.caption(f"Se eliminaron {duplicados:,} filas duplicadas del conjunto válido. La desviación estándar indica cuánto suelen variar las mediciones respecto al promedio: un valor mayor refleja mayor dispersión.")
st.divider()

# ==========================================
# PESTAÑAS
# ==========================================

tab2, tab1, tab3, tab4 = st.tabs([
    "📊 Visualizaciones",
    "📋 Exploración de datos",
    "📈 Validación estadística",
    "💡 Hallazgos"
])

# ==========================================
# EXPLORACIÓN DE DATOS
# ==========================================

with tab1:

    st.header("Exploración de datos")

    columnas = [
        "Año_num",
        "Departamento",
        "Nombre del Municipio",
        "Estación",
        "Promedio_num",
        "Mediana_num",
        "Máximo_num",
        "Nivel_PM10"
    ]

    tabla = datos[columnas].rename(columns={
        "Año_num": "Año",
        "Promedio_num": "Promedio PM10",
        "Mediana_num": "Mediana PM10",
        "Máximo_num": "Máximo PM10",
        "Nivel_PM10": "Nivel relativo"
    })

    st.dataframe(
        tabla,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        label="📥 Descargar datos filtrados",
        data=tabla.to_csv(index=False).encode("utf-8-sig"),
        file_name="datos_pm10_filtrados.csv",
        mime="text/csv"
    )

# ==========================================
# VISUALIZACIONES
# ==========================================

with tab2:

    st.header("Visualizaciones interactivas")

    if datos.empty:

        st.warning("Modifica los filtros para visualizar los gráficos.")

    else:

        # GRÁFICO 1: Evolución temporal

        tendencia = (
            datos.groupby("Año_num")["Promedio_num"]
            .mean()
            .reset_index()
        )

        fig1 = px.line(
            tendencia,
            x="Año_num",
            y="Promedio_num",
            markers=True,
            title="Evolución anual de las concentraciones de PM10",
            labels={
                "Año_num": "Año",
                "Promedio_num": "Promedio PM10 (µg/m³)"
            }
        )

        fig1.update_traces(line_color="#0D9488")

        st.plotly_chart(fig1, width="stretch")

        st.caption(
            conclusion_temporal(tendencia)
        )

        # GRÁFICO 4: Comparación departamental

        departamentos_pm10 = (
            datos.groupby("Departamento")["Promedio_num"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig4 = px.bar(
            departamentos_pm10,
            x="Departamento",
            y="Promedio_num",
            title="Concentración promedio por departamento",
            labels={
                "Promedio_num": "PM10 (µg/m³)"
            },
            color="Promedio_num",
            color_continuous_scale="Teal"
        )

        st.plotly_chart(fig4, width="stretch")

        primero = departamentos_pm10.iloc[0]
        st.caption(f"Mayor promedio entre los departamentos seleccionados: {primero.Departamento}, con {primero.Promedio_num:.2f} µg/m³. No equivale a un ranking de riesgo de toda la población.")

    st.subheader("Comparación Antioquia – Bogotá D.C.")
    st.caption("Conjunto completo depurado; independiente de los filtros.")
    comparacion = pd.DataFrame({"Departamento": ["Antioquia", "Bogotá D.C."],
                                "Promedio": [antioquia.mean(), bogota.mean()]})
    st.plotly_chart(px.bar(comparacion, x="Departamento", y="Promedio",
                          color_discrete_sequence=["#0D9488"],
                          labels={"Promedio": "PM10 (µg/m³)"}), width="stretch")
    st.caption(f"Antioquia: {antioquia.mean():.2f}; Bogotá: {bogota.mean():.2f} µg/m³. Diferencia Bogotá menos Antioquia: {bogota.mean()-antioquia.mean():+.2f} µg/m³.")
    if not datos.empty:
        with st.expander("Gráficos complementarios"):
            izquierda, derecha = st.columns(2)

            # GRÁFICO 2: Distribución

            with izquierda:

                fig2 = px.box(
                    datos,
                    y="Promedio_num",
                    points="outliers",
                    title="Distribución de las concentraciones de PM10",
                    labels={
                        "Promedio_num": "PM10 (µg/m³)"
                    },
                    color_discrete_sequence=["#0D9488"]
                )

                st.plotly_chart(fig2, width="stretch")

            # GRÁFICO 3: Correlación

            with derecha:

                fig3 = px.scatter(
                    datos,
                    x="Promedio_num",
                    y="Mediana_num",
                    color="Nivel_PM10",
                    opacity=0.6,
                    title="Relación entre promedio y mediana",
                    labels={
                        "Promedio_num": "Promedio PM10",
                        "Mediana_num": "Mediana PM10",
                        "Nivel_PM10": "Nivel relativo"
                    }
                )

                st.plotly_chart(fig3, width="stretch")

            # GRÁFICO 5: Distribución por niveles

            fig5 = px.violin(
                datos,
                x="Nivel_PM10",
                y="Máximo_num",
                color="Nivel_PM10",
                box=True,
                title="Distribución de valores máximos por nivel relativo",
                labels={
                    "Nivel_PM10": "Nivel relativo",
                    "Máximo_num": "Máximo PM10 (µg/m³)"
                },
                category_orders={
                    "Nivel_PM10": ["Bajo", "Medio", "Alto"]
                }
            )

            st.plotly_chart(fig5, width="stretch")

            st.caption(
                "Los niveles Bajo, Medio y Alto corresponden "
                "a terciles estadísticos, no a límites ambientales oficiales."
            )

# ==========================================
# VALIDACIÓN ESTADÍSTICA
# ==========================================

with tab3:

    st.header("Validación estadística")

    st.subheader("Prueba t de Welch")

    st.write(
        "Comparación de las concentraciones promedio "
        "de PM10 entre Antioquia y Bogotá D.C."
    )

    st.info(
        "Esta prueba utiliza el conjunto completo de datos "
        "y no cambia con los filtros del panel lateral."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Promedio Antioquia",
        f"{antioquia.mean():.2f} µg/m³"
    )

    c2.metric(
        "Promedio Bogotá",
        f"{bogota.mean():.2f} µg/m³"
    )

    c3.metric(
        "Diferencia",
        f"{bogota.mean() - antioquia.mean():.2f} µg/m³"
    )

    st.write("**Hipótesis nula:** los promedios son iguales.")

    st.write("**Hipótesis alternativa:** los promedios son diferentes.")

    st.write(f"Estadístico t: {estadistico:.4f}")

    st.write(f"Valor p: {p_valor:.4e}")

    st.write("Nivel de significancia: 0.05")

    st.caption("El valor p indica qué tan compatibles son los resultados con la hipótesis de promedios iguales, bajo los supuestos de la prueba. Un valor pequeño aporta evidencia contra esa hipótesis; no es la probabilidad de que sea verdadera.")
    st.caption(f"Registros: Antioquia {len(antioquia):,}; Bogotá {len(bogota):,}.")
    if pd.isna(p_valor):
        st.warning("No se pudo calcular una prueba válida con los datos disponibles.")
    elif p_valor < 0.05:

        st.success(
            "La prueba identifica una diferencia "
            "estadísticamente significativa entre los grupos."
        )

    else:

        st.info(
            "No existe evidencia suficiente para afirmar "
            "que los promedios sean diferentes."
        )

    st.warning(
        "Las mediciones repetidas de una misma estación "
        "pueden afectar el supuesto de independencia. "
        "El resultado debe interpretarse con precaución."
    )

# ==========================================
# HALLAZGOS
# ==========================================

with tab4:

    st.header("Hallazgos y recomendaciones")

    st.caption(
        "Resultados generales del conjunto completo, "
        "independientes de los filtros."
    )

    correlacion = aire["Promedio_num"].corr(
        aire["Mediana_num"]
    )

    tendencia_general = aire.groupby("Año_num")["Promedio_num"].mean().reset_index()
    ranking = aire.groupby("Departamento")["Promedio_num"].mean().sort_values(ascending=False)
    st.subheader("¿Qué analicé?")

    st.write("""
    Se analizaron las concentraciones de material particulado
    PM10 registradas por estaciones de monitoreo en Colombia
    durante el periodo 2011-2025, considerando su distribución
    geográfica, comportamiento temporal y variabilidad.
    """)

    st.subheader("¿Qué encontré?")

    st.write(f"""
    El conjunto analizado contiene {len(aire):,} registros,
    con una concentración promedio de
    {aire['Promedio_num'].mean():.2f} µg/m³.
    Se identificó una asociación positiva entre el promedio
    y la mediana, con una correlación de {correlacion:.4f}.
    Se eliminaron {duplicados:,} filas duplicadas y se identificaron
    {aire['Departamento'].nunique()} departamentos o categorías territoriales.
    {conclusion_temporal(tendencia_general)}
    El mayor promedio observado corresponde a {ranking.index[0]}
    ({ranking.iloc[0]:.2f} µg/m³). Antioquia registró {antioquia.mean():.2f}
    y Bogotá {bogota.mean():.2f} µg/m³. La diferencia fue de
    {bogota.mean()-antioquia.mean():+.2f} µg/m³ (Bogotá menos Antioquia).
    La desviación estándar fue de {aire['Promedio_num'].std():.2f} µg/m³.
    """)

    st.subheader("¿Qué significa?")

    st.write("""
    Las concentraciones de PM10 presentan variaciones
    entre departamentos y periodos. La asociación entre
    el promedio y la mediana indica que ambas medidas
    suelen aumentar conjuntamente, pero no demuestra
    una relación causal. Los resultados representan las
    estaciones disponibles y no necesariamente todas
    las condiciones ambientales del territorio colombiano.
    """)

    st.subheader("¿Qué se recomendaría?")

    st.write("""
    Se recomienda fortalecer el monitoreo ambiental,
    revisar las zonas con mayores concentraciones,
    mejorar la cobertura de las estaciones y evaluar
    periódicamente las tendencias. También es importante
    considerar las diferencias en disponibilidad de datos
    antes de establecer comparaciones territoriales.
    """)

    # Visualización de apoyo 1

    tendencia_general = (
        aire.groupby("Año_num")["Promedio_num"]
        .mean()
        .reset_index()
    )

    fig6 = px.line(
        tendencia_general,
        x="Año_num",
        y="Promedio_num",
        markers=True,
        title="¿Cómo han cambiado las concentraciones de PM10?",
        labels={
            "Año_num": "Año",
            "Promedio_num": "PM10 promedio (µg/m³)"
        }
    )

    st.plotly_chart(fig6, width="stretch")
    st.caption(conclusion_temporal(tendencia_general))

    # Visualización de apoyo 2

    comparacion = pd.DataFrame({
        "Departamento": ["Antioquia", "Bogotá D.C."],
        "Promedio": [
            antioquia.mean(),
            bogota.mean()
        ]
    })

    fig7 = px.bar(
        comparacion,
        x="Departamento",
        y="Promedio",
        color="Departamento",
        title="Comparación de PM10: Antioquia y Bogotá",
        labels={
            "Promedio": "PM10 promedio (µg/m³)"
        }
    )

    st.plotly_chart(fig7, width="stretch")
    st.caption(f"Diferencia Bogotá menos Antioquia: {bogota.mean()-antioquia.mean():+.2f} µg/m³. La comparación no identifica las causas de la contaminación.")

# ==========================================
# PIE DE PÁGINA
# ==========================================

st.divider()

st.caption(
    "Desarrollado por Juan Gabriel Almeida Martínez | "
    "Programación para el análisis de datos | UNAD 2026"
)
