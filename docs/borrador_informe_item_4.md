# Borrador del Informe — Sección 4: Modelado (15 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~0,7 a 0,8 páginas.  
> **Todas las cifras verificadas directamente de `notebooks/03_modelado.ipynb` ejecutado con `SEMILLA_GRUPO = 10`.**

---

## 4. Modelado (15 %)

### 4.1 Preguntas CRISP-DM (*Modeling*)
Las 3 preguntas de la fase *Modeling* de la guía CRISP-DM 1.0 (indicando tarea oficial y respuesta en ≤ 3 líneas) se presentan en el **Anexo A** (`docs/anexos_crisp_dm.md`).

### 4.2 Técnica y métricas de evaluación *(Cuaderno 3, celda 3)*
- **Técnica:** **Clasificación binaria supervisada**, orientada a predecir `Revenue` (`1 = compra`, `0 = sin compra`) a partir de las 20 variables predictoras preparadas en la Fase 3 (17 originales + 3 atributos creados con IA).
- **Métricas seleccionadas y justificación:**
  1. **Recall de la clase positiva (`Revenue = 1`):** Coherente con la pregunta analítica y el criterio de éxito (`1.5`: ≥ 0,70), mide qué proporción de los compradores reales detecta el modelo; en comercio electrónico perder una venta real (falso negativo) resulta más costoso que enviar un incentivo promocional a un no-comprador.
  2. **F1-score de la clase positiva (`Revenue = 1`):** Media armónica entre precisión y recall (`1.5`: ≥ 0,60). Es especialmente adecuada ante el desbalanceo de clases (84,39 % vs. 15,61 % en la muestra limpia), pues penaliza el exceso de falsos positivos e impide caer en la trampa de la exactitud global (*accuracy*), donde un clasificador trivial obtiene ~84,4 % con utilidad comercial nula.
  3. **Métricas complementarias:** Precisión (clase 1), **ROC-AUC** y **PR-AUC** (*Average Precision*), especialmente informativa en clases minoritarias.

### 4.3 Esquema de validación *(Cuaderno 3, celdas 2–3)*
Se empleó una **partición estratificada entrenamiento/prueba 70/30** sobre la muestra limpia del 80 % (`6.843` entrenamiento / `2.933` prueba), fijando la semilla igual al número de grupo (**`SEMILLA_GRUPO = 10`**). Para seleccionar hiperparámetros se aplicó **Validación Cruzada Estratificada `k = 5` (`StratifiedKFold`, semilla `10`) exclusivamente sobre el conjunto de entrenamiento (70 %)**. El conjunto de prueba (30 %) permaneció **completamente reservado** durante todo el modelado y nunca se usó para escalar, codificar ni ajustar hiperparámetros.

### 4.4 Modelo de línea base *(Cuaderno 3, celda 4)*
Como piso trivial se verificó un `DummyClassifier(strategy="most_frequent")`, que predice siempre la clase mayoritaria (`Recall = 0,0000`, `F1 = 0,0000`, `PR-AUC = 0,1561`). Como **línea base declarada** se construyó un **Árbol de Decisión de poca profundidad (`DecisionTreeClassifier`, `max_depth=3`, `class_weight="balanced"`, `random_state=10`)** dentro del `Pipeline` de preprocesamiento, obteniendo en CV (`k = 5`, entrenamiento) **Recall = `0,8567 ± 0,0176`**, **F1-score = `0,6090 ± 0,0246`**, **Precisión = `0,4739`** y **PR-AUC = `0,6371`**.

### 4.5 Modelos alternativos e hiperparámetros *(Cuaderno 3, celdas 5–7)*
Para mejorar el equilibrio precisión/recall frente a la línea base se entrenaron **dos modelos alternativos** con las mismas **20 variables predictoras** (76 columnas tras `Pipeline`) mediante `GridSearchCV` (`k = 5` en `X_train`, optimizando `f1`):

| Modelo | Hiperparámetros probados (rango) | Valores elegidos (`best_params_`) | Recall CV (train) | F1-score CV (train) | Precisión CV | PR-AUC CV |
|---|---|---|---:|---:|---:|---:|
| **Línea Base:** Árbol de Decisión | `max_depth=3`, `class_weight='balanced'` *(fijo)* | `max_depth=3`, `class_weight='balanced'` | 0,8567 | 0,6090 | 0,4739 | 0,6371 |
| **Alternativo 1:** Regresión Logística | `C ∈ [0.01, 0.1, 1.0, 10.0]`; `class_weight ∈ ['balanced', {0:1,1:3}, {0:1,1:4}]`; `max_iter=1000` | `C=0.01`, `class_weight={0: 1, 1: 3}` | 0,7276 | **0,6619** | **0,6071** | 0,6545 |
| **Alternativo 2:** Random Forest | `n_estimators ∈ [150, 250]`; `max_depth ∈ [6, 10, 14]`; `min_samples_leaf ∈ [2, 6]`; `class_weight ∈ ['balanced', 'balanced_subsample']` | `n_estimators=250`, `max_depth=14`, `min_samples_leaf=2`, `class_weight='balanced'` | 0,7856 | 0,6596 | 0,5685 | **0,6978** |

Ambos alternativos superaron claramente el F1-score de la línea base en validación cruzada (`+0,0529` y `+0,0506`) y redujeron drásticamente las falsas alarmas; sus pipelines entrenados sobre `X_train` se guardaron en `models/` para evaluarlos sobre `X_test` en la Fase 5 *(gráfico en Cuaderno 3, celda 7)*.

### 4.6 Revisión de fuga de información *(Cuaderno 3, celda 8)*
- **¿Alguna variable contiene información que no estaría disponible al momento de tomar la decisión?** **No.** Todas las variables describen comportamiento observable durante la navegación previo al cierre. En particular, `PageValues` es el valor histórico promedio de Google Analytics asignado a las páginas visitadas antes de transacciones previas (Sakar et al., 2019), disponible antes del desenlace actual. Como auditoría adicional de sensibilidad (*Cuaderno 3, celda 8*), en CV sobre entrenamiento Random Forest obtuvo `Recall = 0,7856`, `F1 = 0,6596` y `ROC-AUC = 0,9171` **con `PageValues`**, frente a `Recall = 0,5768`, `F1 = 0,4160` y `ROC-AUC = 0,7683` **sin `PageValues`**, confirmando su alto peso predictivo y la necesidad de documentarlo como limitación en Fase 6.
- **¿El escalado, la imputación y la selección de variables se ajustaron solo con los datos de entrenamiento?** **Sí.** Todo el preprocesamiento (`log1p`, `StandardScaler` y `OneHotEncoder(handle_unknown="ignore")`) está encapsulado dentro de `sklearn.pipeline.Pipeline`, ajustándose exclusivamente en cada *fold* de entrenamiento dentro de `GridSearchCV` y sobre `X_train`, sin tocar `X_test`. No fue necesaria imputación (0,00 % de faltantes).
- **¿Hay registros duplicados o casi duplicados entre entrenamiento y prueba?** **No existen duplicados exactos (`0` filas idénticas entre `X_train` y `X_test`)**, gracias a la eliminación de 88 duplicados previa al *split* 70/30. En la auditoría de casi-duplicados por vecinos más cercanos (*Cuaderno 3, celda 8*) se detectaron **176 perfiles numéricos idénticos (`6,00 %` de prueba; 175 `Revenue=0` y 1 `Revenue=1`)**, correspondientes a sesiones breves de rebote con contadores en cero que difieren en mes, región, navegador o canal de tráfico y no representan usuarios repetidos.
