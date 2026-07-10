import streamlit as st
import pandas as pd
import plotly.express as px

# ===================================
# CONFIGURACION
# ===================================

st.set_page_config(
    page_title="Dashboard CNAE",
    page_icon="📊",
    layout="wide"
)

# ===================================
# TITULO
# ===================================

st.title("📊 Dashboard CNAE")
st.markdown("### Supervisión y Seguimiento de Registros CNAE")

# ===================================
# CARGA ARCHIVO
# ===================================

archivo = st.file_uploader(
    "Seleccione archivo Excel",
    type=["xlsx"]
)

if archivo is not None:

    df = pd.read_excel(archivo)

    # ===================================
    # FILTROS
    # ===================================

    st.sidebar.title("Filtros")

    if "DESC_EST" in df.columns:

        estados = sorted(
            df["DESC_EST"].dropna().unique()
        )

        estado = st.sidebar.multiselect(
            "Estado",
            estados
        )

        if estado:
            df = df[df["DESC_EST"].isin(estado)]

    if "Responsable" in df.columns:

        responsables = sorted(
            df["Responsable"]
            .dropna()
            .unique()
        )

        responsable = st.sidebar.multiselect(
            "Responsable",
            responsables
        )

        if responsable:
            df = df[
                df["Responsable"]
                .isin(responsable)
            ]

    # ===================================
    # KPI
    # ===================================

    total = len(df)

    correcta = len(
        df[
            df["DESC_EST"]
            .astype(str)
            .str.contains(
                "correcta",
                case=False,
                na=False
            )
        ]
    )

    alta = len(
        df[
            df["DESC_EST"]
            .astype(str)
            .str.contains(
                "alta",
                case=False,
                na=False
            )
        ]
    )

    suspension = len(
        df[
            df["DESC_EST"]
            .astype(str)
            .str.contains(
                "susp",
                case=False,
                na=False
            )
        ]
    )

    baja = len(
        df[
            df["DESC_EST"]
            .astype(str)
            .str.contains(
                "baja",
                case=False,
                na=False
            )
        ]
    )

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Registros", total)
    c2.metric("Situación Correcta", correcta)
    c3.metric("Altas", alta)
    c4.metric("Suspensiones", suspension)
    c5.metric("Bajas", baja)

    st.divider()

    # ===================================
    # GRAFICAS
    # ===================================

    col1, col2 = st.columns(2)

    with col1:

        estados_df = (
            df["DESC_EST"]
            .value_counts()
            .reset_index()
        )

        estados_df.columns = [
            "Estado",
            "Cantidad"
        ]

        fig1 = px.bar(
            estados_df,
            x="Estado",
            y="Cantidad",
            color="Cantidad",
            title="Estado de los registros"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        if "DESC_CNAE" in df.columns:

            cnae_df = (
                df["DESC_CNAE"]
                .value_counts()
                .head(10)
                .reset_index()
            )

            cnae_df.columns = [
                "CNAE",
                "Cantidad"
            ]

            fig2 = px.pie(
                cnae_df,
                names="CNAE",
                values="Cantidad",
                title="Top 10 CNAE"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    st.divider()

    # ===================================
    # BUSCADOR
    # ===================================

    if "NOMBRE_COMPLETO" in df.columns:

        texto = st.text_input(
            "🔍 Buscar cliente"
        )

        if texto:

            df = df[
                df["NOMBRE_COMPLETO"]
                .astype(str)
                .str.contains(
                    texto,
                    case=False,
                    na=False
                )
            ]

    # ===================================
    # EXPORTAR
    # ===================================

    st.download_button(
        label="📥 Descargar Excel filtrado",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="CNAE_filtrado.csv",
        mime="text/csv"
    )

    st.divider()

    # ===================================
    # TABLA
    # ===================================

    st.subheader("Detalle de registros")

    st.dataframe(
        df,
        use_container_width=True,
        height=600
    )

else:

    st.info(
        "⬆️ Selecciona el archivo Excel para comenzar."
    )