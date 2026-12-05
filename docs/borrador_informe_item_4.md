# Borrador del Informe — Sección 4: Modelado (15 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~0,7 a 0,8 páginas.  
> **Nota:** Todas las cifras marcadas `[COMPLETAR TRAS EJECUTAR CUADERNO 3]` corresponden a salidas directas de `notebooks/03_modelado.ipynb` al correrlo en Google Colab con la semilla del grupo (`SEMILLA_GRUPO`).

---

## 4. Modelado (15 %)

### 4.1 Preguntas CRISP-DM (*Modeling*)
Las 3 preguntas de la fase *Modeling* de la guía CRISP-DM 1.0 (indicando tarea oficial y respuesta en ≤ 3 líneas) se presentan en el **Anexo A** (`docs/anexos_crisp_dm.md`).

### 4.2 Técnica y métricas de evaluación *(Cuaderno 3, celda 3)*
- **Técnica:** **Clasificación binaria supervisada**, orientada a predecir la variable `Revenue` (`1 = compra`, `0 = sin compra`) a partir de las 20 variables predictoras preparadas en la Fase 3 (17 originales + 3 atributos creados con IA).
- **Métricas seleccionadas y justificación:**
  1. **Recall de la clase positiva (`Revenue = 1`):** Coherente con la pregunta analítica y el criterio de éxito (`1.5`: ≥ 0,70), mide qué proporción de los compradores reales logra detectar el modelo; en comercio electrónico perder un comprador potencial (falso negativo) resulta más costoso que enviar un incentivo promocional a un no-comprador.
  2. **F1-score de la clase positiva (`Revenue = 1`):** Media armónica entre precisión y recall (`1.5`: ≥ 0,60). Es especialmente adecuada ante el fuerte desbalanceo de clases (84,53 % vs. 15,47 %), ya que penaliza el exceso de falsos positivos e impide caer en la trampa de la exactitud global (*accuracy*), donde un modelo trivial que nunca predice compra obtendría ~84,5 % de exactitud con utilidad comercial nula.
  3. **Métricas complementarias:** Precisión (clase 1), **ROC-AUC** y **PR-AUC** (*Average Precision*), siendo esta última particularmente informativa para clases minoritarias.

### 4.3 Esquema de validación *(Cuaderno 3, celdas 2–3)*
Se empleó una **partición estratificada entrenamiento/prueba 70/30** sobre la muestra limpia del 80 %, fijando la semilla aleatoria igual al número de grupo (`SEMILLA_GRUPO = 1`, actualizable al número oficial). Para seleccionar hiperparámetros y comparar configuraciones se aplicó **Validación Cruzada Estratificada con `k = 5` folds (`StratifiedKFold`, misma semilla fija) exclusivamente sobre el conjunto de entrenamiento (70 %)**. El conjunto de prueba (30 %) permanece **completamente reservado** durante todo el modelado y no se utiliza para escalar, codificar ni ajustar hiperparámetros, garantizando una evaluación honesta en la Fase 5.

### 4.4 Modelo de línea base *(Cuaderno 3, celda 4)*
Como piso de referencia trivial se verificó un `DummyClassifier(strategy="most_frequent")`, el cual predice siempre la clase mayoritaria (`Recall = 0,00`, `F1 = 0,00`), confirmando la necesidad de un modelo real. Como **línea base declarada** se construyó un **Árbol de Decisión simple de poca profundidad (`DecisionTreeClassifier`, `max_depth=3`, `class_weight="balanced"`, `random_state=SEMILLA_GRUPO`)** encapsulado dentro del `Pipeline` de preprocesamiento. En validación cruzada (`k = 5`, entrenamiento) obtuvo **Recall = `[COMPLETAR]`** y **F1-score = `[COMPLETAR]`**.

### 4.5 Modelos alternativos e hiperparámetros *(Cuaderno 3, celdas 5–7)*
Para superar la línea base se entrenaron **dos modelos alternativos** usando exactamente las mismas **20 variables predictoras** (10 numéricas originales + 3 variables IA + `Weekend` + 6 categóricas en One-Hot Encoding) mediante `GridSearchCV` (`k = 5` en `X_train`, optimizando `f1`):

| Modelo | Hiperparámetros probados (rango) | Valores elegidos (`best_params_`) | Recall CV (train) | F1-score CV (train) | PR-AUC CV (train) |
|---|---|---|---:|---:|---:|
| **Línea Base:** Árbol de Decisión | `max_depth=3`, `class_weight='balanced'` *(fijo)* | `max_depth=3`, `class_weight='balanced'` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Alternativo 1:** Regresión Logística | `C ∈ [0.01, 0.1, 1.0, 10.0]`; `class_weight ∈ ['balanced', {0:1,1:3}, {0:1,1:4}]`; `max_iter=1000` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Alternativo 2:** Random Forest | `n_estimators ∈ [150, 250]`; `max_depth ∈ [6, 10, 14]`; `min_samples_leaf ∈ [2, 6]`; `class_weight ∈ ['balanced', 'balanced_subsample']` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |

Los modelos ajustados sobre `X_train` quedaron guardados en `models/` para su evaluación definitiva sobre el conjunto de prueba reservado (`X_test`) en la Fase 5 *(ver gráfico comparativo CV en Cuaderno 3, celda 7)*.

### 4.6 Revisión de fuga de información *(Cuaderno 3, celda 8)*
- **¿Alguna variable contiene información que no estaría disponible al momento de tomar la decisión?** **No.** Todas las variables describen el comportamiento observable durante la navegación y atributos de la sesión previos al cierre. En particular, `PageValues` corresponde al valor histórico promedio de Google Analytics asignado a las páginas visitadas antes de transacciones previas (Sakar et al., 2019), por lo que existe antes del resultado de la sesión actual. Adicionalmente, en *Cuaderno 3, celda 8* se realizó una prueba de sensibilidad en CV excluyendo `PageValues` (obteniendo `Recall = [COMPLETAR]` y `F1 = [COMPLETAR]` sin ella vs. `[COMPLETAR]` / `[COMPLETAR]` con ella) para transparentar su peso predictivo.
- **¿El escalado, la imputación y la selección de variables se ajustaron solo con los datos de entrenamiento?** **Sí.** Todo el preprocesamiento (`log1p`, `StandardScaler` y `OneHotEncoder(handle_unknown="ignore")`) está encapsulado en `sklearn.pipeline.Pipeline`, por lo que se ajusta exclusivamente en cada *fold* de entrenamiento dentro de `GridSearchCV` y sobre `X_train`, sin tocar `X_test`. No hubo imputación porque el conjunto tiene 0,00 % de faltantes.
- **¿Hay registros duplicados o casi duplicados entre entrenamiento y prueba?** **No existen duplicados exactos (`0` filas idénticas entre `X_train` y `X_test`)**, gracias a la deduplicación previa al *split* 70/30. En la auditoría de casi-duplicados por vecinos más cercanos (*Cuaderno 3, celda 8*) se detectaron **`[COMPLETAR]` perfiles numéricos idénticos (`[COMPLETAR] %` de prueba)**, correspondientes a sesiones breves de rebote con contadores en cero que difieren en mes, región, navegador o canal de tráfico y no representan usuarios repetidos.
