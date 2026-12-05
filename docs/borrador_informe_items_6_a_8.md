# Borrador del Informe — Secciones 6, 7 y 8 (20 %)

> **Extensión estimada en Word (Calibri 11, interlineado sencillo):** ~1,1 páginas (con lo cual las Secciones 1 a 8 completas encajan holgadamente dentro del **límite estricto de 5 páginas** sin contar portada ni anexos).  
> **Todas las cifras verificadas directamente de `notebooks/04`, `05`, `06` y `07` ejecutados con `SEMILLA_GRUPO = 10`.**

---

## 6. Evaluación del problema (7 %)

### 6.1 Contraste con el criterio de éxito *(Cuaderno 5, celda 3; Cuaderno 4, celda 8)*

| Criterio de éxito definido en 1.5 | Valor obtenido (prueba reservada `X_test`) | Diferencia vs. umbral | ¿Se cumple? (Sí / No / Parcialmente) |
|---|---:|---:|---|
| Recall de la clase positiva (`Revenue = 1`) ≥ 0,70 | **0,7642** | +0,0642 | **Sí** |
| F1-score de la clase positiva (`Revenue = 1`) ≥ 0,60 | **0,6776** | +0,0776 | **Sí** |
| **Criterio combinado global (1.5)** | **`Recall = 0,7642 / F1 = 0,6776`** | — | **Sí** |

### 6.2 Evaluación en tres dimensiones *(Cuaderno 5, celdas 3–6; Cuaderno 4, celda 8)*
- **1. Desempeño operativo y perfiles de error *(Cuaderno 5, celdas 3–4)*:** Sobre el conjunto de prueba reservado (`X_test`, `n = 2.933`, `SEMILLA_GRUPO = 10`), la Regresión Logística alerta solo al **19,60 %** del tráfico (`575` sesiones) logrando una precisión positiva de **60,87 %** —un factor de concentración (*Lift*) de **3,90x** frente a contactar sesiones al azar (`15,62 %`)— y reduce casi a la mitad las falsas alarmas de la línea base (`28,57 %` alertadas, precisión `48,33 %`). El análisis de los 4 cuadrantes (*Cuaderno 5, celda 4*) muestra que el **100,0 % de los Verdaderos Positivos (`VP = 350`)** y el **100,0 % de los Falsos Positivos (`FP = 225`, mediana `PageValues = 14,93`, `49` páginas totales)** corresponden a usuarios con alto interés que navegaron páginas valiosas pero abandonaron antes de pagar, mientras que el **74,1 % de los Falsos Negativos (`FN = 108`)** tenía `PageValues = 0` (sesiones sin historial de valor en páginas).
- **2. Interpretación: variables y perfiles que sustentan el resultado *(Cuaderno 5, celda 5; Cuaderno 4, celda 8)*:** La importancia por permutación sobre `X_test` confirma que la señal está liderada por **`PageValues`** (`0,4813`), seguida por **`Month`** (`0,0086`), **`Administrative_Duration`** (`0,0032`), **`ExitRates`** (`0,0032`), **`BounceRates`** (`0,0027`) y las variables derivadas con IA **`Engagement_Ratio`** (`0,0025`) y **`Avg_Time_Per_Product_Page`** (`0,0020`). Además, la calibración por tramos de probabilidad (*Cuaderno 5, celda 5; `fig11_perfiles_y_tramos_probabilidad.png`*) exhibe un crecimiento monotónico de la conversión real: **2,75 %** (`< 0,30`), **24,82 %** (`0,30–0,60`), **53,70 %** (`0,60–0,85`) y **77,08 %** (`≥ 0,85`), validando el uso de las probabilidades para segmentar acciones comerciales.
- **3. Limitaciones y su efecto cuantificado en los resultados *(Cuaderno 5, celda 6; `fig12_limitaciones_desempeno_segmentos.png`)*:**
  1. **Dependencia crítica de `PageValues` (arranque en frío):** En sesiones con `PageValues > 0` (`n = 678`), el modelo alcanza `Recall = 0,9259` y `F1 = 0,7345`; sin embargo, en sesiones con `PageValues = 0` (`n = 2.255`, que contienen `80` compras reales), **Recall y F1 caen a `0,0000`** (*Cuaderno 5, celda 6*, coherente con la caída de `F1` de `0,6596` a `0,4160` en la prueba sin `PageValues` de *Cuaderno 3, celda 8*). *Efecto:* páginas nuevas o lanzamientos sin historial en Google Analytics no serán detectados por el modelo.
  2. **Variabilidad estacional, ausencia de enero y abril y antigüedad (~2018):** El F1 oscila marcadamente entre meses (*Cuaderno 5, celda 6*): alto en octubre (`0,7797`), mayo (`0,7299`) y marzo (`0,7216`), pero desciende en diciembre (`0,5649`) y agosto (`0,5909`), mientras enero (`Jan`) y abril (`Apr`) no existen en los datos. *Efecto:* no puede garantizarse desempeño estable en los meses ausentes ni en hábitos de compra móvil actuales sin reentrenamiento periódico.
  3. **Brechas por tipo de visitante y ausencia de datos financieros/canales explícitos:** El modelo rinde mejor en `New_Visitor` (`F1 = 0,8302`, `Precisión = 0,8713`) que en `Returning_Visitor` (`F1 = 0,6371`, `Precisión = 0,5511`; *Cuaderno 5, celda 6*), debido a que los visitantes recurrentes navegan más páginas de producto sin concretar compra en cada visita. Además, carecer de valor del carrito, margen y nombres reales de `TrafficType`/`Region` impide calcular directamente el retorno monetario neto de cada FP/FN.

