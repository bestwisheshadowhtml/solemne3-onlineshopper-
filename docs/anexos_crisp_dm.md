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
   **Respuesta:** Se eliminan los 88 duplicados exactos dentro de la muestra del 80 % antes de particionar en entrenamiento/prueba para evitar fuga de información. En cambio, se conservan los atípicos IQR de `PageValues` y duraciones —aplicando `log1p`— porque concentran el 79,03 % de las compras en entrenamiento.

2. **Tarea CRISP-DM 1.0:** *Construct Data* (Construir datos / ingeniería de características)  
   **Pregunta:** *¿Qué atributos derivados pueden sintetizar mejor el comportamiento de navegación sin introducir fuga de información?*  
   **Respuesta:** Con apoyo de IA se construyen tres variables calculables por sesión individual: `Total_Pages` (profundidad total), `Avg_Time_Per_Product_Page` (dedicación por página de producto) y `Engagement_Ratio` (retención combinada de rebote y salida). Su aporte se valida mediante CV 5-fold únicamente en entrenamiento.

3. **Tarea CRISP-DM 1.0:** *Format Data* (Formatear los datos)  
   **Pregunta:** *¿Qué transformaciones de escala, codificación y dimensionalidad requieren los algoritmos de clasificación sin comprometer la validación?*  
   **Respuesta:** Se convierten `Revenue` y `Weekend` a `0/1`, se codifican las 6 categóricas nominales con `OneHotEncoder(handle_unknown='ignore')` y se escalan las numéricas con `log1p` + `StandardScaler` mediante `Pipeline` ajustado solo en train. Tras analizar PCA (4 componentes = 81,29 %), se conservan variables originales para preservar interpretabilidad.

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
- **Fecha:** 05-12-2026.
- **Propósito declarado:** Apoyo en la estructuración de código reproducible (`notebooks/01` a `07` y `app/app.py`), prevención de fuga de información mediante `Pipeline` de `scikit-learn` y propuesta de 3 variables derivadas para el requisito `3.4` (`Total_Pages`, `Avg_Time_Per_Product_Page` y `Engagement_Ratio`).
- **Validación del grupo:** Todas las variables propuestas fueron ejecutadas y contrastadas cuantitativamente en CV 5-fold solo en entrenamiento (*Cuaderno 2, celda 8*), quedando las 3 en el Top 7 de importancia y mejorando el F1-score en ambos modelos.

### B.2 Revisión Crítica con IA (Requisitos 8.1 y 8.2 — Ver también Cuaderno 7, celda 1)
- **Herramienta utilizada:** Antigravity / Gemini (asistente de IA).
- **Fecha de consulta:** 05-12-2026.
- **Consulta completa realizada a la IA:**
  > *"Actúa como revisor técnico crítico del proyecto Solemne III (Grupo 10, semilla 10) desarrollado bajo CRISP-DM 1.0 sobre 'Online Shoppers Purchasing Intention' (UCI #468, 12.330 sesiones, 15,47 % compras, muestra estratificada 80 % = 9.864 filas). Objetivo: predecir si una sesión finaliza en compra (`Revenue`) para que el Jefe de Marketing Digital priorice incentivos de conversión (criterio previo 1.5: Recall ≥ 0,70 y F1 ≥ 0,60). Preparación: eliminación de 88 duplicados exactos antes del split 70/30 (6.843 train / 2.933 test), 3 variables derivadas con IA (`Total_Pages`, `Avg_Time_Per_Product_Page`, `Engagement_Ratio`), `log1p` + `StandardScaler` + `OneHotEncoder` en `Pipeline`, sin eliminar outliers IQR y sin PCA en el modelo final. Resultados en `X_test`: Regresión Logística (`C=0,01`, `class_weight={0:1,1:3}`) ganó con Recall = 0,7642, F1 = 0,6776, Precisión = 0,6087, ROC-AUC = 0,9230 y Lift = 3,90x frente al Árbol Base (F1 = 0,6250) y Random Forest (F1 = 0,6619). Evalúa el proyecto en exactamente 3 párrafos: (1) coherencia metodológica, (2) utilidad práctica para la decisión y (3) errores, riesgos técnicos o problemas graves que debamos verificar con los datos."*

