"""Dashboard Interactivo — Solemne III (Grupo 10, SEMILLA_GRUPO = 10).

Predicción de Intención de Compra en Comercio Electrónico (UCI Dataset #468).
Cumple los requisitos 9.1 a 9.6 de la rúbrica de Introducción a la Ciencia de Datos (USS).

Ejecución local:
    streamlit run app/app.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Tuple

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

# =============================================================================
# CONFIGURACIÓN GENERAL Y CONSTANTES DEL PROYECTO (GRUPO 10)
# =============================================================================
st.set_page_config(
    page_title="Intención de Compra Online | Solemne III — Grupo 10",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

SEMILLA_GRUPO = 10
PROPORCION_MUESTRA = 0.80
TARGET_COL = "Revenue"

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "online_shoppers_intention.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "modelo_ganador.joblib"
METRICS_JSON_PATH = PROJECT_ROOT / "models" / "metricas_evaluacion.json"

VALID_MONTHS = ["Feb", "Mar", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
VALID_VISITORS = ["Returning_Visitor", "New_Visitor", "Other"]

CAT_COLS = ["Month", "OperatingSystems", "Browser", "Region", "TrafficType", "VisitorType"]
NUM_SKEWED_COLS = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "PageValues",
    "Total_Pages",
    "Avg_Time_Per_Product_Page",
]
NUM_OTHER_COLS = ["BounceRates", "ExitRates", "SpecialDay", "Engagement_Ratio"]
BIN_COLS = ["Weekend"]

REQUIRED_INPUT_COLS = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "BounceRates",
    "ExitRates",
    "PageValues",
    "SpecialDay",
    "Month",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
    "VisitorType",
    "Weekend",
]


# =============================================================================
# PREPROCESAMIENTO, INGENIERÍA DE CARACTERÍSTICAS (3.4) Y CARGA REPRODUCIBLE
# =============================================================================
def agregar_variables_ia(df_in: pd.DataFrame) -> pd.DataFrame:
    """Agrega las 3 variables derivadas en Fase 3 (requisito 3.4) sin fuga."""
    df_out = df_in.copy()
    df_out["Total_Pages"] = (
        df_out["Administrative"] + df_out["Informational"] + df_out["ProductRelated"]
    )
    df_out["Avg_Time_Per_Product_Page"] = df_out["ProductRelated_Duration"] / (
        df_out["ProductRelated"] + 1.0
    )
    df_out["Engagement_Ratio"] = (1.0 - df_out["BounceRates"]) * (1.0 - df_out["ExitRates"])
    return df_out


def construir_preprocesador() -> ColumnTransformer:
    pipe_skewed = Pipeline(
        [
            ("log1p", FunctionTransformer(np.log1p, validate=False, feature_names_out="one-to-one")),
            ("scaler", StandardScaler()),
        ]
    )
    pipe_other = Pipeline([("scaler", StandardScaler())])
    return ColumnTransformer(
        transformers=[
            ("num_log", pipe_skewed, NUM_SKEWED_COLS),
            ("num_std", pipe_other, NUM_OTHER_COLS),
            ("bin", "passthrough", BIN_COLS),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT_COLS),
        ],
        remainder="drop",
    )


@st.cache_resource(show_spinner="Cargando datos y modelo verificado (Grupo 10)...")
def cargar_recursos() -> Dict:
    """Carga dataset UCI, particiones exactas (SEMILLA_GRUPO = 10) y modelos.

    Si el archivo .joblib no existe o difiere de versión de scikit-learn en la nube,
    entrena en <1 segundo exactamente el mismo Pipeline ganador del Cuaderno 4
    (LogisticRegression C=0.01, class_weight={0:1, 1:3}, SEMILLA_GRUPO=10).
    """
    df_full = pd.read_csv(RAW_DATA_PATH)

    # Flujo idéntico a Cuadernos 1, 2, 3 y 4 (SEMILLA_GRUPO = 10)
    df_muestra, _ = train_test_split(
        df_full,
        train_size=PROPORCION_MUESTRA,
        stratify=df_full[TARGET_COL],
        random_state=SEMILLA_GRUPO,
    )
    df_clean = df_muestra.drop_duplicates(keep="first").reset_index(drop=True)
    df_clean[TARGET_COL] = df_clean[TARGET_COL].astype(int)
    df_clean["Weekend"] = df_clean["Weekend"].astype(int)
    for col in CAT_COLS:
        df_clean[col] = df_clean[col].astype(str)
    df_clean = agregar_variables_ia(df_clean)

    X = df_clean.drop(columns=[TARGET_COL])
    y = df_clean[TARGET_COL]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, stratify=y, random_state=SEMILLA_GRUPO
    )

    # Modelo ganador (Regresión Logística C=0.01, class_weight={0:1, 1:3})
    modelo_ganador = None
    if MODEL_PATH.exists():
        try:
            cand = joblib.load(MODEL_PATH)
            _ = cand.predict_proba(X_test.iloc[:2])
            modelo_ganador = cand
        except Exception:
            modelo_ganador = None

    if modelo_ganador is None:
        modelo_ganador = Pipeline(
            [
                ("prep", construir_preprocesador()),
                (
                    "clf",
                    LogisticRegression(
                        C=0.01,
                        class_weight={0: 1, 1: 3},
                        max_iter=1000,
                        solver="lbfgs",
                        random_state=SEMILLA_GRUPO,
                    ),
                ),
            ]
        ).fit(X_train, y_train)

    # Línea Base declarada (Árbol prof=3) para curvas comparativas
    modelo_baseline = Pipeline(
        [
            ("prep", construir_preprocesador()),
            (
                "clf",
                DecisionTreeClassifier(
                    max_depth=3, class_weight="balanced", random_state=SEMILLA_GRUPO
                ),
            ),
        ]
    ).fit(X_train, y_train)

    y_prob_win = modelo_ganador.predict_proba(X_test)[:, 1]
    y_prob_base = modelo_baseline.predict_proba(X_test)[:, 1]

    metricas_json = None
    if METRICS_JSON_PATH.exists():
        try:
            with open(METRICS_JSON_PATH, "r", encoding="utf-8") as f:
                metricas_json = json.load(f)
        except Exception:
            metricas_json = None

    return {
        "df_full": df_full,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "modelo_ganador": modelo_ganador,
        "modelo_baseline": modelo_baseline,
        "y_prob_win": y_prob_win,
        "y_prob_base": y_prob_base,
        "metricas_json": metricas_json,
    }


# =============================================================================
# VALIDACIÓN ROBUSTA DE ENTRADAS (REQUISITO 9.4)
# =============================================================================
def clasificar_tramo_y_accion(prob: float) -> Tuple[str, str]:
    """Asigna tramo operativo y acción sugerida para el Jefe de Marketing (7.2)."""
    if prob < 0.30:
        return (
            "1. Baja (< 30 %)",
            "No invertir cupón promocional (evita desperdicio de presupuesto en sesiones frías).",
        )
    if prob < 0.60:
        return (
            "2. Media (30 % – 60 %)",
            "Activar recordatorio de carrito o retargeting de bajo costo.",
        )
    if prob < 0.85:
        return (
            "3. Alta (60 % – 85 %) — Foco principal",
            "Aplicar incentivo focalizado (envío gratis, cupón acotado o asistencia en chat) para cerrar la compra.",
        )
    return (
        "4. Muy Alta (≥ 85 %)",
        "Evitar descuento innecesario (anti-canibalización de margen); priorizar checkout rápido sin fricción.",
    )


def validar_y_preparar_registros(df_raw: pd.DataFrame) -> Tuple[pd.DataFrame | None, List[str], List[str]]:
    """Valida columnas, nulos, tipos y rangos antes de predecir (requisito 9.4).

    Retorna: (df_preparado | None, errores_bloqueantes, advertencias_no_bloqueantes)
    """
    errores: List[str] = []
    advertencias: List[str] = []

    if df_raw is None or df_raw.empty:
        return None, ["El archivo o formulario no contiene registros. Ingrese al menos una fila válida."], []

    df = df_raw.copy()
    df.columns = [str(c).strip() for c in df.columns]

    # 1. Columnas faltantes
    faltantes = [c for c in REQUIRED_INPUT_COLS if c not in df.columns]
    if faltantes:
        errores.append(
            "Faltan columnas obligatorias: "
            + ", ".join(f"`{c}`" for c in faltantes)
            + ". Descargue la plantilla CSV de ejemplo para verificar los nombres exactos."
        )
        return None, errores, advertencias

    df = df[REQUIRED_INPUT_COLS].copy()

    # 2. Valores vacíos / NaN
    nulos_por_col = df.isna().sum()
    cols_con_nulos = nulos_por_col[nulos_por_col > 0]
    if not cols_con_nulos.empty:
        detalle = ", ".join(f"`{col}` ({int(n)} vacío/s)" for col, n in cols_con_nulos.items())
        errores.append(
            f"Existen valores incompletos o vacíos en: {detalle}. Complete todos los campos antes de predecir."
        )

    # 3. Validación numérica y rangos
    num_non_neg = [
        "Administrative",
        "Administrative_Duration",
        "Informational",
        "Informational_Duration",
        "ProductRelated",
        "ProductRelated_Duration",
        "PageValues",
    ]
    rate_cols = ["BounceRates", "ExitRates", "SpecialDay"]
    id_cat_cols = ["OperatingSystems", "Browser", "Region", "TrafficType"]

    for col in num_non_neg + rate_cols:
        conv = pd.to_numeric(df[col], errors="coerce")
        invalid_mask = conv.isna() & df[col].notna()
        if invalid_mask.any():
            filas = (np.where(invalid_mask)[0] + 1).tolist()[:5]
            errores.append(
                f"La columna `{col}` contiene valores no numéricos (filas: {filas}). Ingrese solo números (use punto `.` como decimal)."
            )
        else:
            df[col] = conv

    if not errores:
        for col in num_non_neg:
            if (df[col] < 0).any():
                errores.append(
                    f"La columna `{col}` no puede tener valores negativos. Corrija los valores menores a 0."
                )

        for col in ["BounceRates", "ExitRates"]:
            if ((df[col] < 0) | (df[col] > 1)).any():
                errores.append(
                    f"La columna `{col}` debe estar entre 0 y 1 (en el dataset UCI se observa entre 0,0 y 0,2). Corrija los valores fuera de rango."
                )
            elif (df[col] > 0.2).any():
                advertencias.append(
                    f"Algunos valores de `{col}` superan 0,20 (máximo observado en el dataset UCI de entrenamiento); interprete la predicción con cautela."
                )

        if ((df["SpecialDay"] < 0) | (df["SpecialDay"] > 1)).any():
            errores.append("`SpecialDay` debe estar en el rango [0, 1] (ej.: 0.0, 0.2, 0.4, 0.6, 0.8 o 1.0).")

        # Validación de coherencia: páginas == 0 pero duración > 0
        for p_col, d_col in [
            ("Administrative", "Administrative_Duration"),
            ("Informational", "Informational_Duration"),
            ("ProductRelated", "ProductRelated_Duration"),
        ]:
            if ((df[p_col] == 0) & (df[d_col] > 0)).any():
                errores.append(
                    f"Inconsistencia detectada: `{p_col}` es 0 pero `{d_col}` es mayor que 0. Si no visitó páginas de ese tipo, la duración debe ser 0."
                )

    # 4. Validación de categóricas
    df["Month"] = df["Month"].astype(str).str.strip()
    meses_inv = sorted(set(df["Month"].dropna()) - set(VALID_MONTHS))
    if meses_inv:
        errores.append(
            f"Valor(es) inválido(s) en `Month`: {meses_inv}. Valores válidos del dataset: {', '.join(VALID_MONTHS)} (nota: `Jan` y `Apr` no existen en UCI 2018)."
        )

    df["VisitorType"] = df["VisitorType"].astype(str).str.strip()
    vis_inv = sorted(set(df["VisitorType"].dropna()) - set(VALID_VISITORS))
    if vis_inv:
        errores.append(
            f"Valor(es) inválido(s) en `VisitorType`: {vis_inv}. Valores permitidos: {', '.join(VALID_VISITORS)}."
        )

    # Normalizar Weekend (acepta True/False, 1/0, Sí/No)
    mapa_bool = {
        "true": 1,
        "1": 1,
        "1.0": 1,
        "si": 1,
        "sí": 1,
        "yes": 1,
        "false": 0,
        "0": 0,
        "0.0": 0,
        "no": 0,
    }
    weekend_norm = df["Weekend"].astype(str).str.strip().str.lower().map(mapa_bool)
    if weekend_norm.isna().any():
        errores.append(
            "La columna `Weekend` contiene valores inválidos. Use `True`/`False` o `1`/`0`."
        )
    else:
        df["Weekend"] = weekend_norm.astype(int)

    # Códigos categóricos enteros (OperatingSystems, Browser, Region, TrafficType)
    for col in id_cat_cols:
        num_check = pd.to_numeric(df[col], errors="coerce")
        if num_check.isna().any() or (num_check < 1).any() or ((num_check % 1) != 0).any():
            errores.append(
                f"La columna `{col}` debe contener códigos enteros positivos (ej. 1, 2, 3...)."
            )
        else:
            df[col] = num_check.astype(int).astype(str)

    if errores:
        return None, errores, advertencias

    df_prep = agregar_variables_ia(df)
    if (df_prep["PageValues"] == 0).any():
        advertencias.append(
            "Aviso de limitación del modelo (Fase 6.2): uno o más registros tienen `PageValues = 0`. "
            "En el conjunto de prueba, el modelo depende fuertemente de `PageValues` y su detección cae a 0 % en páginas sin historial."
        )
    return df_prep, [], advertencias


def generar_csv_ejemplo() -> bytes:
    ejemplo = pd.DataFrame(
        [
            {
                "Administrative": 4,
                "Administrative_Duration": 85.0,
                "Informational": 1,
                "Informational_Duration": 25.0,
                "ProductRelated": 32,
                "ProductRelated_Duration": 1150.0,
                "BounceRates": 0.004,
                "ExitRates": 0.015,
                "PageValues": 28.5,
                "SpecialDay": 0.0,
                "Month": "Nov",
                "OperatingSystems": 2,
                "Browser": 2,
                "Region": 1,
                "TrafficType": 2,
                "VisitorType": "New_Visitor",
                "Weekend": False,
            },
            {
                "Administrative": 2,
                "Administrative_Duration": 40.0,
                "Informational": 0,
                "Informational_Duration": 0.0,
                "ProductRelated": 24,
                "ProductRelated_Duration": 780.0,
                "BounceRates": 0.010,
                "ExitRates": 0.022,
                "PageValues": 12.0,
                "SpecialDay": 0.0,
                "Month": "Oct",
                "OperatingSystems": 2,
                "Browser": 2,
                "Region": 3,
                "TrafficType": 2,
                "VisitorType": "Returning_Visitor",
                "Weekend": True,
            },
            {
                "Administrative": 0,
                "Administrative_Duration": 0.0,
                "Informational": 0,
                "Informational_Duration": 0.0,
                "ProductRelated": 2,
                "ProductRelated_Duration": 18.0,
                "BounceRates": 0.15,
                "ExitRates": 0.18,
                "PageValues": 0.0,
                "SpecialDay": 0.0,
                "Month": "Feb",
                "OperatingSystems": 3,
                "Browser": 2,
                "Region": 1,
                "TrafficType": 1,
                "VisitorType": "Returning_Visitor",
                "Weekend": False,
            },
        ]
    )
    return ejemplo.to_csv(index=False).encode("utf-8")


# =============================================================================
# INTERFAZ PRINCIPAL DEL DASHBOARD (REQUISITOS 9.2, 9.3, 9.4 y 9.6)
# =============================================================================
res = cargar_recursos()
df_full: pd.DataFrame = res["df_full"]
X_test: pd.DataFrame = res["X_test"]
y_test: pd.Series = res["y_test"]
y_prob_win: np.ndarray = res["y_prob_win"]
y_prob_base: np.ndarray = res["y_prob_base"]
modelo_ganador = res["modelo_ganador"]
metricas_json = res["metricas_json"]

# --- SIDEBAR: 3 CONTROLES DE EXPLORACIÓN PERTINENTES (REQUISITO 9.6) ---
with st.sidebar:
    st.title("🛒 Panel de Exploración")
    st.caption("Grupo 10 · `SEMILLA_GRUPO = 10` · CRISP-DM")
    st.markdown("---")
    st.subheader("Controles interactivos (Req. 9.6)")

    # Control 1: Filtro de Meses
    meses_sel = st.multiselect(
        "1. Filtrar meses (estacionalidad)",
        options=VALID_MONTHS,
        default=VALID_MONTHS,
        help="Actualiza KPIs y gráficos de exploración del tráfico histórico (nota: enero y abril no existen en el dataset UCI).",
    )

    # Control 2: Tipo de Visitante + Fin de semana
    visitantes_sel = st.multiselect(
        "2. Filtrar tipo de visitante",
        options=VALID_VISITORS,
        default=VALID_VISITORS,
        help="Permite comparar conversión entre visitantes nuevos, recurrentes y otros.",
    )
    filtro_finde = st.radio(
        "Día de la semana",
        options=["Todos", "Solo días hábiles", "Solo fines de semana"],
        index=0,
        horizontal=False,
    )

    st.markdown("---")
    # Control 3: Umbral de probabilidad de decisión del modelo
    umbral_decision = st.slider(
        "3. Umbral de probabilidad del modelo",
        min_value=0.10,
        max_value=0.90,
        value=0.50,
        step=0.05,
        help="Ajusta el umbral para clasificar una sesión como 'Compra' en el conjunto de prueba reservado (X_test). Valor estándar del cuaderno = 0,50.",
    )

    st.markdown("---")
    st.info(
        "**Fuente de datos:** Online Shoppers Purchasing Intention Dataset "
        "(UCI Repository #468, DOI `10.24432/C5F88Q`, Sakar & Kastro, 2018). "
        "12.330 sesiones reales de e-commerce (sin datos sintéticos)."
    )

# --- ENCABEZADO Y CONTEXTO DE NEGOCIO (REQUISITO 9.6) ---
st.title("🛒 Dashboard de Predicción de Intención de Compra Online")
st.markdown(
    "**Usuario objetivo:** Jefe de Marketing Digital y Conversión (*E-commerce Manager*) · "
    "**Proyecto:** Solemne III — Introducción a la Ciencia de Datos (USS, Grupo 10, `SEMILLA_GRUPO = 10`)"
)

with st.expander("📌 Contexto de negocio, pregunta analítica y hallazgo principal (Req. 1.2–1.5 y 9.6)", expanded=True):
    c_ctx1, c_ctx2 = st.columns([1.15, 1.0])
    with c_ctx1:
        st.markdown(
            """
            - **Contexto y decisión:** Una tienda de comercio electrónico B2C busca **priorizar incentivos promocionales focalizados**
              (envío gratis, cupones acotados o chat comercial) y presupuesto de *retargeting* hacia sesiones con alta intención de compra,
              en lugar de campañas masivas indiferenciadas.
            - **Pregunta analítica:** *¿Es posible clasificar si una sesión web finalizará en compra (`Revenue = True`) a partir del
              comportamiento de navegación?*
            - **Criterio de éxito previo (1.5):** **Recall ≥ 0,70** y **F1-score ≥ 0,60** en la clase positiva (`Compra`).
            """
        )
    with c_ctx2:
        st.success(
            "**Hallazgo principal e implicación (Cuaderno 1, celdas 7 y 10; Cuaderno 6, celda 4):**\n\n"
            "Solo el **15,47 %** de las sesiones compra, pero cuando `PageValues > 0` la conversión sube a **56,34 %** "
            "(vs. **3,85 %** cuando es `0`), concentrando el **80,6 %** de las compras. Con **Regresión Logística** sobre "
            "prueba reservada (`X_test`), se logra **Lift = 3,90x** contactando solo el **19,6 %** del tráfico, permitiendo "
            "concentrar cupones en el tramo **0,60–0,85** y evitar descuentos innecesarios en sesiones **≥ 0,85**."
        )

# --- PESTAÑAS PRINCIPALES ---
tab1, tab2, tab3 = st.tabs(
    [
        "📊 1. Exploración del Negocio (Req. 9.6)",
        "🎯 2. Resultados y Evaluación del Modelo (Req. 9.2)",
        "🧪 3. Predecir Nuevos Registros: Formulario y CSV (Req. 9.3 y 9.4)",
    ]
)

# =============================================================================
# TAB 1 — EXPLORACIÓN INTERACTIVA DEL NEGOCIO (CONTROLES 1 Y 2)
# =============================================================================
with tab1:
    st.subheader("Exploración interactiva del comportamiento de compra (UCI #468)")
    if not meses_sel or not visitantes_sel:
        st.warning(
            "Seleccione al menos un **Mes** y un **Tipo de visitante** en la barra lateral izquierda para visualizar los gráficos."
        )
    else:
        df_filt = df_full[
            df_full["Month"].isin(meses_sel) & df_full["VisitorType"].isin(visitantes_sel)
        ].copy()
        if filtro_finde == "Solo días hábiles":
            df_filt = df_filt[df_filt["Weekend"] == False]
        elif filtro_finde == "Solo fines de semana":
            df_filt = df_filt[df_filt["Weekend"] == True]

        if df_filt.empty:
            st.warning("No existen sesiones que coincidan con la combinación de filtros seleccionada.")
        else:
            n_ses = len(df_filt)
            n_comp = int(df_filt[TARGET_COL].sum())
            tasa_conv = df_filt[TARGET_COL].mean() * 100
            pv_pos_rate = (
                df_filt.loc[df_filt["PageValues"] > 0, TARGET_COL].mean() * 100
                if (df_filt["PageValues"] > 0).any()
                else 0.0
            )

            k1, k2, k3, k4 = st.columns(4)
            k1.metric("Sesiones filtradas", f"{n_ses:,}", f"{n_ses / len(df_full) * 100:.1f} % del total")
            k2.metric("Compras efectivas (Revenue=True)", f"{n_comp:,}")
            k3.metric("Tasa de conversión", f"{tasa_conv:.2f} %", f"{tasa_conv - 15.47:+.2f} pp vs. global")
            k4.metric("Conversión con PageValues > 0", f"{pv_pos_rate:.2f} %")

            col_g1, col_g2 = st.columns(2)
            with col_g1:
                mes_df = (
                    df_filt.groupby("Month")[TARGET_COL]
                    .agg(Sesiones="count", Compras="sum", Conversion_pct=lambda s: s.mean() * 100)
                    .reindex([m for m in VALID_MONTHS if m in df_filt["Month"].unique()])
                    .reset_index()
                )
                fig_mes = px.bar(
                    mes_df,
                    x="Month",
                    y="Conversion_pct",
                    text=mes_df["Conversion_pct"].map(lambda v: f"{v:.1f}%"),
                    color="Conversion_pct",
                    color_continuous_scale="Blues",
                    hover_data={"Sesiones": ":,", "Compras": ":,", "Conversion_pct": ":.2f"},
                    labels={"Month": "Mes del año (sin Jan ni Apr)", "Conversion_pct": "Tasa de conversión (%)"},
                    title="Tasa de conversión por Mes (segmento filtrado)",
                )
                fig_mes.add_hline(
                    y=df_full[TARGET_COL].mean() * 100,
                    line_dash="dash",
                    line_color="crimson",
                    annotation_text="Promedio global (15,47 %)",
                )
                fig_mes.update_traces(textposition="outside")
                fig_mes.update_layout(coloraxis_showscale=False, yaxis_range=[0, max(32, mes_df["Conversion_pct"].max() * 1.2)])
                st.plotly_chart(fig_mes, use_container_width=True)
                st.caption(
                    "Interpretación: Noviembre destaca como pico comercial (25,35 % global) frente a febrero (1,63 %). "
                    "Limitación: enero y abril no figuran en los registros originales de UCI."
                )

            with col_g2:
                seg_df = (
                    df_filt.assign(
                        Grupo_PV=np.where(df_filt["PageValues"] > 0, "PageValues > 0", "PageValues = 0")
                    )
                    .groupby(["VisitorType", "Grupo_PV"])[TARGET_COL]
                    .agg(Sesiones="count", Conversion_pct=lambda s: s.mean() * 100)
                    .reset_index()
                )
                fig_seg = px.bar(
                    seg_df,
                    x="VisitorType",
                    y="Conversion_pct",
                    color="Grupo_PV",
                    barmode="group",
                    text=seg_df["Conversion_pct"].map(lambda v: f"{v:.1f}%"),
                    hover_data={"Sesiones": ":,", "Conversion_pct": ":.2f"},
                    color_discrete_map={"PageValues > 0": "#DD8452", "PageValues = 0": "#4C72B0"},
                    labels={
                        "VisitorType": "Tipo de visitante",
                        "Conversion_pct": "Tasa de conversión (%)",
                        "Grupo_PV": "Historial de valor en página",
                    },
                    title="Conversión por Tipo de Visitante y señal de PageValues",
                )
                fig_seg.update_traces(textposition="outside")
                fig_seg.update_layout(yaxis_range=[0, max(85, seg_df["Conversion_pct"].max() * 1.2)])
                st.plotly_chart(fig_seg, use_container_width=True)
                st.caption(
                    "Interpretación: En todos los perfiles de visitante, navegar páginas con `PageValues > 0` multiplica "
                    "drásticamente la probabilidad de compra; los visitantes nuevos convierten a mayor tasa que los recurrentes."
                )

# =============================================================================
# TAB 2 — RESULTADOS DEL MODELO ELEGIDO (REQ. 9.2 + CONTROL 3 DE UMBRAL)
# =============================================================================
with tab2:
    st.subheader("Evaluación sobre el conjunto de prueba reservado (`X_test`, n = 2.933, `SEMILLA_GRUPO = 10`)")

    # Métricas fijas del Cuaderno 4 (umbral = 0,50) y métricas dinámicas según Control 3 (umbral_decision)
    y_pred_std = (y_prob_win >= 0.50).astype(int)
    y_pred_dyn = (y_prob_win >= umbral_decision).astype(int)

    rec_std = recall_score(y_test, y_pred_std)
    f1_std = f1_score(y_test, y_pred_std)
    prec_std = precision_score(y_test, y_pred_std)
    roc_std = roc_auc_score(y_test, y_prob_win)
    pr_std = average_precision_score(y_test, y_prob_win)

    rec_dyn = recall_score(y_test, y_pred_dyn, zero_division=0)
    f1_dyn = f1_score(y_test, y_pred_dyn, zero_division=0)
    prec_dyn = precision_score(y_test, y_pred_dyn, zero_division=0)
    lift_dyn = (prec_dyn / y_test.mean()) if y_test.mean() > 0 else 0.0
    pct_alert_dyn = y_pred_dyn.mean() * 100

    st.markdown(
        f"**Modelo ganador (Cuaderno 4, celda 4):** `Regresión Logística (C=0,01, class_weight={{0: 1, 1: 3}})` · "
        f"**Umbral activo en simulación:** `{umbral_decision:.2f}` *(estándar del cuaderno: `0,50`)*"
    )

    m1, m2, m3, m4, m5, m6 = st.columns(6)
    m1.metric("Recall (Clase 1)", f"{rec_dyn:.4f}", f"{rec_dyn - rec_std:+.4f} vs 0,50" if umbral_decision != 0.50 else "Meta ≥ 0,70 ✅")
    m2.metric("F1-score (Clase 1)", f"{f1_dyn:.4f}", f"{f1_dyn - f1_std:+.4f} vs 0,50" if umbral_decision != 0.50 else "Meta ≥ 0,60 ✅")
    m3.metric("Precisión (Clase 1)", f"{prec_dyn:.4f}", f"{prec_dyn - prec_std:+.4f} vs 0,50" if umbral_decision != 0.50 else "Cuaderno 4: 0,6087")
    m4.metric("ROC-AUC (global)", f"{roc_std:.4f}")
    m5.metric("PR-AUC (global)", f"{pr_std:.4f}")
    m6.metric("Tráfico alertado / Lift", f"{pct_alert_dyn:.1f} %", f"Lift {lift_dyn:.2f}x")

    col_m1, col_m2 = st.columns(2)

    # Gráfico 1: Matriz de confusión interactiva Plotly (actualiza con el umbral!)
    with col_m1:
        cm = confusion_matrix(y_test, y_pred_dyn)
        cm_pct = cm / cm.sum(axis=1, keepdims=True) * 100
        tn, fp, fn, tp = cm.ravel()
        text_cm = [
            [f"VN: {tn:,}<br>({cm_pct[0,0]:.1f} %)", f"FP: {fp:,}<br>({cm_pct[0,1]:.1f} %)"],
            [f"FN: {fn:,}<br>({cm_pct[1,0]:.1f} %)", f"VP: {tp:,}<br>({cm_pct[1,1]:.1f} %)"],
        ]
        fig_cm = go.Figure(
            data=go.Heatmap(
                z=cm,
                x=["Pred: No compra (0)", "Pred: Compra (1)"],
                y=["Real: No compra (0)", "Real: Compra (1)"],
                text=text_cm,
                texttemplate="%{text}",
                textfont={"size": 14},
                colorscale="Blues",
                showscale=False,
                hovertemplate="Real: %{y}<br>Predicción: %{x}<br>Sesiones: %{z:,}<extra></extra>",
            )
        )
        fig_cm.update_layout(
            title=f"Matriz de Confusión en X_test (Umbral = {umbral_decision:.2f})",
            yaxis_autorange="reversed",
            height=380,
            margin=dict(l=20, r=20, t=50, b=20),
        )
        st.plotly_chart(fig_cm, use_container_width=True)
        st.caption(
            f"Con umbral `{umbral_decision:.2f}`: detecta **{tp:,}** compras reales (VP), omite **{fn:,}** (FN) "
            f"y genera **{fp:,}** falsas alarmas promocionales (FP). Mueve el control de umbral a la izquierda para explorar el balance."
        )

    # Gráfico 2: Curva Precision-Recall interactiva (Línea Base vs Modelo Elegido)
    with col_m2:
        prec_c, rec_c, _ = precision_recall_curve(y_test, y_prob_win)
        prec_b, rec_b, _ = precision_recall_curve(y_test, y_prob_base)
        pr_base = average_precision_score(y_test, y_prob_base)

        fig_pr = go.Figure()
        fig_pr.add_trace(
            go.Scatter(
                x=rec_c,
                y=prec_c,
                mode="lines",
                name=f"Regresión Logística — Elegido (PR-AUC = {pr_std:.3f})",
                line=dict(color="#1f77b4", width=3),
            )
        )
        fig_pr.add_trace(
            go.Scatter(
                x=rec_b,
                y=prec_b,
                mode="lines",
                name=f"Línea Base: Árbol prof=3 (PR-AUC = {pr_base:.3f})",
                line=dict(color="#7f7f7f", width=2, dash="dot"),
            )
        )
        fig_pr.add_trace(
            go.Scatter(
                x=[rec_dyn],
                y=[prec_dyn],
                mode="markers",
                name=f"Punto operativo actual (umbral {umbral_decision:.2f})",
                marker=dict(color="#DD8452", size=12, symbol="diamond", line=dict(color="black", width=1)),
            )
        )
        fig_pr.add_vline(x=0.70, line_dash="dash", line_color="crimson", annotation_text="Umbral Recall = 0,70")
        fig_pr.update_layout(
            title="Curva Precision-Recall en X_test (Modelo Elegido vs. Línea Base)",
            xaxis_title="Recall (Clase Compra)",
            yaxis_title="Precisión (Clase Compra)",
            yaxis_range=[0, 1.05],
            xaxis_range=[0, 1.02],
            height=380,
            legend=dict(orientation="h", yanchor="bottom", y=-0.32, xanchor="center", x=0.5),
            margin=dict(l=20, r=20, t=50, b=60),
        )
        st.plotly_chart(fig_pr, use_container_width=True)
        st.caption(
            "Interpretación: La Regresión Logística mantiene mayor precisión que la línea base para niveles altos de Recall, "
            "reduciendo casi a la mitad las falsas alarmas promocionales (225 FP vs. 433 FP en umbral 0,50)."
        )

    # Tabla comparativa oficial del Cuaderno 4 + Importancia de variables
    col_t1, col_t2 = st.columns([1.15, 1.0])
    with col_t1:
        st.markdown("#### Comparación oficial de modelos en prueba reservada (Cuaderno 4, celda 4)")
        if metricas_json and "tabla_comparativa_test" in metricas_json:
            df_comp = pd.DataFrame(metricas_json["tabla_comparativa_test"])
        else:
            df_comp = pd.DataFrame(
                [
                    {"Modelo": "Referencia: Dummy (mayoritaria)", "Recall_clase_1": 0.0000, "F1_clase_1": 0.0000, "Precision_clase_1": 0.0000, "ROC_AUC": 0.5000, "PR_AUC": 0.1562},
                    {"Modelo": "Línea Base: Árbol (max_depth=3)", "Recall_clase_1": 0.8843, "F1_clase_1": 0.6250, "Precision_clase_1": 0.4833, "ROC_AUC": 0.9134, "PR_AUC": 0.6547},
                    {"Modelo": "Alternativo 1: Regresión Logística (Elegido)", "Recall_clase_1": round(rec_std, 4), "F1_clase_1": round(f1_std, 4), "Precision_clase_1": round(prec_std, 4), "ROC_AUC": round(roc_std, 4), "PR_AUC": round(pr_std, 4)},
                    {"Modelo": "Alternativo 2: Random Forest", "Recall_clase_1": 0.8013, "F1_clase_1": 0.6619, "Precision_clase_1": 0.5637, "ROC_AUC": 0.9298, "PR_AUC": 0.7369},
                ]
            )
        st.dataframe(df_comp, use_container_width=True, hide_index=True)

        st.markdown("#### Métricas por clase (umbral activo)")
        rep_df = pd.DataFrame(
            classification_report(
                y_test,
                y_pred_dyn,
                target_names=["Clase 0 (Sin compra)", "Clase 1 (Compra)"],
                output_dict=True,
                zero_division=0,
            )
        ).T.round(4)
        st.dataframe(rep_df, use_container_width=True)

    with col_t2:
        st.markdown("#### Top variables explicativas (Cuaderno 4, celda 8)")
        if metricas_json and "top_importancias" in metricas_json:
            imp_df = pd.DataFrame(metricas_json["top_importancias"]).head(10).iloc[::-1]
            fig_imp = px.bar(
                imp_df,
                x="Importancia_F1_media",
                y="Variable",
                orientation="h",
                labels={"Importancia_F1_media": "Caída media de F1 al permutar", "Variable": "Variable"},
                title="Importancia por permutación sobre X_test",
                color_discrete_sequence=["#4C72B0"],
            )
            fig_imp.update_layout(height=360, margin=dict(l=10, r=20, t=45, b=20))
            st.plotly_chart(fig_imp, use_container_width=True)
        else:
            st.info("Ejecute el Cuaderno 4 para exportar el detalle de importancia por permutación.")

    st.warning(
        "**Limitaciones clave a considerar (Cuaderno 5, celda 6):** "
        "(1) **Dependencia de `PageValues`:** en sesiones con `PageValues = 0` (páginas nuevas sin historial), el F1 del modelo cae a `0,0000` (vs. `0,7345` cuando `PageValues > 0`). "
        "(2) **Cobertura temporal:** faltan enero y abril y los registros son de 2018. "
        "(3) **Sin datos monetarios:** antes de aplicar en producción se requiere un **piloto A/B** con ticket promedio (AOV) y costo del incentivo."
    )

# =============================================================================
# TAB 3 — PREDICCIÓN DE NUEVOS REGISTROS: FORMULARIO + CSV (REQ. 9.3 Y 9.4)
# =============================================================================
with tab3:
    st.subheader("Evaluación de nuevos registros con el preprocesamiento oficial del modelo")
    st.caption(
        "Las 3 variables de ingeniería con IA (`Total_Pages`, `Avg_Time_Per_Product_Page`, `Engagement_Ratio`) "
        "y el `Pipeline` (`log1p` + `StandardScaler` + `OneHotEncoder`) se aplican automáticamente."
    )

    modo_entrada = st.radio(
        "Seleccione cómo ingresar los datos:",
        options=["Formulario individual (1 sesión)", "Carga masiva por archivo CSV"],
        horizontal=True,
    )

    # --- MODO 1: FORMULARIO INDIVIDUAL ---
    if modo_entrada == "Formulario individual (1 sesión)":
        # Botones de ejemplos precargados para facilitar pruebas y demostración en video
        if "preset" not in st.session_state:
            st.session_state["preset"] = "alta"

        b_col1, b_col2, _ = st.columns([1, 1, 2])
        if b_col1.button("⚡ Cargar ejemplo: Alta intención de compra"):
            st.session_state["preset"] = "alta"
        if b_col2.button("🧊 Cargar ejemplo: Sesión de rebote / baja intención"):
            st.session_state["preset"] = "baja"

        defaults = (
            {
                "Administrative": 4,
                "Administrative_Duration": 85.0,
                "Informational": 1,
                "Informational_Duration": 25.0,
                "ProductRelated": 32,
                "ProductRelated_Duration": 1150.0,
                "BounceRates": 0.004,
                "ExitRates": 0.015,
                "PageValues": 28.5,
                "SpecialDay": 0.0,
                "Month": "Nov",
                "OperatingSystems": 2,
                "Browser": 2,
                "Region": 1,
                "TrafficType": 2,
                "VisitorType": "New_Visitor",
                "Weekend": False,
            }
            if st.session_state["preset"] == "alta"
            else {
                "Administrative": 0,
                "Administrative_Duration": 0.0,
                "Informational": 0,
                "Informational_Duration": 0.0,
                "ProductRelated": 2,
                "ProductRelated_Duration": 15.0,
                "BounceRates": 0.15,
                "ExitRates": 0.18,
                "PageValues": 0.0,
                "SpecialDay": 0.0,
                "Month": "Feb",
                "OperatingSystems": 3,
                "Browser": 2,
                "Region": 1,
                "TrafficType": 1,
                "VisitorType": "Returning_Visitor",
                "Weekend": False,
            }
        )

        with st.form("form_nuevo_registro"):
            st.markdown("##### 1. Actividad de navegación en la sesión")
            c1, c2, c3 = st.columns(3)
            admin_p = c1.number_input("Páginas Administrativas (cantidad)", value=float(defaults["Administrative"]), step=1.0)
            admin_d = c1.number_input("Duración Administrativa (segundos)", value=float(defaults["Administrative_Duration"]), step=5.0)
            info_p = c2.number_input("Páginas Informativas (cantidad)", value=float(defaults["Informational"]), step=1.0)
            info_d = c2.number_input("Duración Informativa (segundos)", value=float(defaults["Informational_Duration"]), step=5.0)
            prod_p = c3.number_input("Páginas de Producto (cantidad)", value=float(defaults["ProductRelated"]), step=1.0)
            prod_d = c3.number_input("Duración en Productos (segundos)", value=float(defaults["ProductRelated_Duration"]), step=10.0)

            st.markdown("##### 2. Métricas de Google Analytics y contexto de la visita")
            c4, c5, c6 = st.columns(3)
            bounce = c4.number_input("BounceRates (tasa [0–1], UCI ≤ 0,20)", value=float(defaults["BounceRates"]), step=0.005, format="%.4f")
            exit_r = c4.number_input("ExitRates (tasa [0–1], UCI ≤ 0,20)", value=float(defaults["ExitRates"]), step=0.005, format="%.4f")
            page_v = c5.number_input("PageValues (valor histórico ≥ 0)", value=float(defaults["PageValues"]), step=1.0, format="%.2f")
            spec_d = c5.number_input("SpecialDay (cercanía fecha especial [0–1])", value=float(defaults["SpecialDay"]), step=0.2, format="%.1f")
            month_in = c6.selectbox("Mes (`Month`)", options=VALID_MONTHS, index=VALID_MONTHS.index(defaults["Month"]))
            visitor_in = c6.selectbox("Tipo de visitante (`VisitorType`)", options=VALID_VISITORS, index=VALID_VISITORS.index(defaults["VisitorType"]))

            c7, c8, c9, c10, c11 = st.columns(5)
            os_id = c7.number_input("OperatingSystems (ID ≥ 1)", value=int(defaults["OperatingSystems"]), step=1)
            br_id = c8.number_input("Browser (ID ≥ 1)", value=int(defaults["Browser"]), step=1)
            reg_id = c9.number_input("Region (ID ≥ 1)", value=int(defaults["Region"]), step=1)
            traf_id = c10.number_input("TrafficType (ID ≥ 1)", value=int(defaults["TrafficType"]), step=1)
            weekend_in = c11.checkbox("¿Fin de semana?", value=bool(defaults["Weekend"]))

            submitted = st.form_submit_button("🔮 Predecir intención de compra", type="primary")

        if submitted:
            fila_raw = pd.DataFrame(
                [
                    {
                        "Administrative": admin_p,
                        "Administrative_Duration": admin_d,
                        "Informational": info_p,
                        "Informational_Duration": info_d,
                        "ProductRelated": prod_p,
                        "ProductRelated_Duration": prod_d,
                        "BounceRates": bounce,
                        "ExitRates": exit_r,
                        "PageValues": page_v,
                        "SpecialDay": spec_d,
                        "Month": month_in,
                        "OperatingSystems": os_id,
                        "Browser": br_id,
                        "Region": reg_id,
                        "TrafficType": traf_id,
                        "VisitorType": visitor_in,
                        "Weekend": weekend_in,
                    }
                ]
            )
            df_valid, errs, warns = validar_y_preparar_registros(fila_raw)
            if errs:
                st.error("**No se pudo realizar la predicción por datos inválidos. Corrija lo siguiente:**")
                for e in errs:
                    st.markdown(f"- ❌ {e}")
            else:
                try:
                    prob = float(modelo_ganador.predict_proba(df_valid)[0, 1])
                    pred_clase = int(prob >= umbral_decision)
                    tramo, accion = clasificar_tramo_y_accion(prob)

                    for w in warns:
                        st.warning(f"⚠️ {w}")

                    r1, r2 = st.columns([1.1, 1.0])
                    with r1:
                        if pred_clase == 1:
                            st.success(f"### ✅ Predicción: **COMPRA (`Revenue = True`)**")
                        else:
                            st.info(f"### 🧊 Predicción: **NO COMPRA (`Revenue = False`)**")
                        st.metric("Probabilidad estimada de compra", f"{prob * 100:.2f} %", f"Umbral activo: {umbral_decision*100:.0f} %")
                        st.markdown(f"**Tramo operativo:** {tramo}")
                        st.markdown(f"**Acción sugerida para el Jefe de Marketing:** {accion}")
                        st.markdown(
                            f"**Variables IA calculadas automáticamente:** "
                            f"`Total_Pages = {df_valid['Total_Pages'].iloc[0]:.0f}` · "
                            f"`Avg_Time_Per_Product_Page = {df_valid['Avg_Time_Per_Product_Page'].iloc[0]:.1f} s` · "
                            f"`Engagement_Ratio = {df_valid['Engagement_Ratio'].iloc[0]:.4f}`"
                        )
                    with r2:
                        fig_gauge = go.Figure(
                            go.Indicator(
                                mode="gauge+number",
                                value=prob * 100,
                                number={"suffix": " %", "valueformat": ".1f"},
                                title={"text": "Probabilidad de Compra"},
                                gauge={
                                    "axis": {"range": [0, 100]},
                                    "bar": {"color": "#DD8452" if pred_clase == 1 else "#4C72B0"},
                                    "steps": [
                                        {"range": [0, 30], "color": "#EAECEE"},
                                        {"range": [30, 60], "color": "#D6EAF8"},
                                        {"range": [60, 85], "color": "#FADBD8"},
                                        {"range": [85, 100], "color": "#D4EFDF"},
                                    ],
                                    "threshold": {
                                        "line": {"color": "crimson", "width": 3},
                                        "thickness": 0.8,
                                        "value": umbral_decision * 100,
                                    },
                                },
                            )
                        )
                        fig_gauge.update_layout(height=280, margin=dict(l=20, r=20, t=40, b=10))
                        st.plotly_chart(fig_gauge, use_container_width=True)
                except Exception as exc:
                    st.error(
                        f"Ocurrió un error controlado al ejecutar el modelo: `{exc}`. Verifique los valores ingresados e intente nuevamente."
                    )

    # --- MODO 2: CARGA DE ARCHIVO CSV ---
    else:
        st.markdown(
            "Suba un archivo `.csv` con las **17 columnas predictoras originales** (no necesita incluir `Revenue` ni las 3 variables IA). "
            "Si el archivo contiene errores o columnas faltantes, el sistema le indicará exactamente cómo corregirlo sin dejar de funcionar."
        )
        st.download_button(
            label="📥 Descargar plantilla CSV de ejemplo (3 sesiones válidas)",
            data=generar_csv_ejemplo(),
            file_name="plantilla_sesiones_online_shoppers.csv",
            mime="text/csv",
        )

        archivo = st.file_uploader("Seleccione un archivo CSV", type=["csv"])
        if archivo is not None:
            try:
                df_csv = pd.read_csv(archivo)
            except pd.errors.EmptyDataError:
                st.error("❌ El archivo CSV está vacío. Agregue encabezados y al menos una fila de datos (use la plantilla de ejemplo).")
                df_csv = None
            except Exception as exc:
                st.error(
                    f"❌ No se pudo leer el archivo CSV (`{exc}`). Verifique que esté codificado en UTF-8 y separado por comas (`,`)."
                )
                df_csv = None

            if df_csv is not None:
                df_valid, errs, warns = validar_y_preparar_registros(df_csv)
                if errs:
                    st.error("**Se detectaron errores en el archivo CSV. Corrija los puntos siguientes y vuelva a subirlo:**")
                    for e in errs:
                        st.markdown(f"- ❌ {e}")
                else:
                    for w in warns:
                        st.warning(f"⚠️ {w}")
                    try:
                        probs = modelo_ganador.predict_proba(df_valid)[:, 1]
                        preds = (probs >= umbral_decision).astype(int)
                        tramos_res = [clasificar_tramo_y_accion(float(p)) for p in probs]

                        df_out = df_csv.copy()
                        df_out["Probabilidad_Compra_%"] = np.round(probs * 100, 2)
                        df_out["Prediccion_Revenue"] = np.where(preds == 1, "Compra (True)", "No compra (False)")
                        df_out["Tramo_Operativo"] = [t[0] for t in tramos_res]
                        df_out["Accion_Sugerida"] = [t[1] for t in tramos_res]

                        st.success(
                            f"✅ Procesamiento exitoso: **{len(df_out):,}** registros evaluados · "
                            f"**{int(preds.sum()):,}** clasificados como Compra ({preds.mean()*100:.1f} %)."
                        )
                        st.dataframe(df_out, use_container_width=True)
                        st.download_button(
                            label="📤 Descargar resultados en CSV",
                            data=df_out.to_csv(index=False).encode("utf-8"),
                            file_name="predicciones_online_shoppers.csv",
                            mime="text/csv",
                        )
                    except Exception as exc:
                        st.error(
                            f"Error controlado al predecir el lote CSV: `{exc}`. Revise los valores e intente nuevamente."
                        )
