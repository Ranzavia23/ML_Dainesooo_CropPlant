"""Konfigurasi dasar pipeline Machine Learning (CRISP-DM) - Gaussian Naive Bayes."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "Crop_recommendation.csv"
ARTIFACTS_DIR = Path(__file__).resolve().parent / "artifacts"

FEATURE_COLUMNS = [
    "N",
    "P",
    "K",
    "temperature",
    "humidity",
    "ph",
    "rainfall",
]
TARGET_COLUMN = "label"

# Nama file artefak (harus sama dengan yang dibaca app/utils/model_bridge.py)
NAIVE_BAYES_MODEL_PATH = ARTIFACTS_DIR / "naive_bayes_model.pkl"
SCALER_PATH = ARTIFACTS_DIR / "minmax_scaler.pkl"
LABEL_ENCODER_PATH = ARTIFACTS_DIR / "label_encoder.pkl"
EVALUATION_METRICS_PATH = ARTIFACTS_DIR / "evaluation_metrics.json"

# Konfigurasi eksperimen
TEST_SIZE = 0.2
RANDOM_STATE = 42
KFOLD_VALUES = (3, 5, 7, 9, 10)

# Catatan keputusan preprocessing:
# - Dataset sudah seimbang (22 kelas x 100 sampel) -> tidak memakai SMOTE.
# - IQR per kelas tidak menemukan outlier, sedangkan IQR global justru menghapus
