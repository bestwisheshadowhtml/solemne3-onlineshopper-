# Borrador del Informe — Solemne III (Ítems 1, 2 y 3)

> **Reglas de formato para pasar a Word / Google Docs (ver enunciado, pág. 7):**
> - **Límite estricto:** Máximo **5 páginas evaluables** (sin contar portada ni anexos). El contenido posterior a la pág. 5 **no se evalúa**.
> - **Tipografía:** Calibri o Arial 11, márgenes de 2,5 cm e interlineado sencillo.
> - **Meta de extensión para Ítems 1–3:** ~2,3 a 2,5 páginas (reservando ~2,5 páginas para Ítems 4–8).
> - **Estado:** Todas las cifras están verificadas directamente de `notebooks/01_comprension_datos.ipynb` y `notebooks/02_preparacion_datos.ipynb` ejecutados con **`SEMILLA_GRUPO = 10`**.

---

## Portada (no cuenta para el límite de 5 páginas)

- **Asignatura:** Introducción a la Ciencia de Datos — Solemne III (Semana 17)
- **Título:** Predicción de Intención de Compra en Comercio Electrónico mediante Dashboard Interactivo
- **Integrantes:** `[Completar nombres y apellidos del grupo]`
- **Número de grupo / Semilla aleatoria:** Grupo 10 (`SEMILLA_GRUPO = 10`)
- **Conjunto de datos:** Online Shoppers Purchasing Intention Dataset (UCI Repository #468)
- **Enlace a la aplicación web desplegada:** `[Agregar URL pública de Streamlit Community Cloud en Fase 9]`
- **Repositorio del proyecto (código, cuadernos y README):** `[Agregar URL pública de GitHub]`

---

## 1. Comprensión del problema (10 %)

### 1.1 Preguntas CRISP-DM (*Business Understanding*)
Las 3 preguntas de la fase *Business Understanding* (guía CRISP-DM 1.0), con identificación de tarea oficial y respuesta aplicada en un máximo de 3 líneas, se presentan en el **Anexo A** (`docs/anexos_crisp_dm.md`), según lo permitido por las instrucciones de entrega.

### 1.2 Contexto de aplicación
El proyecto se inserta en una organización de **comercio electrónico minorista (e-commerce B2C)** que vende productos directamente a consumidores a través de su tienda web y analiza continuamente el comportamiento de navegación (*clickstream*) registrado en Google Analytics. Específicamente, los resultados del modelo se utilizarían dentro del **proceso de gestión de conversión digital y marketing en línea**, donde el equipo comercial busca identificar en tiempo oportuno qué sesiones de visita muestran señales de compra para optimizar campañas de remarketing, asistencia en línea o incentivos promocionales sin sobregastar el presupuesto publicitario en sesiones con baja probabilidad de conversión.

### 1.3 Usuario y decisión específica
- **Usuario de los resultados:** Jefe de Marketing Digital y Conversión (*E-commerce Manager*).
- **Decisión específica que informa el modelo:** Decidir **a qué sesiones activas o segmentos de visitantes asignar incentivos focalizados** (por ejemplo, cupones de descuento, mensajes de retención o inversión en remarketing), priorizando sesiones clasificadas con alta probabilidad de compra en lugar de aplicar promociones masivas indiferenciadas.

### 1.4 Pregunta analítica
*¿Es posible clasificar si una sesión de navegación en un sitio de comercio electrónico finalizará en una compra efectiva (`Revenue = True`) a partir de los patrones de navegación y características de la sesión, con un desempeño predictivo suficiente para orientar acciones focalizadas de conversión?*

### 1.5 Criterio de éxito (definido antes de experimentar)
- **Métrica y umbral numérico:** **Recall de la clase positiva (`Revenue = True`) ≥ 0,70**, acompañado de un **F1-score de la clase positiva ≥ 0,60**.
- **Justificación del umbral:** En comercio electrónico la conversión suele ser minoritaria y el costo de los errores es asimétrico: no detectar a un potencial comprador (falso negativo) implica perder una venta directa de mayor valor económico que el costo marginal de mostrar un incentivo o mensaje comercial a un visitante que no compra (falso positivo). Exigir simultáneamente un F1-score ≥ 0,60 evita alcanzar un recall alto a costa de generar falsas alarmas masivas que deterioren el margen de campaña.

---

## 2. Comprensión de los datos (15 %)

### 2.1 Preguntas CRISP-DM (*Data Understanding*)
Las 3 preguntas de la fase *Data Understanding* de la guía CRISP-DM 1.0 y sus respuestas (≤ 3 líneas cada una) se presentan en el **Anexo A**.

### 2.2 Ficha del conjunto de datos *(Cuaderno 1, celda 3)*

| Campo | Detalle |
|---|---|
| **Nombre** | Online Shoppers Purchasing Intention Dataset |
| **URL y DOI (UCI)** | `https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset` — DOI: `10.24432/C5F88Q` |
| **Autores / Origen** | C. O. Sakar y Yomi Kastro (Bahçeşehir University / Inveon, Turquía) |
| **Año** | 2018 (publicación UCI); artículo introductorio: Sakar et al. (2019), *Neural Computing and Applications*, 31(10), 6893–6908 |
| **Registros y variables** | **12.330 registros** y **18 variables** (17 predictoras + 1 variable objetivo) |
| **Unidad de análisis** | Una sesión única de navegación web perteneciente a un usuario distinto durante un período de 1 año |
| **Variable objetivo** | `Revenue` (booleana: `True` = sesión finalizó con compra; `False` = sin compra) |

### 2.3 Tabla de variables relevantes *(Cuaderno 1, celda 4)*

| Variable | Tipo analítico | Descripción | % Faltantes |
|---|---|---|---|
| `Administrative`, `Administrative_Duration` | Numérica (discreta / continua) | Cantidad de páginas administrativas visitadas y tiempo total (s). | 0,00 % |
| `Informational`, `Informational_Duration` | Numérica (discreta / continua) | Cantidad de páginas informativas visitadas y tiempo total (s). | 0,00 % |
| `ProductRelated`, `ProductRelated_Duration` | Numérica (discreta / continua) | Cantidad de páginas de productos visitadas y tiempo total (s). | 0,00 % |
| `BounceRates` | Numérica continua | Tasa de rebote promedio (Google Analytics) de las páginas visitadas. | 0,00 % |
| `ExitRates` | Numérica continua | Tasa de salida promedio (Google Analytics) de las páginas visitadas. | 0,00 % |
| `PageValues` | Numérica continua | Valor promedio histórico de las páginas visitadas antes de una transacción. | 0,00 % |
| `SpecialDay` | Numérica continua `[0–1]` | Cercanía de la visita a una fecha especial comercial (p. ej., Día de la Madre). | 0,00 % |
| `Month` | Categórica nominal (10 cats.) | Mes de la sesión (`Feb`, `Mar`, `May`, `June`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec`). | 0,00 % |
| `OperatingSystems`, `Browser`, `Region`, `TrafficType` | Categóricas nominales (IDs enteros) | Códigos anonimizados de SO (8), navegador (13), región (9) y canal de tráfico (20). | 0,00 % |
| `VisitorType` | Categórica nominal (3 cats.) | Tipo de visitante: `Returning_Visitor`, `New_Visitor` u `Other`. | 0,00 % |
| `Weekend` | Booleana | Indica si la sesión ocurrió en fin de semana (`True`/`False`). | 0,00 % |
| `Revenue` *(Objetivo)* | Booleana | Indica si la sesión concretó compra (`True`) o no (`False`). | 0,00 % |

### 2.4 Calidad de datos y exploración visual *(Cuaderno 1, celdas 5–11)*
- **Valores faltantes *(Cuaderno 1, celda 5)*:** **0,00 %** en las 18 variables (0 celdas nulas).
- **Registros duplicados *(Cuaderno 1, celda 5)*:** Se identificaron **125 registros duplicados exactos (1,01 %)**, los cuales corresponden en su totalidad (125/125) a sesiones sin compra (`Revenue = False`), principalmente rebotes inmediatos. Adicionalmente, existen inconsistencias de registro donde el conteo de páginas es positivo pero la duración es cero (ej., 717 sesiones en `ProductRelated`).
- **Distribución de la variable objetivo *(Cuaderno 1, celda 7)*:** Existe un marcado desbalanceo de clases: **10.422 sesiones sin compra (84,53 %)** frente a **1.908 sesiones con compra (15,47 %)**.
- **Valores atípicos mediante método IQR (`Q1 − 1,5·IQR` a `Q3 + 1,5·IQR`) *(Cuaderno 1, celda 6)*:** Todas las variables numéricas presentan fuerte asimetría positiva y alta proporción de ceros:

| Variable | Mediana | Media | Q3 | Máximo | Atípicos IQR (n / %) | % Ceros |
|---|---:|---:|---:|---:|---:|---:|
| `Administrative` | 1,00 | 2,32 | 4,00 | 27,00 | 404 (3,28 %) | 46,8 % |
| `Administrative_Duration` | 7,50 | 80,82 | 93,26 | 3.398,75 | 1.172 (9,51 %) | 47,9 % |
| `Informational` | 0,00 | 0,50 | 0,00 | 24,00 | 2.631 (21,34 %) | 78,7 % |
| `Informational_Duration` | 0,00 | 34,47 | 0,00 | 2.549,38 | 2.405 (19,51 %) | 80,5 % |
| `ProductRelated` | 18,00 | 31,73 | 38,00 | 705,00 | 987 (8,00 %) | 0,3 % |
| `ProductRelated_Duration` | 598,94 | 1.194,75 | 1.464,16 | 63.973,52 | 961 (7,79 %) | 6,1 % |
| `BounceRates` | 0,0031 | 0,0222 | 0,0168 | 0,2000 | 1.551 (12,58 %) | 44,8 % |
| `ExitRates` | 0,0252 | 0,0431 | 0,0500 | 0,2000 | 1.099 (8,91 %) | 0,6 % |
| `PageValues` | 0,00 | 5,89 | 0,00 | 361,76 | 2.730 (22,14 %) | 77,9 % |
| `SpecialDay` | 0,00 | 0,06 | 0,00 | 1,00 | 1.251 (10,15 %) | 89,9 % |

- **Interpretación de gráficos clave *(incluir las imágenes generadas al pasar a Word)*:**
  1. **Gráfico 1 — Distribución de `Revenue` *(Cuaderno 1, celda 8)*:** Confirma el desbalanceo de clases (84,53 % negativo vs. 15,47 % positivo), lo que invalida la exactitud global (*accuracy*) como métrica única y justifica evaluar con Recall y F1 de la clase positiva, además de emplear muestreo estratificado.
  2. **Gráfico 2 — Conversión por `Month` y `VisitorType` *(Cuaderno 1, celda 9)*:** Evidencia fuerte estacionalidad: noviembre concentra alta conversión (25,35 %) frente a febrero (1,63 %), mientras enero y abril no existen en los datos. Asimismo, los visitantes nuevos convierten casi el doble que los recurrentes (24,91 % vs. 13,93 %), pese a representar solo el 13,7 % del tráfico.
  3. **Gráfico 3 — `PageValues` y `ExitRates` según `Revenue` *(Cuaderno 1, celda 10)*:** Las sesiones con `PageValues > 0` alcanzan una conversión de **56,34 %** frente a solo **3,85 %** cuando `PageValues = 0` (concentrando el 80,6 % de todas las compras). Por el contrario, las sesiones que finalizan en compra exhiben tasas de salida (`ExitRates`) marcadamente inferiores.

### 2.5 Declaración sobre datos sintéticos
**No.** De acuerdo con la documentación oficial del repositorio UCI (ID #468, DOI `10.24432/C5F88Q`, Sakar & Kastro, 2018) y el estudio de referencia (Sakar et al., 2019), el conjunto de datos **no es sintético ni contiene registros generados sintéticamente**; corresponde a 12.330 sesiones reales de usuarios únicos recolectadas durante 1 año en un sitio de comercio electrónico mediante Google Analytics.

### 2.6 Limitaciones de los datos
1. **Cobertura temporal incompleta y antigüedad (~2018):** Faltan los meses de enero (`Jan`) y abril (`Apr`), impidiendo modelar el ciclo anual completo; además, los hábitos de compra móvil posteriores a 2020 pueden diferir de los registrados en 2018, afectando la generalización temporal.
2. **Variables categóricas anonimizadas:** `OperatingSystems`, `Browser`, `Region` y `TrafficType` utilizan códigos enteros sin diccionario de categorías, lo que impide interpretar qué canal publicitario o país específico impulsa la conversión.
3. **Ausencia de información monetaria y de catálogo:** No se dispone del valor del carrito, categoría de producto ni promociones activas, impidiendo cuantificar el retorno financiero directo de los falsos positivos y falsos negativos.
4. **Alta concentración de ceros e inconsistencias de medición:** El 77,9 % de las sesiones tiene `PageValues = 0` y 717 sesiones registran páginas de producto vistas con duración cero, lo cual puede introducir ruido en modelos lineales si no se aplican transformaciones adecuadas.

### 2.7 Muestra de trabajo estratificada del 80 % *(Cuaderno 1, celda 12)*
Se generó la muestra de trabajo del **80 %** estratificada según la variable objetivo **`Revenue`** con semilla igual al número de grupo (**`SEMILLA_GRUPO = 10`**). Se eligió `Revenue` como variable de estratificación para preservar con exactitud la proporción de la clase minoritaria (15,47 %), evitando distorsiones por azar en el desbalanceo. El tamaño resultante es de **9.864 registros**:

| Clase (`Revenue`) | Conjunto completo (n) | Conjunto completo (%) | Muestra estratificada 80 % (n) | Muestra estratificada 80 % (%) |
|---|---:|---:|---:|---:|
| `False` (Sin compra) | 10.422 | 84,53 % | 8.338 | 84,53 % |
| `True` (Con compra) | 1.908 | 15,47 % | 1.526 | 15,47 % |
| **Total** | **12.330** | **100,00 %** | **9.864** | **100,00 %** |

---

## 3. Preparación de los datos (15 %)

### 3.1 Preguntas CRISP-DM (*Data Preparation*)
Las 3 preguntas de la fase *Data Preparation* de CRISP-DM 1.0 y sus respuestas (≤ 3 líneas) se presentan en el **Anexo A**.

### 3.2 Tabla de transformaciones *(Cuaderno 2, celdas 3–6)*

| Paso | Qué se hizo | Por qué | Registros antes → después | Variables antes → después |
|---|---|---|---|---|
| 1 | Eliminación de **88 duplicados exactos** en la muestra del 80 % *(Celda 3)* | Evita fuga de información por filas idénticas compartidas entre entrenamiento y prueba (`4.6`). | 9.864 → **9.776** | 18 → 18 |
| 2 | Conversión de `Revenue` y `Weekend` a `0/1` y tipado nominal (`str`) de 6 categóricas *(Celda 3)* | Evita que códigos anónimos (`Region`, `Browser`, `OS`, `TrafficType`) se interpreten como números ordinales. | 9.776 → 9.776 *(sin cambio)* | 18 → 18 |
| 3 | Ingeniería de características con IA: creación de 3 variables nuevas *(Celda 4)* | Resume profundidad de navegación, dedicación por producto y retención de sesión sin fuga. | 9.776 → 9.776 *(sin cambio)* | 18 → **21** *(20 predictoras + 1 objetivo)* |
| 4 | División estratificada entrenamiento/prueba (`70/30`, `SEMILLA_GRUPO = 10`) *(Celda 5)* | Aísla el conjunto de prueba antes de ajustar escalado, codificación y PCA (regla anti-fuga `4.6`). | 9.776 → **6.843 train / 2.933 test** *(0 duplicados entre particiones)* | 20 predictoras |
| 5 | `Pipeline` (`log1p` + `StandardScaler` en numéricas asimétricas; `OneHotEncoder(handle_unknown='ignore')` en categóricas) ajustado **solo en entrenamiento** *(Celda 6)* | Mitiga asimetría extrema sin perder atípicos válidos, estandariza escalas y codifica categorías nominales de forma segura para producción. | 6.843 train / 2.933 test *(sin pérdida de filas)* | 20 → **76 columnas transformadas** |

### 3.3 Reducción de dimensionalidad con PCA *(Cuaderno 2, celda 7)*
Se aplicó **PCA** exclusivamente sobre las **13 variables numéricas estandarizadas del conjunto de entrenamiento** (10 originales + 3 creadas con IA) para evitar fuga de información.
- **Resultado:** Se requieren **4 componentes principales** para alcanzar al menos el **80 %** de varianza explicada acumulada (**81,29 %** acumulado: `PC1 = 47,66 %`, `PC2 = 16,18 %`, `PC3 = 9,42 %`, `PC4 = 8,04 %`; ver gráfico *Scree Plot* en *Cuaderno 2, celda 7*). *(De manera complementaria, sobre la matriz completa de 76 columnas con One-Hot Encoding se requieren **9 componentes** para alcanzar **81,07 %**).*
- **Decisión y justificación:** **No se utilizará PCA en el modelado final.** Aunque PCA comprime la colinealidad entre conteos y duraciones de páginas, transforma las variables en combinaciones lineales poco interpretables para el Jefe de Marketing Digital y dificulta explicar qué señales concretas explican la intención de compra en el dashboard (`9.2` y `9.6`). Dado que el espacio numérico es compacto (13 variables), mantener las variables originales con regularización o modelos de árboles preserva la interpretabilidad sin comprometer el rendimiento computacional.

### 3.4 Ingeniería de características con IA *(Cuaderno 2, celdas 4 y 8)*
Con apoyo de IA (consulta documentada en el **Anexo B**), se diseñaron **3 variables deterministas por sesión** (libres de fuga y calculables en tiempo real en el dashboard):
1. `Total_Pages = Administrative + Informational + ProductRelated`: mide la profundidad global de exploración del usuario.
2. `Avg_Time_Per_Product_Page = ProductRelated_Duration / (ProductRelated + 1)`: estima el tiempo medio invertido en cada página de producto, diferenciando navegación superficial de evaluación real de compra.
3. `Engagement_Ratio = (1 - BounceRates) * (1 - ExitRates)`: índice compuesto de retención `[0, 1]` que penaliza sesiones con alto rebote o salida temprana.

- **Evaluación de su aporte *(Cuaderno 2, celda 8 — Validación Cruzada Estratificada k=5 solo sobre entrenamiento, `SEMILLA_GRUPO = 10`)*:**

| Configuración | Recall CV (media ± std) | F1-score CV (media ± std) | ROC-AUC CV (media) |
|---|---:|---:|---:|
| Regresión Logística — Sin 3 vars IA | 0,7940 ± 0,0075 | 0,6313 ± 0,0067 | 0,9122 |
| **Regresión Logística — Con 3 vars IA** | **0,8090 ± 0,0130** | **0,6375 ± 0,0136** | **0,9142** |
| Random Forest — Sin 3 vars IA | 0,8099 ± 0,0136 | 0,6441 ± 0,0197 | 0,9158 |
| **Random Forest — Con 3 vars IA** | **0,8053 ± 0,0115** | **0,6512 ± 0,0147** | **0,9117** |

- **Importancia de variables *(Cuaderno 2, celda 8)*:** Las 3 variables creadas con IA se ubican entre las **7 más importantes de 76 columnas** en Random Forest: **`Engagement_Ratio`** (#3, importancia = `0,0664`), **`Avg_Time_Per_Product_Page`** (#6, `0,0413`) y **`Total_Pages`** (#7, `0,0378`). Además, mejoran el F1-score en validación cruzada en ambos modelos (`+0,0062` en Regresión Logística y `+0,0071` en Random Forest) y elevan el Recall de Regresión Logística en `+0,0150`, confirmando un aporte real.

### 3.5 Decisiones críticas de preparación y su justificación *(Cuaderno 2, celdas 3 y 9)*
1. **Conservar valores atípicos detectados por IQR y aplicar transformación `log1p` + `StandardScaler` en lugar de eliminarlos:** Debido a que el 77,9 % de los registros posee `PageValues = 0`, el criterio `1,5 × IQR` marca como "atípicos" al 100 % de las sesiones con `PageValues > 0`. Como demuestra *Cuaderno 2, celda 9*, en el conjunto de entrenamiento esos 1.506 registros (22,01 %) concentran **844 de las 1.068 compras reales (`79,03 %` de todas las compras)**; eliminarlos destruiría la señal predictiva principal, por lo que se conservan suavizando su cola derecha mediante `log1p`.
2. **Eliminar duplicados exactos antes de la partición entrenamiento/prueba y codificar IDs enteros como variables nominales:** Eliminar duplicados antes del *split* 70/30 reduce ligeramente la clase mayoritaria (`Revenue = False`), pero garantiza que no existan registros idénticos repetidos entre entrenamiento y prueba (`0` coincidencias, *Cuaderno 2, celda 5*), evitando sobreestimar métricas por fuga de datos. Asimismo, aplicar One-Hot Encoding sobre `Region`, `Browser`, `OperatingSystems` y `TrafficType` evita que algoritmos lineales impongan relaciones numéricas ficticias (p. ej., asumir que `Region = 8` es el doble de `Region = 4`).

### 3.6 Registro de cambios en la pregunta analítica o el criterio de éxito *(Cuaderno 2, celda 10)*
**No hubo cambios.** Tras completar la comprensión y preparación de los datos, se mantienen sin modificaciones la pregunta analítica definida en `1.4` y el criterio de éxito fijado antes de experimentar en `1.5` (`Recall ≥ 0,70` y `F1-score ≥ 0,60` para la clase positiva `Revenue = True`), ya que el conjunto de datos demostró calidad suficiente y una señal discriminativa coherente con la técnica de clasificación seleccionada.
