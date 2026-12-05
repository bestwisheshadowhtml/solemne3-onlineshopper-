# Anexos del Informe — Solemne III (Grupo 10)

> Según las instrucciones del enunciado (pág. 7–8), las preguntas CRISP-DM (`1.1`, `2.1`, `3.1` y `4.1`), la consulta a la IA (`8.1`) y la tabla de contribuciones pueden presentarse en **anexos** y **no descuentan espacio del límite máximo de 5 páginas** del informe principal.

---

## Anexo A — Preguntas de la Guía CRISP-DM 1.0

### Requisito 1.1 — Fase *Business Understanding* (3 preguntas, máx. 3 líneas por respuesta)

1. **Tarea CRISP-DM 1.0:** *Determine Business Objectives* (Determinar objetivos de negocio)  
   **Pregunta:** *¿Cuál es el objetivo comercial principal que el negocio busca resolver con este proyecto?*  
   **Respuesta:** El negocio de comercio electrónico busca incrementar la tasa de conversión y la eficiencia del presupuesto de marketing digital. Para ello, requiere identificar oportunamente las sesiones de navegación con alta intención de compra y focalizar incentivos comerciales en ellas.

2. **Tarea CRISP-DM 1.0:** *Assess Situation* (Evaluar la situación)  
   **Pregunta:** *¿Qué recursos, restricciones operativas y riesgos de negocio deben considerarse antes de iniciar el análisis?*  
   **Respuesta:** Se dispone de registros históricos anuales de sesiones web (Google Analytics, repositorio UCI) y herramientas en Python para desplegar un dashboard sin costo de infraestructura. El principal riesgo comercial es emitir demasiadas falsas alarmas que desperdicien presupuesto promocional o entrenar un modelo con fuga de información no aplicable en producción.

3. **Tarea CRISP-DM 1.0:** *Determine Data Mining Goals* (Determinar objetivos de minería de datos)  
   **Pregunta:** *¿Cómo se traduce el objetivo de negocio en un problema técnico de ciencia de datos y un criterio medible de éxito?*  
   **Respuesta:** Se formula como un problema de clasificación binaria supervisada para predecir la variable `Revenue` (`True`/`False`). El éxito técnico se define antes de modelar mediante un Recall ≥ 0,70 y un F1-score ≥ 0,60 en la clase positiva, equilibrando captura de compradores y control de falsos positivos.

---

### Requisito 2.1 — Fase *Data Understanding* (3 preguntas, máx. 3 líneas por respuesta)

