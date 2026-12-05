# Solemne III — Dashboard Interactivo: Predicción de Intención de Compra Online (Grupo 10)

Proyecto grupal (**Grupo 10**, semilla oficial `SEMILLA_GRUPO = 10`) para la asignatura **Introducción a la Ciencia de Datos** (Universidad San Sebastián — Semana 17), desarrollado bajo la metodología **CRISP-DM 1.0** utilizando el conjunto de datos **Online Shoppers Purchasing Intention Dataset** (UCI Repository #468, DOI: `10.24432/C5F88Q`).

- **Dashboard público desplegado (Req. 9.1):** `[Pegar aquí la URL pública de Streamlit Community Cloud tras hacer Deploy]`
- **Repositorio oficial:** https://github.com/bestwisheshadowhtml/solemne3-onlineshopper-

---

## Estado del proyecto (100 % completado — Ítems 1 al 9)

| Fase CRISP-DM / Requisito | Estado | Archivos principales |
|---|---|---|
| **1. Comprensión del problema (`1.1–1.5`)** | ✅ Completo | `docs/borrador_informe_items_1_a_3.md`, `docs/anexos_crisp_dm.md` |
| **2. Comprensión de los datos (`2.1–2.7`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/01_comprension_datos.ipynb`, `data/online_shoppers_intention.csv` |
| **3. Preparación de los datos (`3.1–3.6`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/02_preparacion_datos.ipynb`, `docs/borrador_informe_items_1_a_3.md` |
| **4. Modelado (`4.1–4.6`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/03_modelado.ipynb`, `docs/borrador_informe_item_4.md`, `docs/anexos_crisp_dm.md` |
| **5. Evaluación técnica (`5.1–5.3`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/04_evaluacion_tecnica.ipynb`, `docs/borrador_informe_item_5.md` |
| **6. Evaluación del problema (`6.1–6.2`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/05_evaluacion_problema.ipynb`, `docs/borrador_informe_items_6_a_8.md` |
| **7. Propuesta de aplicación (`7.1–7.2`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/06_propuesta_aplicacion.ipynb`, `docs/borrador_informe_items_6_a_8.md` |
| **8. Revisión crítica con IA (`8.1–8.3`)** | ✅ Ejecutado (`SEMILLA_GRUPO = 10`) | `notebooks/07_revision_critica_ia.ipynb`, `docs/borrador_informe_items_6_a_8.md`, `docs/anexos_crisp_dm.md` |
| **9. Dashboard Interactivo y Despliegue (`9.1–9.6`)** | ✅ Listo y verificado | `app/app.py`, `requirements.txt`, `docs/guia_despliegue_y_video.md` |

## Resumen de resultados oficiales (Grupo 10, conjunto de prueba reservado `n = 2.933`)

- **Modelo elegido:** Regresión Logística (`C=0,01`, `class_weight={0: 1, 1: 3}`)
- **Métricas en prueba (`X_test`):** **Recall = `0,7642`** (≥ 0,70 ✅) | **F1-score = `0,6776`** (≥ 0,60 ✅) | **Precisión = `0,6087`** | **ROC-AUC = `0,9230`** | **PR-AUC = `0,6873`** | **Lift = `3,90x`**

---

## Estructura del repositorio

```text
solemne3-onlineshopper-/
├── app/
│   └── app.py                             # Dashboard interactivo Streamlit + Plotly (Req. 9.1–9.6)
├── config.py                              # Parámetro central SEMILLA_GRUPO = 10 y rutas
├── requirements.txt                       # Dependencias exactas para ejecución local y Streamlit Cloud
├── README.md                              # Documentación e instrucciones de ejecución local (Req. 9.5)
├── data/
│   ├── online_shoppers_intention.csv      # Dataset original UCI (#468, 12.330 x 18)
│   └── muestra_80_estratificada.csv       # Muestra estratificada 80 % (9.864 filas, semilla 10)
├── models/
│   ├── modelo_ganador.joblib              # Pipeline final Regresión Logística
│   └── metricas_evaluacion.json           # Métricas verificadas de Cuaderno 4 (Req. 9.2)
├── notebooks/
│   ├── 01_comprension_datos.ipynb         # Cuaderno 1: EDA, calidad, gráficos y muestra 80 %
│   ├── 02_preparacion_datos.ipynb         # Cuaderno 2: limpieza, PCA, 3 variables IA y Pipeline
│   ├── 03_modelado.ipynb                  # Cuaderno 3: línea base, alternativos (GridSearch) y fuga 4.6
│   ├── 04_evaluacion_tecnica.ipynb        # Cuaderno 4: prueba reservada, matriz confusión, ROC/PR y ganador
│   ├── 05_evaluacion_problema.ipynb       # Cuaderno 5: contraste 1.5, perfiles VP/FP/FN, tramos prob. y límites 6.2
│   ├── 06_propuesta_aplicacion.ipynb      # Cuaderno 6: hallazgos 7.1, matriz de decisión por tramos y piloto A/B 7.2
│   └── 07_revision_critica_ia.ipynb       # Cuaderno 7: revisión crítica IA (8.1–8.3) y evidencia antes/después
└── docs/
    ├── borrador_informe_items_1_a_3.md    # Texto completo verificado (Ítems 1–3)
    ├── borrador_informe_item_4.md         # Texto completo verificado (Ítem 4)
    ├── borrador_informe_item_5.md         # Texto completo verificado (Ítem 5)
    ├── borrador_informe_items_6_a_8.md    # Texto completo verificado (Ítems 6, 7 y 8)
    ├── anexos_crisp_dm.md                 # Preguntas CRISP-DM (1.1–4.1), revisión IA (8.1–8.2) y contribuciones
    ├── guia_trabajo_equipo_github.md      # Guía de colaboración GitHub + Colab/VS Code
    ├── guia_despliegue_y_video.md         # Guía de despliegue en Streamlit Cloud, informe ≤ 5 págs. y guion video
    └── figuras/                           # 14 figuras PNG exportadas por los cuadernos
```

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

*(Si también deseas ejecutar los cuadernos `.ipynb` localmente con Jupyter: `pip install jupyter` y luego `jupyter notebook notebooks/`).*

---

## Ejecución rápida de los 7 Cuadernos en Google Colab (1 clic)

- **Cuaderno 1 (Ítem 2):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/01_comprension_datos.ipynb
- **Cuaderno 2 (Ítem 3):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/02_preparacion_datos.ipynb
- **Cuaderno 3 (Ítem 4):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/03_modelado.ipynb
- **Cuaderno 4 (Ítem 5):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/04_evaluacion_tecnica.ipynb
- **Cuaderno 5 (Ítem 6):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/05_evaluacion_problema.ipynb
- **Cuaderno 6 (Ítem 7):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/06_propuesta_aplicacion.ipynb
- **Cuaderno 7 (Ítem 8):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/07_revision_critica_ia.ipynb