---

## 7. Propuesta de aplicación (7 %)

### 7.1 Hallazgos principales sustentados con evidencia localizada *(Cuaderno 6, celda 3)*

| Hallazgo principal | Evidencia cuantitativa | Ubicación exacta (cuaderno y celda) |
|---|---|---|
| **1. Señal dominante en páginas con valor histórico (`PageValues > 0`)** | Conversión de **56,34 %** cuando `PageValues > 0` frente a **3,85 %** cuando `PageValues = 0` (×14,6 veces mayor), concentrando el **80,6 % de todas las compras** en apenas 22,1 % del tráfico. | `Cuaderno 1, celdas 7 y 10` (Gráfico 3); `Cuaderno 4, celda 8` |
| **2. Estacionalidad y perfil de visitante** | Noviembre alcanza **25,35 %** de conversión vs. febrero **1,63 %** (media global 15,47 %); los visitantes nuevos (`New_Visitor`) convierten **24,91 %** frente a **13,93 %** en recurrentes. | `Cuaderno 1, celdas 7 y 9` (Gráfico 2) |
| **3. Priorización predictiva en prueba reservada (`X_test`)** | Regresión Logística alcanza **Recall = 0,7642**, **F1 = 0,6776** y **Precisión = 0,6087** (**Lift = 3,90x** frente al azar, contactando solo 19,6 % del tráfico), diferenciando 4 tramos claros de conversión real (`2,75 %` a `77,08 %`). | `Cuaderno 4, celdas 4 y 6`; `Cuaderno 5, celdas 3 y 5`; `Cuaderno 6, celdas 3 y 4` |

### 7.2 Decisión informada, responsable y validación previa requerida *(Cuaderno 6, celdas 4 y 5)*
- **Decisión específica que informa el modelo:** Establecer una **política diferenciada de incentivos de conversión y *retargeting* por tramos de probabilidad** (*Cuaderno 6, celda 4; `fig13_politica_decision_tramos.png`*):
  - *Tramo Baja (`< 0,30`, 73,13 % del tráfico, conversión 2,75 %):* no invertir cupones (evita desperdicio en sesiones frías).
  - *Tramo Media (`0,30–0,60`, 9,48 % del tráfico, conversión 24,82 %):* recordatorio de carrito o *retargeting* de bajo costo.
  - *Tramo Alta (`0,60–0,85`, 9,21 % del tráfico, conversión 53,70 %, 31,66 % de las compras):* **foco principal de incentivos focalizados** (envío gratis, cupón acotado o asistencia en chat) para destrabar compradores indecisos.
  - *Tramo Muy Alta (`≥ 0,85`, 8,18 % del tráfico, conversión 77,08 %, 40,39 % de las compras):* **evitar descuentos innecesarios** (anti-canibalización de margen) y asegurar un *checkout* sin fricción.
