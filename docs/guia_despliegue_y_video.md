# Guía de Despliegue Público (Req. 9.1), Informe Final (≤ 5 págs.) y Video (≤ 10 min)

Esta guía cierra el 100 % de los entregables de la **Solemne III (Grupo 10, `SEMILLA_GRUPO = 10`)**.

---

## 1. Publicar el Dashboard en Streamlit Community Cloud (URL pública sin login — Req. 9.1)

> **Regla crítica de la rúbrica:** La URL debe permanecer pública y accesible **sin credenciales** desde la entrega hasta la publicación de notas. Si falla al revisar, los requisitos `9.2`, `9.3`, `9.4` y `9.6` reciben **0 puntos**.

### Pasos exactos (tarda ~2 minutos, 100 % gratis)
1. Asegúrate de haber subido a tu repositorio de GitHub (`bestwisheshadowhtml/solemne3-onlineshopper-`):
   - `app/app.py`
   - `data/online_shoppers_intention.csv`
   - `models/modelo_ganador.joblib` y `models/metricas_evaluacion.json`
   - `requirements.txt`
   - `README.md`
2. Entra a **https://share.streamlit.io/** e inicia sesión con **Continue with GitHub** (usa tu cuenta `bestwisheshadowhtml`).
3. Haz clic en **`Create app`** → **`Deploy a public app from GitHub`** (o **`Yup, I have an app`**).
4. Completa exactamente estos 4 campos:
   - **Repository:** `bestwisheshadowhtml/solemne3-onlineshopper-`
   - **Branch:** `main`
   - **Main file path:** `app/app.py`
   - **App URL (custom subdomain):** elige un nombre limpio, ej. `solemne3-grupo10-ecommerce` → tu URL quedará `https://solemne3-grupo10-ecommerce.streamlit.app`.
5. Haz clic en **`Deploy!`** y espera 1–2 minutos mientras instala las librerías de `requirements.txt`.
6. **Prueba obligatoria en ventana de incógnito (`Ctrl + Shift + N`):**
   - Abre la URL pública sin iniciar sesión en nada.
   - Verifica las 3 pestañas:
     - **Pestaña 1:** mueve el filtro de **Meses** y **Tipo de visitante** → comprueba que KPIs y gráficos Plotly cambian en vivo.
     - **Pestaña 2:** mueve el deslizador de **Umbral de probabilidad** → comprueba que Recall, F1 y la Matriz de Confusión cambian en vivo, y en `0,50` coinciden con Cuaderno 4 (`Recall = 0,7642`, `F1 = 0,6776`, `Precisión = 0,6087`).
     - **Pestaña 3:** prueba el **Formulario** (botón *Alta intención* → Predecir) y prueba un **error intencional** (por ejemplo, escribe `-5` en `PageValues` o sube un CSV con una columna borrada) → comprueba que muestra el mensaje rojo explicando cómo corregir sin caerse.
7. **Copia esa URL pública** en la **Portada del Informe** y en el **`README.md`**.

---

## 2. Armar el Informe Final en Word / Google Docs (Límite estricto: 5 páginas)

