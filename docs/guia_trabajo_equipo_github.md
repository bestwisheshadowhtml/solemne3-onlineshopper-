# Guía de Trabajo en Equipo (GitHub + Google Colab / VS Code)

Esta guía resume la forma más simple y segura para que **todos los integrantes** puedan revisar el avance de la Semana 1 (Ítems 1, 2 y 3), comprobar que el código corre sin errores y colaborar en las siguientes fases sin sobrescribir el trabajo de nadie.

---

## 1. Flujo recomendado de herramientas

| Herramienta | Para qué la usamos | Ventaja directa para la rúbrica |
|---|---|---|
| **GitHub** (repositorio público) | Guardar el código, cuadernos `.ipynb`, `requirements.txt`, `README.md` y el dashboard `app.py`. | Cumple el requisito **9.5**, facilita desplegar en **Streamlit Community Cloud (9.1)** y deja evidencia clara de aportes para el **Anexo de Contribuciones**. |
| **Google Colab** *(o VS Code)* | Ejecutar los cuadernos `.ipynb` directo desde GitHub sin problemas de instalación local en Windows/Mac. | Garantiza que cualquier compañero corra los cuadernos de principio a fin y guarde las salidas visibles. |
| **Google Docs / Word en OneDrive** | Armar el informe final de **máximo 5 páginas** (Calibri 11, márgenes 2,5 cm, interlineado sencillo). | Todos comentan y ajustan la paginación en tiempo real antes de exportar a PDF. |

---

## 2. Cómo subir este proyecto a GitHub (una sola vez, líder del repo)

1. Crear un repositorio **público** en GitHub llamado, por ejemplo, `solemne3-online-shoppers`.
2. Invitar a todos los compañeros en **Settings → Collaborators → Add people**.
3. Subir todos los archivos de esta carpeta (ya sea con GitHub Desktop, VS Code o Git en terminal):
   ```bash
   git init
   git add .
   git commit -m "Avance Semana 1: estructura del proyecto e items 1, 2 y 3"
   git branch -M main
   git remote add origin https://github.com/<TU_USUARIO>/solemne3-online-shoppers.git
   git push -u origin main
   ```

---

## 3. Cómo pueden revisar y ejecutar los cuadernos tus compañeros (sin instalar nada)

### Opción A — Google Colab (la más rápida)
1. Ir a `https://colab.research.google.com/` → pestaña **GitHub**.
2. Pegar la URL del repositorio `https://github.com/<TU_USUARIO>/solemne3-online-shoppers`.
3. Abrir `notebooks/01_comprension_datos.ipynb` y hacer clic en **Entorno de ejecución → Ejecutar todas**.
   - *Nota:* El cuaderno descarga automáticamente el dataset oficial de UCI si no lo encuentra en disco.
4. Repetir con `notebooks/02_preparacion_datos.ipynb`.
5. Para guardar el cuaderno **ya ejecutado con todas las salidas visibles** de vuelta al repo: **Archivo → Guardar una copia en GitHub** (idealmente en una rama propia, ej. `revision-nombre`, y abrir un Pull Request a `main`).

### Opción B — Local en VS Code (Python 3.12 oficial)
1. Clonar el repo y crear entorno virtual:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Abrir la carpeta en VS Code, seleccionar el intérprete `.venv` y ejecutar los cuadernos en orden (`01` → `02`).

---

## 4. Reglas de oro para no pisarse el trabajo en GitHub

1. **Nunca subir archivos temporales** (`.venv/`, `__pycache__/`, `.ipynb_checkpoints/` — ya están bloqueados en `.gitignore`).
2. **Una rama por persona o tarea** (ej.: `feat/modelado-fase4`, `feat/dashboard-streamlit`, `docs/revision-items-1-3`).
3. **Antes de empezar a trabajar**, siempre traer los últimos cambios (`git pull origin main`).
4. **Cuando el docente entregue el número de grupo oficial:**
   - Cambiar `SEMILLA_GRUPO = 1` por el **número oficial de grupo** en `config.py`, `notebooks/01_comprension_datos.ipynb` (celda 2) y `notebooks/02_preparacion_datos.ipynb` (celda 2).
   - Re-ejecutar **todos los cuadernos de principio a fin** y actualizar los valores en `docs/borrador_informe_items_1_a_3.md`.

---

## 5. Checklist de verificación para tus compañeros (Revisión Semana 1)

Pide a tus compañeros que marquen cada punto al revisar este avance:

- [ ] **Ítem 1 (`docs/borrador_informe_items_1_a_3.md` + `docs/anexos_crisp_dm.md`):**
  - [ ] Las 3 preguntas CRISP-DM (`1.1`) indican la tarea oficial y tienen ≤ 3 líneas.
  - [ ] El contexto (`1.2`), usuario/decisión (`1.3`), pregunta analítica (`1.4`) y criterio de éxito (`1.5`) son coherentes entre sí.
- [ ] **Ítem 2 (`notebooks/01_comprension_datos.ipynb`):**
  - [ ] Corre completo de principio a fin sin errores con `SEMILLA_GRUPO`.
  - [ ] Ficha UCI (`2.2`), tabla de 18 variables (`2.3`), calidad + IQR (`2.4`), ≥ 3 gráficos con interpretación, declaración de datos NO sintéticos (`2.5`), ≥ 3 limitaciones (`2.6`) y tabla comparativa de muestra 80 % (`2.7`).
- [ ] **Ítem 3 (`notebooks/02_preparacion_datos.ipynb`):**
  - [ ] Corre completo de principio a fin sin errores con `SEMILLA_GRUPO`.
  - [ ] Tabla de transformaciones con filas y variables antes/después (`3.2`).
  - [ ] PCA ajustado solo en train reportando componentes para ≥ 80 % varianza y decisión justificada (`3.3`).
  - [ ] 3 variables creadas con IA y evaluación de su aporte en CV sin tocar prueba (`3.4`).
  - [ ] 2 decisiones críticas justificadas (`3.5`) y declaración explícita de cambios/ausencia de cambios en pregunta y criterio (`3.6`).
- [ ] **Transferencia de resultados:** Copiar los valores exactos de las celdas 3, 5, 6, 7 y 8 del Cuaderno 2 a los espacios marcados `[COMPLETAR]` en `docs/borrador_informe_items_1_a_3.md`.
