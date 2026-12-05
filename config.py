"""Configuración centralizada del proyecto Solemne III.

IMPORTANTE:
Cuando el docente asigne el número de grupo oficial, cambiar ÚNICAMENTE el valor
de `SEMILLA_GRUPO` aquí (y en la celda 1 de cada cuaderno si se ejecuta de forma
independiente en Google Colab) y re-ejecutar todos los cuadernos de principio a fin.
"""

from pathlib import Path

# =============================================================================
# PARÁMETRO OBLIGATORIO DE LA RÚBRICA: SEMILLA = NÚMERO DE GRUPO
# =============================================================================
SEMILLA_GRUPO: int = 1  # <-- Actualizar con el número de grupo oficial

# Proporción de muestra de trabajo exigida por la rúbrica (requisito 2.7)
PROPORCION_MUESTRA: float = 0.80

# Rutas del proyecto
PROJECT_ROOT: Path = Path(__file__).resolve().parent
DATA_DIR: Path = PROJECT_ROOT / "data"
RAW_DATA_PATH: Path = DATA_DIR / "online_shoppers_intention.csv"
SAMPLE_DATA_PATH: Path = DATA_DIR / "muestra_80_estratificada.csv"
PREPARED_DIR: Path = DATA_DIR / "preparados"
FIGURES_DIR: Path = PROJECT_ROOT / "docs" / "figuras"

# Metadatos oficiales UCI (Dataset #468)
UCI_URL: str = "https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset"
UCI_ZIP_URL: str = "https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip"
UCI_DOI: str = "10.24432/C5F88Q"
TARGET_COL: str = "Revenue"
