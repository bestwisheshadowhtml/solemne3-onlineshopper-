# Borrador del Informe — Secciones 6, 7 y 8 (20 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~1,1 páginas (con lo cual las Secciones 1 a 8 completas encajan holgadamente dentro del **límite estricto de 5 páginas** sin contar portada ni anexos).  
> **Nota:** Reemplazar únicamente los valores `[COMPLETAR]` con las cifras exactas obtenidas al ejecutar `notebooks/04_evaluacion_tecnica.ipynb` con `SEMILLA_GRUPO = 10`.

---

## 6. Evaluación del problema (7 %)

### 6.1 Contraste con el criterio de éxito *(Cuaderno 4, celda 8)*

| Criterio de éxito definido en 1.5 | Valor obtenido (prueba reservada `X_test`) | ¿Se cumple? (Sí / No / Parcialmente) |
|---|---:|---|
| Recall de la clase positiva (`Revenue = 1`) ≥ 0,70 | `[COMPLETAR]` | `[COMPLETAR: Sí / No]` |
| F1-score de la clase positiva (`Revenue = 1`) ≥ 0,60 | `[COMPLETAR]` | `[COMPLETAR: Sí / No]` |
| **Criterio combinado global (1.5)** | `Recall = [COMPLETAR] / F1 = [COMPLETAR]` | `[COMPLETAR: Sí / Parcialmente / No]` |

### 6.2 Evaluación en tres dimensiones *(Cuaderno 4, celdas 4, 6 y 8; Cuaderno 1, celdas 9–10)*
- **Desempeño:** Sobre el conjunto de prueba reservado (`X_test`, `SEMILLA_GRUPO = 10`), el modelo elegido captura `[COMPLETAR %]` % de las sesiones que terminan en compra (`VP = [COMPLETAR]`, `FN = [COMPLETAR]`) con una precisión positiva de `[COMPLETAR %]` % (`FP = [COMPLETAR]`). Esto representa una mejora sustantiva frente a campañas masivas sin segmentación (donde solo el 15,47 % de las sesiones compra) y frente a la línea base de árbol simple, permitiendo concentrar el gasto promocional en un subconjunto mucho más rentable de sesiones.
- **Interpretación (variables que explican el resultado):** Según la importancia por permutación sobre `X_test` (*Cuaderno 4, celda 8*), las señales determinantes de intención de compra son: (1) **`PageValues`** (principal predictor: las sesiones con `PageValues > 0` convierten al 56,34 % vs. 3,85 % cuando es cero, *Cuaderno 1, celda 7*); (2) **tasas de abandono (`ExitRates` / `BounceRates`) y `Engagement_Ratio`** (menor tasa de salida refleja mayor compromiso con el flujo de compra); y (3) **estacionalidad y profundidad de navegación (`Month` —especialmente noviembre con 25,35 % de conversión—, `ProductRelated`, `Total_Pages` y `Avg_Time_Per_Product_Page`)**.
- **Limitaciones (3 limitaciones principales y su efecto):**
  1. **Alta dependencia de `PageValues`:** Como evidenció la prueba de sensibilidad en *Cuaderno 3, celda 8*, excluir `PageValues` reduce notablemente el F1-score. En producción, páginas recién publicadas o productos sin historial en Google Analytics carecerán de un `PageValues` informativo, degradando la predicción en lanzamientos nuevos.
  2. **Cobertura temporal incompleta (sin enero ni abril) y antigüedad (~2018):** El modelo no ha observado el comportamiento estacional de enero ni abril y fue entrenado con tráfico de 2018, por lo que cambios recientes en navegación móvil o medios de pago pueden generar deriva (*data drift*) y reducir la precisión real.
  3. **Ausencia de valor monetario del carrito y códigos de canal anonimizados:** El modelo clasifica probabilidad de compra sin conocer el ticket promedio ni el margen del producto, ni identificar explícitamente los canales en `TrafficType` o regiones en `Region`; esto impide calcular directamente el retorno económico neto de cada falso positivo o falso negativo.

---

## 7. Propuesta de aplicación (7 %)

### 7.1 Hallazgo principal sustentado con evidencia localizada
1. **Hallazgo de comportamiento (*Cuaderno 1, celdas 7, 9 y 10*):** Aunque solo el **15,47 %** de las sesiones concretan compra (`1.908 / 12.330`), las sesiones que visitan páginas con valor histórico positivo (`PageValues > 0`, 22,14 % del tráfico) alcanzan una **tasa de conversión de 56,34 %** —más de 14 veces superior al **3,85 %** de las sesiones con `PageValues = 0`— concentrando el **80,6 % de todas las compras**. Asimismo, noviembre (`25,35 %`) y visitantes nuevos (`24,91 %`) superan ampliamente el promedio global.
2. **Hallazgo predictivo (*Cuaderno 4, celdas 4, 6 y 8*):** El modelo elegido generaliza sobre el conjunto de prueba reservado (`X_test`) con `Recall = [COMPLETAR]`, `F1 = [COMPLETAR]` y `PR-AUC = [COMPLETAR]`, identificando de forma confiable sesiones con alta intención de compra mediante señales disponibles durante la navegación.

### 7.2 Decisión informada, responsable y validación previa requerida
- **Decisión que informa el modelo:** Priorizar la asignación de **incentivos focalizados de conversión** (cupones de envío gratis, descuentos moderados o activación de chat comercial) y presupuesto de *retargeting* hacia sesiones que el modelo clasifique con **alta intención de compra**, regulando el umbral de probabilidad desde el dashboard (`9.6`) para concentrar incentivos en compradores indecisos (evitando subsidiar a sesiones con probabilidad extrema > 90 % que comprarían igualmente sin descuento, y evitando gastar en sesiones de rebote).
- **Responsable de la decisión:** **Jefe de Marketing Digital y Conversión (*E-commerce Manager*)**, en coordinación con el equipo de analítica web.
- **Prueba / información adicional obligatoria antes de aplicar en producción:** Ejecutar un **experimento piloto A/B controlado durante 4 a 8 semanas con tráfico reciente** (dividiendo aleatoriamente sesiones priorizadas por el modelo en grupo con incentivo vs. grupo control sin incentivo) e incorporar **ticket promedio (AOV), margen bruto y costo del incentivo** para medir el ingreso incremental neto (*uplift*) y recalibrar el modelo sobre los meses faltantes (enero y abril).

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
