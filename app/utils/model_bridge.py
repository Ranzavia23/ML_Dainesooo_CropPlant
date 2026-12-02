"""Adapter penghubung antara antarmuka Streamlit (app/) dan modul ML (model/).

Jika file .pkl hasil training di model/artifacts/ belum tersedia, modul ini
menyediakan mode UI Preview agar seluruh tampilan web tetap dapat diuji.
"""

import json
import pickle
from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd

from app.utils.crop_catalog import ARTIFACTS_DIR, DATASET_PATH

MODEL_FILENAMES = {
    "Naïve Bayes": "naive_bayes_model.pkl",
    "Decision Tree": "decision_tree_model.pkl",
}
SCALER_FILENAME = "minmax_scaler.pkl"
ENCODER_FILENAME = "label_encoder.pkl"
METRICS_FILENAME = "evaluation_metrics.json"


@dataclass
class PredictionResult:
    """Hasil prediksi tanaman beserta metadata mode eksekusi."""

    crop_key: str
    confidence: float | None
    is_preview: bool
    model_name: str
    note: str


def artifacts_ready(model_name: str) -> bool:
    """Memeriksa apakah file .pkl model, scaler, dan encoder sudah tersedia."""
    model_file = ARTIFACTS_DIR / MODEL_FILENAMES.get(model_name, "")
    scaler_file = ARTIFACTS_DIR / SCALER_FILENAME
    encoder_file = ARTIFACTS_DIR / ENCODER_FILENAME
    return model_file.exists() and scaler_file.exists() and encoder_file.exists()


def _load_pickle(path: Any) -> Any:
    with open(path, "rb") as file:
        return pickle.load(file)


def _preview_predict_from_dataset(features: dict[str, float]) -> tuple[str, float]:
    """Menentukan tanaman terdekat dari profil rata-rata dataset untuk mode UI Preview."""
    if not DATASET_PATH.exists():
        return "rice", 0.0

    df = pd.read_csv(DATASET_PATH)
    feature_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    means = df.groupby("label")[feature_cols].mean()
    stds = df[feature_cols].std().replace(0, 1.0)

    input_vec = np.array([features[col] for col in feature_cols], dtype=float)
    normalized_input = (input_vec - df[feature_cols].mean().values) / stds.values
    normalized_means = (means.values - df[feature_cols].mean().values) / stds.values

    distances = np.linalg.norm(normalized_means - normalized_input, axis=1)
    best_idx = int(np.argmin(distances))
    best_label = str(means.index[best_idx])
    pseudo_conf = float(np.exp(-0.25 * distances[best_idx]))
    return best_label, round(min(max(pseudo_conf, 0.50), 0.99), 4)


def predict_crop(features: dict[str, float], model_name: str) -> PredictionResult:
    """Melakukan prediksi menggunakan model .pkl atau fallback ke mode UI Preview."""
    feature_order = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    x_input = np.array([[features[col] for col in feature_order]], dtype=float)

    if artifacts_ready(model_name):
        model = _load_pickle(ARTIFACTS_DIR / MODEL_FILENAMES[model_name])
        scaler = _load_pickle(ARTIFACTS_DIR / SCALER_FILENAME)
        encoder = _load_pickle(ARTIFACTS_DIR / ENCODER_FILENAME)

        x_scaled = scaler.transform(x_input)
        pred_encoded = model.predict(x_scaled)
        pred_label = str(encoder.inverse_transform(pred_encoded)[0])

        confidence = None
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(x_scaled)[0]
            confidence = float(np.max(proba))

        return PredictionResult(
            crop_key=pred_label,
            confidence=confidence,
            is_preview=False,
            model_name=model_name,
            note="Prediksi dijalankan menggunakan model terlatih (.pkl).",
        )

    preview_label, preview_conf = _preview_predict_from_dataset(features)
    return PredictionResult(
        crop_key=preview_label,
        confidence=preview_conf,
        is_preview=True,
        model_name=model_name,
        note="Mode UI Preview: file model .pkl di model/artifacts/ belum dibuat.",
    )


def load_evaluation_metrics() -> tuple[dict[str, Any] | None, bool]:
    """Memuat metrik evaluasi dari model/artifacts/evaluation_metrics.json jika tersedia."""
    metrics_path = ARTIFACTS_DIR / METRICS_FILENAME
    if not metrics_path.exists():
        return None, True
    with open(metrics_path, "r", encoding="utf-8") as file:
        return json.load(file), False
