# Solemne III — Dashboard Interactivo: Predicción de Intención de Compra Online (Grupo 10)

Proyecto grupal (**Grupo 10**, semilla aleatoria oficial `SEMILLA_GRUPO = 10`) de la asignatura **Introducción a la Ciencia de Datos** (Universidad San Sebastián), desarrollado bajo la metodología **CRISP-DM 1.0** utilizando el conjunto de datos **Online Shoppers Purchasing Intention Dataset** (UCI Machine Learning Repository #468, DOI: `10.24432/C5F88Q`).

- **Aplicación web desplegada (URL pública sin credenciales):** https://7yb4pp8kzfjq2eugzvokcd.streamlit.app/
- **Repositorio del proyecto:** https://github.com/bestwisheshadowhtml/solemne3-onlineshopper-

---

## Ejecución local del Dashboard y Cuadernos (Requisito 9.5)

### Requisitos previos
- **Python 3.11 o 3.12** ([python.org](https://www.python.org/downloads/)).

### Pasos de instalación y ejecución
```bash
# 1. Clonar el repositorio
git clone https://github.com/bestwisheshadowhtml/solemne3-onlineshopper-.git
cd solemne3-onlineshopper-

# 2. Crear y activar entorno virtual
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar el Dashboard Interactivo localmente (abre en http://localhost:8501)
streamlit run app/app.py
```

Para ejecutar los cuadernos `.ipynb` localmente con Jupyter:
```bash
pip install jupyter
jupyter notebook notebooks/
```

---

## Estructura del repositorio

```text
solemne3-onlineshopper-/
├── app/
│   └── app.py                             # Dashboard interactivo en Python (Streamlit + Plotly)
├── config.py                              # Configuración centralizada (SEMILLA_GRUPO = 10)
├── requirements.txt                       # Dependencias de Python
├── README.md                              # Instrucciones de ejecución local
├── data/
│   └── online_shoppers_intention.csv      # Dataset original UCI (#468, 12.330 x 18)
├── models/
│   ├── modelo_ganador.joblib              # Pipeline final entrenado (Regresión Logística)
│   └── metricas_evaluacion.json           # Métricas verificadas sobre prueba reservada (X_test)
└── notebooks/
    ├── 01_comprension_datos.ipynb         # Comprensión de los datos y muestra estratificada 80 %
    ├── 02_preparacion_datos.ipynb         # Limpieza, PCA, ingeniería de características con IA y Pipeline
    ├── 03_modelado.ipynb                  # Línea base, modelos alternativos (GridSearchCV) y revisión de fuga
    ├── 04_evaluacion_tecnica.ipynb        # Evaluación en prueba reservada, matriz de confusión y curvas ROC/PR
    ├── 05_evaluacion_problema.ipynb       # Contraste con criterio de éxito, perfiles y limitaciones
    ├── 06_propuesta_aplicacion.ipynb      # Hallazgos localizados, política por tramos y diseño de piloto A/B
    └── 07_revision_critica_ia.ipynb       # Registro de consulta a IA y contraste cuantitativo con datos
```

---

## Ejecución rápida de los Cuadernos en Google Colab (1 clic)

- **Cuaderno 1 — Comprensión de los datos:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/01_comprension_datos.ipynb
- **Cuaderno 2 — Preparación de los datos:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/02_preparacion_datos.ipynb
- **Cuaderno 3 — Modelado y fuga de información:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/03_modelado.ipynb
- **Cuaderno 4 — Evaluación técnica:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/04_evaluacion_tecnica.ipynb
- **Cuaderno 5 — Evaluación del problema:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/05_evaluacion_problema.ipynb
- **Cuaderno 6 — Propuesta de aplicación:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/06_propuesta_aplicacion.ipynb
- **Cuaderno 7 — Revisión crítica con IA:** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/07_revision_critica_ia.ipynb
