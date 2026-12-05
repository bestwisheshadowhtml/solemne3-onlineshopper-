# Borrador del Informe — Secciones 6, 7 y 8 (20 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~1,1 páginas (con lo cual las Secciones 1 a 8 completas encajan holgadamente dentro del **límite estricto de 5 páginas** sin contar portada ni anexos).  
> **Nota:** Reemplazar únicamente los valores `[COMPLETAR]` con las cifras exactas obtenidas al ejecutar `notebooks/04_evaluacion_tecnica.ipynb`, `05_evaluacion_problema.ipynb` y `06_propuesta_aplicacion.ipynb` con `SEMILLA_GRUPO = 10`.

---

## 6. Evaluación del problema (7 %)

### 6.1 Contraste con el criterio de éxito *(Cuaderno 5, celda 3; Cuaderno 4, celda 8)*

| Criterio de éxito definido en 1.5 | Valor obtenido (prueba reservada `X_test`) | Diferencia vs. umbral | ¿Se cumple? (Sí / No / Parcialmente) |
|---|---:|---:|---|
| Recall de la clase positiva (`Revenue = 1`) ≥ 0,70 | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR: Sí / No]` |
| F1-score de la clase positiva (`Revenue = 1`) ≥ 0,60 | `[COMPLETAR]` | `[COMPLETAR]` | `[COMPLETAR: Sí / No]` |
| **Criterio combinado global (1.5)** | `Recall = [COMPLETAR] / F1 = [COMPLETAR]` | — | `[COMPLETAR: Sí / Parcialmente / No]` |

### 6.2 Evaluación en tres dimensiones *(Cuaderno 5, celdas 3–6; Cuaderno 4, celda 8)*
- **1. Desempeño operativo y perfiles de error *(Cuaderno 5, celdas 3–4)*:** Sobre el conjunto de prueba reservado (`X_test`, `SEMILLA_GRUPO = 10`), el modelo elegido alerta solo al **`[COMPLETAR %]` %** del tráfico logrando una precisión positiva de **`[COMPLETAR %]` %** —un factor de concentración (*Lift*) de **`[COMPLETAR]x`** frente a contactar sesiones al azar (15,47 %)— y supera a la línea base de árbol simple en equilibrio Recall/F1. El análisis de los 4 cuadrantes de la matriz de confusión (*Cuaderno 5, celda 4*) muestra que los **Falsos Positivos (FP)** presentan perfiles con alta interacción (`PageValues > 0` en `[COMPLETAR %]` % de los FP), es decir, usuarios con interés genuino que abandonaron antes de pagar, mientras los **Falsos Negativos (FN)** se concentran en sesiones sin historial previo (`PageValues = 0` en `[COMPLETAR %]` % de los FN).
- **2. Interpretación: variables y perfiles que sustentan el resultado *(Cuaderno 5, celda 5; Cuaderno 4, celda 8)*:** La importancia por permutación sobre `X_test` confirma que la predicción se sustenta principalmente en: (a) **`PageValues`** (las sesiones con `PageValues > 0` convierten al 56,34 % vs. 3,85 % cuando es cero, *Cuaderno 1, celda 7*); (b) **retención de navegación (`ExitRates`, `BounceRates` y `Engagement_Ratio`)**; y (c) **estacionalidad y profundidad de visita (`Month` —especialmente noviembre con 25,35 %—, `ProductRelated`, `Total_Pages` y `Avg_Time_Per_Product_Page`)**. Además, la calibración por tramos de probabilidad (*Cuaderno 5, celda 5; `fig11_perfiles_y_tramos_probabilidad.png`*) verifica que la conversión real aumenta monotónicamente desde el tramo *Bajo* (`< 0,30`) hasta *Muy Alto* (`≥ 0,85`), validando el uso de las probabilidades para segmentar incentivos.
- **3. Limitaciones y su efecto cuantificado en los resultados *(Cuaderno 5, celda 6; `fig12_limitaciones_desempeno_segmentos.png`)*:**
  1. **Fuerte dependencia de `PageValues` (arranque en frío):** En *Cuaderno 5, celda 6* se cuantifica que en sesiones con `PageValues = 0` el Recall cae a `[COMPLETAR]` y el F1 a `[COMPLETAR]` (frente a `[COMPLETAR]` / `[COMPLETAR]` cuando `PageValues > 0`), en línea con la prueba de sensibilidad de *Cuaderno 3, celda 8*. *Efecto:* páginas nuevas o lanzamientos sin historial en Google Analytics perderán capacidad predictiva.
  2. **Variabilidad estacional, ausencia de enero y abril y antigüedad (~2018):** El desempeño fluctúa entre meses (*Cuaderno 5, celda 6*) —siendo especialmente inestable en meses de bajo volumen como febrero— y carece por completo de datos de enero (`Jan`) y abril (`Apr`). *Efecto:* no puede garantizarse desempeño estable en esos meses ni ante cambios actuales de tráfico móvil sin recalibrar con datos recientes.
  3. **Ausencia de valor monetario/margen, códigos anonimizados y brechas por visitante:** Sin monto de carrito ni margen no se puede ponderar el costo real de cada FP/FN, y los IDs anónimos (`TrafficType`, `Region`, `Browser`, `OperatingSystems`) impiden traducir reglas por canal específico; además, *Cuaderno 5, celda 6* verifica diferencias de precisión/recall entre `Returning_Visitor`, `New_Visitor` y `Other`.

---

## 7. Propuesta de aplicación (7 %)

### 7.1 Hallazgos principales sustentados con evidencia localizada *(Cuaderno 6, celda 3)*

| Hallazgo principal | Evidencia cuantitativa | Ubicación exacta (cuaderno y celda) |
|---|---|---|
| **1. Señal dominante en páginas con valor histórico (`PageValues > 0`)** | Conversión de **56,34 %** cuando `PageValues > 0` frente a **3,85 %** cuando `PageValues = 0` (×14,6 veces mayor), concentrando el **80,6 % de todas las compras** en apenas 22,1 % del tráfico. | `Cuaderno 1, celdas 7 y 10` (Gráfico 3); `Cuaderno 4, celda 8` |
| **2. Estacionalidad y perfil de visitante** | Noviembre alcanza **25,35 %** de conversión vs. febrero **1,63 %** (media global 15,47 %); los visitantes nuevos (`New_Visitor`) convierten **24,91 %** frente a **13,93 %** en recurrentes. | `Cuaderno 1, celdas 7 y 9` (Gráfico 2) |
| **3. Concentración predictiva en prueba reservada (`X_test`)** | El modelo elegido alcanza `Recall = [COMPLETAR]`, `F1 = [COMPLETAR]` y `Precisión = [COMPLETAR]` (`Lift = [COMPLETAR]x` respecto al azar), separando claramente 4 tramos de intención de compra (`< 0,30`, `0,30–0,60`, `0,60–0,85`, `≥ 0,85`). | `Cuaderno 4, celdas 4 y 6`; `Cuaderno 5, celdas 3 y 5`; `Cuaderno 6, celdas 3 y 4` |

### 7.2 Decisión informada, responsable y validación previa requerida *(Cuaderno 6, celdas 4 y 5)*
- **Decisión específica que informa el modelo:** Establecer una **política diferenciada de incentivos de conversión y *retargeting* por tramos de probabilidad** (*Cuaderno 6, celda 4; `fig13_politica_decision_tramos.png`*):
  - *Tramo Baja (`< 0,30`):* no emitir cupones (evita desperdicio en sesiones de rebote).
  - *Tramo Media (`0,30–0,60`):* activar recordatorios de bajo costo o *retargeting* liviano.
  - *Tramo Alta (`0,60–0,85`, foco principal):* ofrecer incentivos focalizados (envío gratis, descuento acotado o asistencia en chat) para destrabar compras indecisas.
  - *Tramo Muy Alta (`≥ 0,85`):* **evitar descuentos innecesarios** (anti-canibalización de margen) y priorizar un *checkout* sin fricción, dado que ya poseen alta probabilidad de comprar sin incentivo.
- **Responsable de la decisión:** **Jefe de Marketing Digital y Conversión (*E-commerce Manager*)**, en coordinación con el equipo de analítica web (coherente con `1.3`).
- **Prueba e información adicional obligatoria antes de aplicar:**
  1. **Piloto A/B controlado (4 a 8 semanas con tráfico reciente):** dividir aleatoriamente sesiones del tramo objetivo (`0,30–0,85`) en grupo con incentivo guiado por el modelo vs. grupo control sin incentivo, dimensionando el tamaño muestral mínimo para detectar un *uplift* de +3 a +5 puntos porcentuales (*Cuaderno 6, celda 5*).
  2. **Información financiera y cobertura temporal faltante:** incorporar **ticket promedio (AOV), margen bruto y costo del cupón** para comprobar que el ingreso incremental supera el costo promocional, y revalidar el modelo con datos recientes que incluyan **enero y abril** (ausentes en el dataset 2018) monitoreando deriva de datos (*data drift*).

---

## 8. Revisión crítica con IA (6 %)

### 8.1 y 8.2 Registro y evaluación en 3 párrafos
La documentación completa de la herramienta, fecha, consulta textual enviada a la IA y su respuesta estructurada en **3 párrafos (Coherencia, Utilidad y Errores)** se presenta en el **Anexo B.2** (`docs/anexos_crisp_dm.md`), sin descontar del límite de 5 páginas según el enunciado.

### 8.3 Contraste crítico de observaciones de la IA con evidencia de los datos

| # | Observación crítica de la IA | Decisión del grupo | Evidencia de los datos que sustenta la decisión | Cambio realizado |
|---|---|---|---|---|
| 1 | **Mezcla de hallazgos de Fase 2 en la Fase 1 (`1.1` y `1.5`):** En el borrador inicial se citaba el 15,47 % de compras, "sin nulos" y "códigos anonimizados" dentro de *Business Understanding*, antes de explorar los datos. | **Aceptada** | Revisión metodológica contra CRISP-DM 1.0 y verificación en *Cuaderno 1, celdas 5 y 7*, donde dichos valores se calculan formalmente en Fase 2. | Se reescribieron la pregunta 2 de `1.1` y la justificación de `1.5` en términos estrictamente de negocio, dejando el 15,47 % exclusivamente a partir del Ítem 2. |
| 2 | **Riesgo de sobredependencia / posible fuga en `PageValues`:** La IA advirtió que `PageValues` concentra gran parte del poder predictivo y recomendó auditar si introducía fuga de información o ocultaba el aporte de otras variables. | **Corregida / verificada** | Documentación de Sakar et al. (2019) confirma que `PageValues` es un promedio histórico previo disponible durante la sesión; en *Cuaderno 3, celda 8* se corrió una prueba de sensibilidad en CV sin `PageValues` y se verificó su peso real. | Se incorporó la prueba de sensibilidad explícita en `Cuaderno 3, celda 8` y se documentó la dependencia de `PageValues` como limitación principal en `6.2`. |
| 3 | **Sugerencia genérica de eliminar atípicos IQR:** Una recomendación estándar sugería eliminar observaciones fuera de `Q3 + 1,5·IQR` para limpiar la asimetría de variables numéricas. | **Rechazada** | En *Cuaderno 1, celda 6* y *Cuaderno 2, celda 9* se comprobó que `Q1 = Q3 = 0` en `PageValues`, por lo que eliminar atípicos IQR borraría el 100 % de `PageValues > 0` (~80 % de todas las compras). | Se rechazó la eliminación de atípicos; se conservaron todos los registros válidos y se aplicó transformación `log1p` + `StandardScaler` dentro del `Pipeline` (*Cuaderno 2, celda 6*). |
| 4 | **Riesgo de fuga por duplicados exactos entre entrenamiento y prueba:** La IA advirtió que mantener los 125 duplicados exactos antes del *split* 70/30 podía provocar filas idénticas repetidas entre `X_train` y `X_test`. | **Aceptada** | En *Cuaderno 1, celda 5* se confirmaron 125 duplicados exactos (100 % con `Revenue = False`). Tras eliminarlos antes del *split*, *Cuaderno 3, celda 8* confirmó **0 duplicados exactos** entre entrenamiento y prueba. | Se incorporó `drop_duplicates()` previo a la partición 70/30 (*Cuaderno 2, celda 3*) y se añadió auditoría de duplicados y casi-duplicados (*Cuaderno 3, celda 8*). |