1. **Tarea CRISP-DM 1.0:** *Collect Initial Data* (Recopilar datos iniciales)  
   **Pregunta:** *¿De dónde provienen los datos, qué representa cada registro y cubren adecuadamente el fenómeno de estudio?*  
   **Respuesta:** Los datos provienen del repositorio UCI (ID #468, Sakar & Kastro, 2018) y corresponden a 12.330 sesiones reales de usuarios únicos durante un año en un e-commerce. No obstante, faltan los meses de enero y abril, lo cual restringe el análisis de estacionalidad completa.

2. **Tarea CRISP-DM 1.0:** *Explore Data* (Explorar los datos)  
   **Pregunta:** *¿Qué patrones, distribuciones y relaciones iniciales se observan entre las variables y la variable objetivo `Revenue`?*  
   **Respuesta:** La variable objetivo está desbalanceada (84,53 % sin compra vs. 15,47 % con compra) y las variables numéricas exhiben fuerte asimetría derecha. Se observa que `PageValues > 0` eleva la conversión de 3,85 % a 56,34 %, y que noviembre (25,35 %) y visitantes nuevos (24,91 %) convierten muy por encima del promedio.

3. **Tarea CRISP-DM 1.0:** *Verify Data Quality* (Verificar la calidad de los datos)  
   **Pregunta:** *¿Existen valores faltantes, registros duplicados, atípicos o inconsistencias que afecten el análisis?*  
   **Respuesta:** No existen valores faltantes (0,00 %), pero sí 125 registros duplicados exactos (1,01 %, todos sin compra) y 717 sesiones con páginas de producto vistas y duración cero. Además, el método IQR marca 22,14 % de `PageValues` como atípicos por la alta presencia de ceros, por lo que no deben eliminarse mecánicamente.

---

### Requisito 3.1 — Fase *Data Preparation* (3 preguntas, máx. 3 líneas por respuesta)

1. **Tarea CRISP-DM 1.0:** *Clean Data* (Limpiar los datos)  
   **Pregunta:** *¿Qué anomalías detectadas en la exploración deben corregirse y cuáles deben preservarse para no perder señal?*  
   **Respuesta:** Se eliminan los duplicados exactos dentro de la muestra del 80 % antes de particionar en entrenamiento/prueba para evitar fuga de información. En cambio, se conservan los atípicos IQR de `PageValues` y duraciones —aplicando `log1p`— porque concentran alrededor del 80 % de las compras reales.

2. **Tarea CRISP-DM 1.0:** *Construct Data* (Construir datos / ingeniería de características)  
   **Pregunta:** *¿Qué atributos derivados pueden sintetizar mejor el comportamiento de navegación sin introducir fuga de información?*  
   **Respuesta:** Con apoyo de IA se construyen tres variables calculables por sesión individual: `Total_Pages` (profundidad total), `Avg_Time_Per_Product_Page` (dedicación por página de producto) y `Engagement_Ratio` (retención combinada de rebote y salida). Su aporte se evalúa mediante validación cruzada únicamente en entrenamiento.

3. **Tarea CRISP-DM 1.0:** *Format Data* (Formatear los datos)  
   **Pregunta:** *¿Qué transformaciones de escala, codificación y dimensionalidad requieren los algoritmos de clasificación sin comprometer la validación?*  
   **Respuesta:** Se convierten `Revenue` y `Weekend` a `0/1`, se codifican las 6 variables categóricas nominales con `OneHotEncoder(handle_unknown='ignore')` y se escalan las numéricas con `log1p` + `StandardScaler` mediante un `Pipeline` ajustado solo en entrenamiento. Tras analizar PCA (≥ 80 % varianza), se opta por conservar variables originales para preservar interpretabilidad.

---

### Requisito 4.1 — Fase *Modeling* (3 preguntas, máx. 3 líneas por respuesta)

1. **Tarea CRISP-DM 1.0:** *Select Modeling Techniques* (Seleccionar técnicas de modelado)  
   **Pregunta:** *¿Qué algoritmos de clasificación son adecuados para datos tabulares mixtos con desbalanceo de clases y necesidad de interpretabilidad?*  
   **Respuesta:** Se contrasta una línea base simple (`DecisionTreeClassifier` de profundidad 3) frente a dos modelos alternativos complementarios: `LogisticRegression` (lineal regularizada e interpretable) y `RandomForestClassifier` (ensamble no lineal robusto a interacciones), todos ajustados con pesos balanceados por clase.

2. **Tarea CRISP-DM 1.0:** *Generate Test Design* (Generar diseño de prueba)  
   **Pregunta:** *¿Cómo se valida el desempeño de los modelos garantizando reproducibilidad y ausencia de fuga de información?*  
   **Respuesta:** Se utiliza una partición estratificada `70/30` (`SEMILLA_GRUPO = 10`) manteniendo intacto el 30 % de prueba, mientras el ajuste de hiperparámetros se realiza exclusivamente sobre el 70 % de entrenamiento mediante validación cruzada estratificada (`k = 5`) y `Pipeline` para encapsular todo el preprocesamiento.

3. **Tarea CRISP-DM 1.0:** *Build Model* (Construir el modelo)  
   **Pregunta:** *¿Qué hiperparámetros críticos deben explorarse para equilibrar la detección de compradores (Recall) y el control de falsas alarmas (F1-score)?*  
   **Respuesta:** Se exploran mediante `GridSearchCV` la regularización `C` y pesos de clase en Regresión Logística, y `n_estimators`, `max_depth`, `min_samples_leaf` y `class_weight` en Random Forest, optimizando el F1-score de la clase positiva sin sobreajustar el conjunto de entrenamiento.

---

## Anexo B — Declaración de Uso de IA

### B.1 Uso de IA en Ingeniería de Características (Requisito 3.4) y Programación
- **Herramienta utilizada:** Antigravity / Gemini (asistente de IA).
- **Fecha:** `[Actualizar con la fecha de ejecución/revisión del grupo]`
- **Propósito declarado:** Apoyo en la estructuración de código reproducible (`notebooks/01` a `04`), prevención de fuga de información mediante `Pipeline` de `scikit-learn` y propuesta de 3 variables derivadas para el requisito `3.4` (`Total_Pages`, `Avg_Time_Per_Product_Page` y `Engagement_Ratio`).
- **Validación del grupo:** Todas las variables propuestas fueron implementadas, verificadas en ausencia de nulos/infinitos y contrastadas cuantitativamente mediante validación cruzada estratificada (`k = 5`) exclusivamente sobre el conjunto de entrenamiento (*Cuaderno 2, celda 8*).

### B.2 Revisión Crítica con IA (Requisitos 8.1 y 8.2)
- **Herramienta utilizada:** Antigravity / Gemini (asistente de IA).
- **Fecha de consulta:** 05-12-2026 *(actualizar si el grupo realiza una consulta final adicional tras ejecutar Cuaderno 4)*.
- **Consulta completa realizada a la IA:**
  > *"Actúa como revisor técnico crítico de un proyecto académico de ciencia de datos bajo CRISP-DM 1.0 sobre el conjunto 'Online Shoppers Purchasing Intention' (UCI #468, 12.330 sesiones, 15,47 % compras, muestra estratificada 80 % con semilla 10). Objetivo: predecir si una sesión finaliza en compra (`Revenue`) para que el Jefe de Marketing Digital priorice incentivos de conversión (criterio previo: Recall ≥ 0,70 y F1 ≥ 0,60). Preprocesamiento: eliminación de duplicados exactos previa a split 70/30, 3 variables derivadas (`Total_Pages`, `Avg_Time_Per_Product_Page`, `Engagement_Ratio`), `log1p` + `StandardScaler` + `OneHotEncoder` en `Pipeline` (sin eliminar outliers IQR y sin usar PCA en el modelo final). Modelos: línea base Árbol prof=3 vs. Regresión Logística y Random Forest optimizados en CV 5-fold solo en train, desplegados en Streamlit + Plotly. Evalúa el proyecto en exactamente 3 párrafos: (1) coherencia metodológica, (2) utilidad práctica para la decisión y (3) errores, riesgos técnicos o sesgos potenciales."*

- **Respuesta completa de la IA (3 párrafos: Coherencia, Utilidad y Errores):**

  **Párrafo 1 — Coherencia metodológica:** El proyecto mantiene una alineación sólida entre la pregunta analítica de clasificación binaria, el desbalanceo del conjunto de datos y la elección de métricas sensibles a la clase minoritaria (Recall, F1-score y PR-AUC) junto con un muestreo estratificado al 80 % y una partición 70/30 reproducible con semilla fija igual al número de grupo. No obstante, en la versión inicial del informe se filtraban datos propios del análisis exploratorio (como el porcentaje exacto de compras, la ausencia de nulos y los códigos anonimizados) dentro de las respuestas de *Business Understanding* (`1.1` y `1.5`), lo que desdibuja la separación estricta entre fases de CRISP-DM; corregir ese detalle y mantener el `Pipeline` ajustado exclusivamente sobre entrenamiento asegura la consistencia metodológica de principio a fin.

  **Párrafo 2 — Utilidad práctica para la decisión:** Vincular la predicción de `Revenue` con la priorización de incentivos promocionales y remarketing por parte del Jefe de Marketing Digital resulta pertinente y accionable, especialmente cuando el dashboard permite ajustar el umbral de probabilidad y simular sesiones nuevas. Sin embargo, la utilidad comercial real queda acotada porque el conjunto de datos no contiene el monto del carrito ni el margen por transacción, lo cual impide estimar el retorno financiero exacto de cada falso positivo; además, dirigir descuentos a sesiones que ya tienen una probabilidad extremadamente alta de compra (> 90 %) podría canibalizar margen sin generar ventas incrementales, por lo que antes de implementar en producción es indispensable un piloto A/B que mida *uplift* real.

  **Párrafo 3 — Errores y riesgos técnicos:** Se advierten tres riesgos críticos que deben controlarse con evidencia cuantitativa: primero, una dependencia muy elevada en la variable `PageValues`, por lo que conviene verificar mediante análisis de sensibilidad que no enmascare fuga de información y reconocer su pérdida de rendimiento en páginas sin historial; segundo, la presencia de 125 registros duplicados exactos que, de no eliminarse antes del *split* entrenamiento/prueba, introducirían fuga de información optimista en la evaluación; y tercero, el riesgo de aplicar reglas genéricas de limpieza como la eliminación automática de atípicos por IQR, que en variables altamente concentradas en cero podría descartar precisamente las sesiones con compra real en vez de corregir ruido.

---

## Anexo C — Declaración de Contribuciones del Grupo (Grupo 10)

| Integrante | Rol / Tareas realizadas | Evidencia (Cuaderno / Commits / Sección) |
|---|---|---|
| `[Integrante 1]` | Estructura repositorio GitHub, comprensión del problema (`1.1`–`1.5`), Cuaderno 1 (`2.2`–`2.7`) y Cuaderno 2 (`3.2`–`3.6`). | Commits iniciales, `01_comprension_datos.ipynb`, `02_preparacion_datos.ipynb` |
| `[Integrante 2]` | Revisión crítica de CRISP-DM (`1.1`, `1.5`), verificación de cuadernos en Colab y redacción del informe. | Revisión Grupo 10 |
| `[Integrante 3]` | Modelado (`4.1`–`4.6`) y Evaluación técnica (`5.1`–`5.3`). | `03_modelado.ipynb`, `04_evaluacion_tecnica.ipynb` |
| `[Integrante 4]` | `[Asignar tareas Fase 6–8: Evaluación de problema, aplicación y revisión IA]` | Informe secciones 6–8 |
| `[Integrante 5]` | `[Asignar tareas Fase 9: Dashboard Streamlit/Plotly y despliegue público]` | `app/app.py` |