- **Responsable de la decisión:** **Jefe de Marketing Digital y Conversión (*E-commerce Manager*)**, en coordinación con el equipo de analítica web (coherente con `1.3`).
- **Prueba e información adicional obligatoria antes de aplicar:**
  1. **Piloto A/B controlado (4 a 8 semanas con tráfico reciente):** aleatorizar sesiones del tramo objetivo (`0,30–0,85`, conversión base `39,1 %`) en grupo con incentivo guiado por el modelo vs. grupo control sin incentivo; según el dimensionamiento de *Cuaderno 6, celda 5* (α = 0,05, potencia = 80 %), se requieren **1.523 sesiones por grupo (`3.046` totales)** para detectar un *uplift* de +5 pp (o `8.398` totales para +3 pp).
  2. **Información financiera y cobertura anual faltante:** incorporar **ticket promedio (AOV), margen bruto y costo del cupón** para comprobar retorno neto positivo (`uplift × AOV × margen > costo de incentivos`), y revalidar con datos recientes incluyendo **enero y abril** (ausentes en UCI 2018) monitoreando *data drift*.

---

## 8. Revisión crítica con IA (6 %)

### 8.1 y 8.2 Registro y evaluación en 3 párrafos *(Cuaderno 7, celda 1; Anexo B.2)*
La documentación completa de la herramienta (`Antigravity / Gemini`), fecha (`05-12-2026`), consulta textual completa enviada a la IA y su respuesta estructurada en **3 párrafos (Coherencia, Utilidad y Errores)** se presenta en el **Anexo B.2** (`docs/anexos_crisp_dm.md`) y en *Cuaderno 7, celda 1*, sin descontar del límite de 5 páginas según el enunciado.

### 8.3 Contraste crítico de observaciones de la IA con evidencia de los datos *(Cuaderno 7, celdas 3–4; `fig14_evidencia_revision_ia.png`)*

| # | Observación crítica de la IA | Decisión del grupo | Evidencia de los datos que sustenta la decisión | Cambio realizado |
|---|---|---|---|---|
| 1 | **Mezcla de hallazgos de Fase 2 en la Fase 1 (`1.1` y `1.5`):** En el borrador inicial se citaba el 15,47 % de compras, "sin nulos" y "códigos anonimizados" dentro de *Business Understanding*, antes de explorar los datos. | **Aceptada** | Verificación en *Cuaderno 1, celdas 5 y 7* y *Cuaderno 7, celda 3*: dichas métricas (15,47 % compras, 0 nulos) surgen formalmente en Fase 2. | Se reescribieron la pregunta 2 de `1.1` y la justificación de `1.5` en términos estrictamente de negocio; el 15,47 % aparece recién a partir del Ítem 2. |
| 2 | **PROBLEMA GRAVE — Fuga por duplicados exactos entre entrenamiento y prueba:** Mantener duplicados antes del *split* 70/30 filtra sesiones idénticas entre `X_train` y `X_test`. | **Aceptada (corregido)** | En *Cuaderno 7, celda 3* se comprobó que sin deduplicar antes del *split* (`88` duplicados en muestra 80 %) se filtraban **29 filas de prueba idénticas a entrenamiento (`24` perfiles únicos)**. Tras la corrección, el traslape bajó a **0 filas**. | Se aplicó `drop_duplicates()` antes del *split* 70/30 (*Cuaderno 2, celda 3*) y auditoría explícita en *Cuaderno 3, celda 8* y *Cuaderno 7, celdas 3–4*. |
| 3 | **Dependencia extrema de `PageValues` y degradación en sesiones sin historial (`PageValues = 0`):** La IA advirtió la caída total de detección cuando una página no tiene valor histórico. | **Corregida / verificada** | Sakar et al. (2019) descarta fuga futura; en *Cuaderno 3, celda 8* quitarla bajó el F1 CV de `0,6596` a `0,4160`, y en *Cuaderno 5, celda 6* / *Cuaderno 7, celda 3* el F1 en `PageValues = 0` (`80` compras) fue `0,0000` (vs. `0,7345` en `PageValues > 0`). | Se añadió la prueba de sensibilidad (*Cuaderno 3, celda 8*), el análisis por subgrupo (*Cuaderno 5, celda 6*) y la advertencia explícita como limitación crítica en `6.2` y el Dashboard. |
| 4 | **Sugerencia genérica de eliminar atípicos IQR:** Una regla estándar sugería descartar observaciones fuera de `Q3 + 1,5·IQR` para limpiar la asimetría numérica. | **Rechazada** | En *Cuaderno 2, celda 9* y *Cuaderno 7, celda 3* se verificó que `Q1 = Q3 = 0` en `PageValues`, por lo que eliminar atípicos IQR borraría `1.506` registros que concentran **844 de 1.068 compras (`79,03 %`)** en entrenamiento. | Se rechazó la eliminación de atípicos; se conservaron todos los registros válidos aplicando `log1p` + `StandardScaler` dentro del `Pipeline` (*Cuaderno 2, celda 6*). |
