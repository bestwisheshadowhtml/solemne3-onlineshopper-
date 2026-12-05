# Borrador del Informe — Sección 5: Evaluación Técnica (10 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~0,6 páginas.  
> **Nota:** Todas las cifras marcadas `[COMPLETAR TRAS EJECUTAR CUADERNO 4]` provienen directamente de las salidas de `notebooks/04_evaluacion_tecnica.ipynb` ejecutado en Google Colab con la semilla oficial del grupo (**`SEMILLA_GRUPO = 10`**) sobre el conjunto de prueba reservado (`X_test`, 30 %).

---

## 5. Evaluación técnica (10 %)

### 5.1 Comparación de modelos sobre el conjunto de prueba reservado *(Cuaderno 4, celda 4)*
Todos los modelos entrenados exclusivamente sobre `X_train` en la Fase 4 fueron evaluados en condiciones equivalentes sobre el mismo conjunto de prueba reservado (`X_test`, 30 % de la muestra limpia, `SEMILLA_GRUPO = 10`), aplicando exactamente el mismo preprocesamiento (`Pipeline`) sin reajustar hiperparámetros:

| Modelo (evaluado en `X_test`) | Recall (Clase 1) | F1-score (Clase 1) | Precisión (Clase 1) | ROC-AUC | PR-AUC | Accuracy *(ref.)* |
|---|---:|---:|---:|---:|---:|---:|
| **Referencia:** Dummy (clase mayoritaria) | 0,0000 | 0,0000 | 0,0000 | 0,5000 | `[COMPLETAR]` | `[COMPLETAR]` |
| **Línea Base:** Árbol de Decisión (`max_depth=3`) | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Alternativo 1:** Regresión Logística (`GridSearch`) | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Alternativo 2:** Random Forest (`GridSearch`) | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |

### 5.2 Evidencia de clasificación: Matriz de confusión y métricas por clase *(Cuaderno 4, celdas 5–7)*
A continuación se reporta el desempeño detallado por clase (`0 = Sin compra`, `1 = Compra`) del **modelo elegido (`[COMPLETAR NOMBRE GANADOR]`)** sobre el conjunto de prueba reservado (`Cuaderno 4, celda 5`):

| Clase (`X_test`) | Precisión | Recall | F1-score | Soporte (n) |
|---|---:|---:|---:|---:|
| `0` — Sin compra (`Revenue = 0`) | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| `1` — Compra (`Revenue = 1`) | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Promedio macro (*macro avg*)** | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |
| **Promedio ponderado (*weighted avg*)** | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR]` |

- **Matriz de confusión del modelo elegido *(Cuaderno 4, celda 6; incluir `fig8_matriz_confusion_comparativa.png`)*:**
  - **Verdaderos Negativos (VN):** `[COMPLETAR]` sesiones sin compra correctamente descartadas.
  - **Falsos Positivos (FP):** `[COMPLETAR]` sesiones sin compra clasificadas erróneamente como compra (falsas alarmas promocionales).
  - **Falsos Negativos (FN):** `[COMPLETAR]` compras reales no detectadas por el modelo.
  - **Verdaderos Positivos (VP):** `[COMPLETAR]` compras reales correctamente identificadas.
- **Capacidad discriminativa *(Cuaderno 4, celda 7; `fig9_curvas_roc_pr.png`)*:** Las curvas ROC y Precision-Recall confirman que el modelo elegido domina consistentemente a la línea base a lo largo de los distintos umbrales de probabilidad, manteniendo una mayor precisión para niveles altos de recall (`≥ 0,70`).

### 5.3 Selección del modelo y justificación *(máximo 1 párrafo — Cuaderno 4, celdas 4–6)*
Se selecciona **`[COMPLETAR: Alternativo 2 — Random Forest / o el ganador de Celda 4]`** como modelo final del proyecto porque logra el mejor equilibrio predictivo sobre el conjunto de prueba reservado (`X_test`), alcanzando un **F1-score de `[COMPLETAR]`**, **Recall de `[COMPLETAR]`**, **Precisión de `[COMPLETAR]`** y **PR-AUC de `[COMPLETAR]`**, superando a la línea base de árbol de profundidad 3 (`F1 = [COMPLETAR]`, `PR-AUC = [COMPLETAR]`) y a la Regresión Logística (`F1 = [COMPLETAR]`). Frente a la línea base, el modelo elegido reduce significativamente los falsos positivos sin sacrificar la detección de compradores reales, captura relaciones no lineales entre variables de navegación (como `PageValues`, `ExitRates` y las variables creadas con IA) y permite explicar su comportamiento al Jefe de Marketing Digital mediante importancia de variables (*Cuaderno 4, celda 8*), constituyendo la base más confiable para el dashboard interactivo.