- **Respuesta completa de la IA (exactamente 3 párrafos: Coherencia, Utilidad y Errores):**

  **Párrafo 1 — Coherencia metodológica:** El proyecto presenta una coherencia sólida entre la pregunta de clasificación binaria, el desbalanceo de clases (84,53 % vs. 15,47 %) y la selección de métricas adecuadas (Recall, F1-score y PR-AUC), respaldadas por una muestra estratificada al 80 %, una partición 70/30 reproducible con semilla fija (`SEMILLA_GRUPO = 10`) y un `Pipeline` ajustado únicamente en entrenamiento. Sin embargo, en la redacción inicial de la Fase 1 (*Business Understanding*, requisitos `1.1` y `1.5`) se adelantaban hallazgos obtenidos recién en la exploración de datos (como el 15,47 % exacto, la ausencia de nulos y los códigos anonimizados), lo que mezcla etapas de CRISP-DM y debe corregirse para mantener la separación estricta entre comprensión del negocio y comprensión de los datos.

  **Párrafo 2 — Utilidad práctica para la decisión:** La propuesta de traducir las probabilidades bien calibradas de la Regresión Logística (conversión real creciente desde 2,75 % hasta 77,08 %) en una política diferenciada por tramos para el Jefe de Marketing Digital resulta concreta, realista y accionable, en especial al concentrar incentivos en el tramo `0,60–0,85` y evitar descuentos en sesiones `≥ 0,85` para no canibalizar margen. Aun así, su aplicación directa sigue acotada por la ausencia de variables financieras críticas (ticket promedio, margen bruto y costo del cupón) y de los meses de enero y abril en los datos de 2018, por lo que no debe desplegarse comercialmente sin antes ejecutar el piloto A/B propuesto y revalidar con tráfico reciente.

  **Párrafo 3 — Errores y riesgos técnicos:** Se advierten tres problemas relevantes que deben contrastarse cuantitativamente con los datos: primero (problema grave de validación), si no se eliminan los registros duplicados exactos antes de dividir entrenamiento y prueba, sesiones idénticas pueden filtrarse entre ambos conjuntos e inflar artificialmente las métricas; segundo, existe una dependencia extrema de `PageValues` (donde sesiones nuevas con `PageValues = 0` quedan prácticamente sin detección en la Regresión Logística, cayendo a F1 = 0,0000 en ese subgrupo), lo cual debe transparentarse como límite crítico y advertirse en el dashboard; y tercero, aplicar de forma mecánica reglas genéricas como eliminar atípicos por `1,5 × IQR` en variables concentradas en cero podría destruir la mayor parte de las compras reales en lugar de mejorar el modelo.

---

## Anexo C — Declaración de Contribuciones del Grupo (Grupo 10)

| Integrante | Rol / Tareas realizadas | Evidencia (Cuaderno / Commits / Sección) |
|---|---|---|
| `[Integrante 1]` | Estructura repositorio GitHub, comprensión del problema (`1.1`–`1.5`), Cuaderno 1 (`2.2`–`2.7`) y Cuaderno 2 (`3.2`–`3.6`). | Commits iniciales, `01_comprension_datos.ipynb`, `02_preparacion_datos.ipynb` |
| `[Integrante 2]` | Revisión crítica CRISP-DM (`1.1`, `1.5`), verificación de semilla 10 y redacción del informe. | Revisión Grupo 10 |
| `[Integrante 3]` | Modelado (`4.1`–`4.6`) y Evaluación técnica (`5.1`–`5.3`). | `03_modelado.ipynb`, `04_evaluacion_tecnica.ipynb` |
| `[Integrante 4]` | Evaluación del problema (`6.1`–`6.2`), Propuesta de aplicación (`7.1`–`7.2`) y Revisión crítica IA (`8.1`–`8.3`). | `05`, `06`, `07` e informe secciones 6–8 |
| `[Integrante 5]` | Dashboard interactivo Streamlit/Plotly (`9.1`–`9.6`), despliegue público y coordinación de presentación grabada. | `app/app.py`, README y video |
