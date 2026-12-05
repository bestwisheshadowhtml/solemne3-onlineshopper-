# Borrador del Informe — Sección 5: Evaluación Técnica (10 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~0,6 páginas.  
> **Todas las cifras verificadas directamente de `notebooks/04_evaluacion_tecnica.ipynb` sobre `X_test` (`n = 2.933`, `SEMILLA_GRUPO = 10`).**

---

## 5. Evaluación técnica (10 %)

### 5.1 Comparación de modelos sobre el conjunto de prueba reservado *(Cuaderno 4, celda 4)*
Los modelos entrenados exclusivamente sobre `X_train` en la Fase 4 fueron evaluados en condiciones equivalentes sobre el mismo conjunto de prueba reservado (`X_test`, 30 % = `2.933` sesiones, `458` compras reales = `15,62 %`, `SEMILLA_GRUPO = 10`), sin reajustar hiperparámetros:

| Modelo (evaluado en `X_test`) | Recall (Clase 1) | F1-score (Clase 1) | Precisión (Clase 1) | ROC-AUC | PR-AUC | Accuracy *(ref.)* |
|---|---:|---:|---:|---:|---:|---:|
| **Referencia:** Dummy (clase mayoritaria) | 0,0000 | 0,0000 | 0,0000 | 0,5000 | 0,1562 | 0,8438 |
| **Línea Base:** Árbol de Decisión (`max_depth=3`) | 0,8843 | 0,6250 | 0,4833 | 0,9134 | 0,6547 | 0,8343 |
| **Alternativo 1: Regresión Logística (`GridSearch`)** | **0,7642** | **0,6776** | **0,6087** | **0,9230** | **0,6873** | **0,8865** |
| **Alternativo 2:** Random Forest (`GridSearch`) | 0,8013 | 0,6619 | 0,5637 | 0,9298 | 0,7369 | 0,8721 |

### 5.2 Evidencia de clasificación: Matriz de confusión y métricas por clase *(Cuaderno 4, celdas 5–7)*
Reporte detallado por clase (`0 = Sin compra`, `1 = Compra`) del **modelo elegido (`Alternativo 1: Regresión Logística`)** sobre el conjunto de prueba reservado (`Cuaderno 4, celda 5`):

| Clase (`X_test`) | Precisión | Recall | F1-score | Soporte (n) |
|---|---:|---:|---:|---:|
| `0` — Sin compra (`Revenue = 0`) | 0,9542 | 0,9091 | 0,9311 | 2.475 |
| `1` — Compra (`Revenue = 1`) | **0,6087** | **0,7642** | **0,6776** | 458 |
| **Promedio macro (*macro avg*)** | 0,7814 | 0,8366 | 0,8044 | 2.933 |
| **Promedio ponderado (*weighted avg*)** | 0,9002 | 0,8865 | 0,8915 | 2.933 |

- **Matriz de confusión del modelo elegido *(Cuaderno 4, celda 6; `fig8_matriz_confusion_comparativa.png`)*:**
  - **Verdaderos Negativos (VN):** **2.250** sesiones sin compra correctamente descartadas (`90,9 %` de la clase 0).
  - **Falsos Positivos (FP):** **225** falsas alarmas promocionales (frente a `433` en la línea base — una reducción de **48 % en falsas alarmas**).
  - **Falsos Negativos (FN):** **108** compras reales no detectadas.
  - **Verdaderos Positivos (VP):** **350** compras reales correctamente detectadas (`76,4 %` de la clase 1).
- **Capacidad discriminativa *(Cuaderno 4, celda 7; `fig9_curvas_roc_pr.png`)*:** Tanto Regresión Logística (`ROC-AUC = 0,9230`, `PR-AUC = 0,6873`) como Random Forest (`ROC-AUC = 0,9298`, `PR-AUC = 0,7369`) superan consistentemente a la línea base (`PR-AUC = 0,6547`) en todo el rango operativo de umbrales.

### 5.3 Selección del modelo y justificación *(máximo 1 párrafo — Cuaderno 4, celdas 4–6)*
Se selecciona **Alternativo 1: Regresión Logística (`C=0,01`, `class_weight={0: 1, 1: 3}`)** como modelo final del proyecto porque alcanza el mayor **F1-score (`0,6776`)** y la mayor **precisión en la clase positiva (`0,6087`)** sobre el conjunto de prueba reservado, cumpliendo holgadamente el criterio previo de éxito (`Recall = 0,7642 ≥ 0,70` y `F1 = 0,6776 ≥ 0,60`) con una alta discriminación global (`ROC-AUC = 0,9230`). En comparación con la línea base de árbol simple (`F1 = 0,6250`, `Precisión = 0,4833`), reduce las falsas alarmas casi a la mitad (de 433 a 225 FP) evitando desperdiciar presupuesto promocional, y frente a Random Forest (`F1 = 0,6619`, `Precisión = 0,5637`) ofrece un mejor equilibrio precisión/recall en el umbral estándar, mayor simplicidad interpretativa y probabilidades bien calibradas para operar en tiempo real dentro del dashboard interactivo.
