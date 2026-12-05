# Solemne III — Dashboard Interactivo: Predicción de Intención de Compra Online (Grupo 10)

Proyecto grupal (**Grupo 10**, semilla oficial `SEMILLA_GRUPO = 10`) para la asignatura **Introducción a la Ciencia de Datos** (Universidad San Sebastián — Semana 17), desarrollado bajo la metodología **CRISP-DM 1.0** utilizando el conjunto de datos **Online Shoppers Purchasing Intention Dataset** (UCI Repository #468, DOI: `10.24432/C5F88Q`).

## Estado del avance

| Fase CRISP-DM / Requisito | Estado | Archivos principales |
|---|---|---|
| **1. Comprensión del problema (`1.1–1.5`)** | ✅ Completo | `docs/borrador_informe_items_1_a_3.md`, `docs/anexos_crisp_dm.md` |
| **2. Comprensión de los datos (`2.1–2.7`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/01_comprension_datos.ipynb`, `data/online_shoppers_intention.csv` |
| **3. Preparación de los datos (`3.1–3.6`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/02_preparacion_datos.ipynb` |
| **4. Modelado (`4.1–4.6`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/03_modelado.ipynb`, `docs/borrador_informe_item_4.md`, `docs/anexos_crisp_dm.md` |
| **5. Evaluación técnica (`5.1–5.3`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/04_evaluacion_tecnica.ipynb`, `docs/borrador_informe_item_5.md` |
| **6. Evaluación del problema (`6.1–6.2`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/05_evaluacion_problema.ipynb`, `docs/borrador_informe_items_6_a_8.md` |
| **7. Propuesta de aplicación (`7.1–7.2`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `notebooks/06_propuesta_aplicacion.ipynb`, `docs/borrador_informe_items_6_a_8.md` |
| **8. Revisión crítica con IA (`8.1–8.3`)** | ✅ Completo (`SEMILLA_GRUPO = 10`) | `docs/borrador_informe_items_6_a_8.md`, `docs/anexos_crisp_dm.md` |
| **9. Dashboard Interactivo y Despliegue (`9.1–9.6`)** | Próximo paso | `app/app.py` *(Streamlit + Plotly en Streamlit Community Cloud)* |

---

## Estructura del repositorio

```text
solemne3-onlineshopper-/
├── config.py                              # Parámetro central SEMILLA_GRUPO = 10 y rutas
├── requirements.txt                       # Dependencias exactas del proyecto
├── README.md                              # Documentación e instrucciones de ejecución (req. 9.5)
├── data/
│   ├── online_shoppers_intention.csv      # Dataset original UCI (#468, 12.330 x 18)
│   ├── muestra_80_estratificada.csv       # Generado al ejecutar Cuaderno 1 (req. 2.7)
│   └── preparados/                        # Particiones train/test generadas en Cuaderno 2
├── models/                                # Pipelines .joblib y metricas_evaluacion.json (Fase 4–5)
├── notebooks/
│   ├── 01_comprension_datos.ipynb         # Cuaderno 1: EDA, calidad, gráficos y muestra 80%
│   ├── 02_preparacion_datos.ipynb         # Cuaderno 2: limpieza, PCA, 3 variables IA y Pipeline
│   ├── 03_modelado.ipynb                  # Cuaderno 3: línea base, alternativos (GridSearch) y fuga 4.6
│   ├── 04_evaluacion_tecnica.ipynb        # Cuaderno 4: prueba reservada, matriz confusión, ROC/PR y ganador
│   ├── 05_evaluacion_problema.ipynb       # Cuaderno 5: contraste 1.5, perfiles VP/FP/FN, tramos prob. y límites 6.2
│   └── 06_propuesta_aplicacion.ipynb      # Cuaderno 6: hallazgos 7.1, matriz de decisión por tramos y piloto A/B 7.2
└── docs/
    ├── borrador_informe_items_1_a_3.md    # Texto estructurado para el informe (Ítems 1–3)
    ├── borrador_informe_item_4.md         # Texto estructurado para el informe (Ítem 4)
    ├── borrador_informe_item_5.md         # Texto estructurado para el informe (Ítem 5)
    ├── borrador_informe_items_6_a_8.md    # Texto estructurado para el informe (Ítems 6, 7 y 8)
    ├── anexos_crisp_dm.md                 # Preguntas CRISP-DM (1.1–4.1), revisión IA (8.1–8.2) y contribuciones
    ├── guia_trabajo_equipo_github.md      # Guía de colaboración GitHub + Colab/VS Code
    └── figuras/                           # Gráficos PNG exportados por los cuadernos
```

---

## Semilla aleatoria del grupo (Requisito obligatorio)

> **SEMILLA OFICIAL DEL GRUPO 10:** `SEMILLA_GRUPO = 10`
>
> Fijada de forma uniforme en `config.py` y en los 6 cuadernos (`01` a `06`) para garantizar 100 % de reproducibilidad en la muestra estratificada del 80 %, partición 70/30, validación cruzada `k = 5`, modelos y evaluación.

---

## Ejecución rápida en Google Colab (1 clic, sin instalación local)

- **Cuaderno 1 (Ítem 2 — Comprensión de datos):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/01_comprension_datos.ipynb
- **Cuaderno 2 (Ítem 3 — Preparación de datos):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/02_preparacion_datos.ipynb
- **Cuaderno 3 (Ítem 4 — Modelado y Fuga 4.6):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/03_modelado.ipynb
- **Cuaderno 4 (Ítem 5 — Evaluación técnica):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/04_evaluacion_tecnica.ipynb
- **Cuaderno 5 (Ítem 6 — Evaluación del problema y límites):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/05_evaluacion_problema.ipynb
- **Cuaderno 6 (Ítem 7 — Propuesta de aplicación y piloto A/B):** https://colab.research.google.com/github/bestwisheshadowhtml/solemne3-onlineshopper-/blob/main/notebooks/06_propuesta_aplicacion.ipynb

Cada cuaderno descarga el dataset oficial de UCI y reconstruye las particiones exactas con `SEMILLA_GRUPO = 10` automáticamente si se ejecuta de forma independiente en Colab.

---

## Ejecución local (Requisito 9.5)

### Requisitos previos
- **Python 3.11 o 3.12** (instalador oficial de [python.org](https://www.python.org/downloads/) o `winget install Python.Python.3.12`).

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

# 4. Ejecutar cuadernos en orden (Jupyter / VS Code)
jupyter notebook notebooks/
```

*(En Fase 9 se añadirá aquí el comando `streamlit run app/app.py` para ejecutar el dashboard interactivo localmente).*
