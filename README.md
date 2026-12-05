# Solemne III — Dashboard Interactivo: Predicción de Intención de Compra Online

Proyecto grupal para la asignatura **Introducción a la Ciencia de Datos** (Universidad San Sebastián — Semana 17), desarrollado bajo la metodología **CRISP-DM 1.0** utilizando el conjunto de datos **Online Shoppers Purchasing Intention Dataset** (UCI Repository #468, DOI: `10.24432/C5F88Q`).

## Estado del avance (Semana 1)

| Fase CRISP-DM / Requisito | Estado | Archivos principales |
|---|---|---|
| **1. Comprensión del problema (`1.1–1.5`)** | Completo | `docs/borrador_informe_items_1_a_3.md`, `docs/anexos_crisp_dm.md` |
| **2. Comprensión de los datos (`2.1–2.7`)** | Completo (listo para ejecutar y guardar salidas) | `notebooks/01_comprension_datos.ipynb`, `data/online_shoppers_intention.csv` |
| **3. Preparación de los datos (`3.1–3.6`)** | Completo (listo para ejecutar y guardar salidas) | `notebooks/02_preparacion_datos.ipynb` |
| **4–5. Modelado y Evaluación técnica (`4.1–5.3`)** | Planificado (Semana 2) | `notebooks/03_modelado_evaluacion.ipynb` *(próximo paso)* |
| **6–8. Evaluación problema, Aplicación y Revisión IA (`6.1–8.3`)** | Planificado (Semana 2–3) | `docs/` |
| **9. Dashboard Interactivo y Despliegue (`9.1–9.6`)** | Planificado (Semana 3) | `app/app.py` *(Streamlit + Plotly en Streamlit Community Cloud)* |

---

## Estructura del repositorio

```text
solemne3-online-shoppers/
├── config.py                              # Parámetro central SEMILLA_GRUPO y rutas
├── requirements.txt                       # Dependencias exactas del proyecto
├── README.md                              # Documentación e instrucciones de ejecución (req. 9.5)
├── data/
│   ├── online_shoppers_intention.csv      # Dataset original UCI (#468, 12.330 x 18)
│   ├── muestra_80_estratificada.csv       # Generado al ejecutar Cuaderno 1 (req. 2.7)
│   └── preparados/                        # Particiones train/test generadas en Cuaderno 2
├── notebooks/
│   ├── 01_comprension_datos.ipynb         # Cuaderno 1: EDA, calidad, gráficos y muestra 80%
│   └── 02_preparacion_datos.ipynb         # Cuaderno 2: limpieza, PCA, 3 variables IA y Pipeline
└── docs/
    ├── borrador_informe_items_1_a_3.md    # Texto estructurado para el informe (máx. 5 págs.)
    ├── anexos_crisp_dm.md                 # Preguntas CRISP-DM, registro IA y contribuciones
    ├── guia_trabajo_equipo_github.md      # Guía de colaboración GitHub + Colab/VS Code
    └── figuras/                           # Gráficos PNG exportados por los cuadernos
```

---

## Semilla aleatoria del grupo (Requisito obligatorio)

> **IMPORTANTE:** La rúbrica exige usar como semilla aleatoria el **número oficial del grupo** en la muestra estratificada del 80 % y en todas las particiones/modelos.
>
> Actualmente está configurada en `SEMILLA_GRUPO = 1` como valor temporal. Al recibir el número oficial, actualizarlo en:
> 1. `config.py`
> 2. `notebooks/01_comprension_datos.ipynb` (Celda 2)
> 3. `notebooks/02_preparacion_datos.ipynb` (Celda 2)
>
> Luego re-ejecutar todos los cuadernos de principio a fin (`Run All`).

---

## Ejecución local (Requisito 9.5)

### Requisitos previos
- **Python 3.11 o 3.12** (descargado desde [python.org](https://www.python.org/downloads/) o instalado con `winget install Python.Python.3.12`).

### Pasos de instalación y ejecución
```bash
# 1. Clonar el repositorio
git clone https://github.com/<TU_USUARIO>/solemne3-online-shoppers.git
cd solemne3-online-shoppers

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

---

## Ejecución rápida en Google Colab (sin instalación local)

1. Abrir [Google Colab](https://colab.research.google.com/) → pestaña **GitHub** → pegar la URL de este repositorio.
2. Abrir `notebooks/01_comprension_datos.ipynb` y ejecutar **Entorno de ejecución → Ejecutar todas**.
3. Repetir con `notebooks/02_preparacion_datos.ipynb`.
4. Ambos cuadernos descargan el dataset oficial de UCI automáticamente si el CSV local no está presente en el entorno de Colab.