- **Tipografía:** Calibri o Arial **11 pt**, márgenes **2,5 cm**, interlineado **sencillo**.
- **Qué SÍ cuenta en las 5 páginas:** Secciones **1 a 8** únicamente (`borrador_informe_items_1_a_3.md`, `borrador_informe_item_4.md`, `borrador_informe_item_5.md`, `borrador_informe_items_6_a_8.md`).
- **Qué NO cuenta en las 5 páginas (poner aparte):**
  - **Portada** (integrantes, Grupo 10 / Semilla 10, dataset UCI #468, enlace a Streamlit, enlace a GitHub y enlace al video).
  - **Anexo A:** Preguntas CRISP-DM (`1.1`, `2.1`, `3.1`, `4.1`) de `docs/anexos_crisp_dm.md`.
  - **Anexo B:** Declaración de uso de IA (`3.4`) y consulta/respuesta completa de 3 párrafos (`8.1`–`8.2`) de `docs/anexos_crisp_dm.md`.
  - **Anexo C:** Tabla de contribuciones del grupo (completar con los nombres reales de los integrantes).
- **Figuras recomendadas para insertar compactas en el informe** (todas en `docs/figuras/`):
  - `fig2_conversion_mes_visitante.png` y `fig3_pagevalues_exitrates.png` (Sección 2.4)
  - `fig8_matriz_confusion_comparativa.png` (Sección 5.2)
  - `fig11_perfiles_y_tramos_probabilidad.png` o `fig13_politica_decision_tramos.png` (Sección 6.2 / 7.2)

---

## 3. Guion para la Presentación Grabada (Máximo 10 minutos · ≥ 1 min por integrante)

> **Reglas críticas del video:**
> - **Duración ideal:** **8:30 a 9:30 minutos** *(nunca pasar de 10:00 — lo posterior no se evalúa)*.
> - **Cada integrante debe hablar ≥ 1 minuto de contenido sustantivo.**
> - **Enlace público sin solicitar permisos** (YouTube *No listado*, Google Drive *"Cualquier persona con el enlace → Lector"* o OneDrive público).

| Bloque | Tiempo sugerido | Contenido obligatorio a cubrir | Integrante sugerido |
|---|---|---|---|
| **1. Problema y Datos** | `0:00 – 1:45` *(1 min 45 s)* | Contexto e-commerce B2C, usuario (**Jefe de Marketing Digital**), pregunta analítica, criterio previo (**Recall ≥ 0,70 y F1 ≥ 0,60**), dataset UCI #468 (datos reales, 12.330 sesiones, 15,47 % compras, faltan `Jan`/`Apr`) y muestra estratificada 80 % con **semilla 10** (`9.864`). | Integrante 1 |
| **2. Preparación y Modelado** | `1:45 – 3:30` *(1 min 45 s)* | Limpieza de 88 duplicados antes del split 70/30 (`0` fuga), **PCA** (`4` comp. = 81,29 %, no usado por interpretabilidad), **3 variables IA** en Top 7, comparación CV Línea Base vs. LogReg y Random Forest, y verificación anti-fuga `4.6`. | Integrante 2 |
| **3. Resultados, Logro y Límites** | `3:30 – 5:15` *(1 min 45 s)* | Evaluación en `X_test` (`n=2.933`): **Regresión Logística** gana con **Recall = 0,7642** y **F1 = 0,6776** (cumple `1.5` ✅, `Lift = 3,90x`, -48 % FP). Explicar **3 límites clave** (caída a `F1=0` en `PageValues=0`, sin `Jan`/`Apr`, sin valor de carrito) y revisión IA (`8.3`). | Integrante 3 |
| **4. Decisión y Propuesta** | `5:15 – 6:30` *(1 min 15 s)* | Hallazgo (`PageValues > 0` = 56,34 % conversión), política por **4 tramos de probabilidad** (cupones en `0,60–0,85`, sin descuento en `≥ 0,85`) y **piloto A/B** (3.046 sesiones para +5 pp) + AOV antes de producción. | Integrante 4 |
| **5. Demostración en vivo del Dashboard** | `6:30 – 9:15` *(2 min 45 s)* | Compartir pantalla en la **URL pública de Streamlit**:<br>1. **Pestaña 1:** mover filtro de Meses y Visitante y comentar el cambio en los gráficos.<br>2. **Pestaña 2:** mostrar métricas coincidentes con Cuaderno 4 y mover el **Umbral** (`0,50` → `0,35`) explicando el efecto en Matriz de Confusión.<br>3. **Pestaña 3:** cargar ejemplo de alta intención → predecir → y demostrar el **manejo de error** (ej. ingresar `PageValues = -5` o CSV incompleto). | Integrante 5 *(o repartido entre 4 y 5 si son 4)* |

*(Si son menos de 5 integrantes, simplemente repartan los 5 bloques manteniendo ≥ 1 minuto sustantivo cada uno y total ≤ 9:30).*
