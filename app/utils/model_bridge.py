"""Adapter penghubung antara antarmuka Streamlit (app/) dan model Gaussian Naïve Bayes (model/)."""

import json
import pickle
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd
import streamlit as st

from app.utils.crop_catalog import ARTIFACTS_DIR, DATASET_PATH

DEFAULT_MODEL_NAME = "Gaussian Naïve Bayes"
FEATURE_ORDER = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

NAIVE_BAYES_FILENAME = "naive_bayes_model.pkl"
SCALER_FILENAME = "minmax_scaler.pkl"
ENCODER_FILENAME = "label_encoder.pkl"
METRICS_FILENAME = "evaluation_metrics.json"
CONFUSION_MATRIX_FILENAME = "confusion_matrix.png"


@dataclass
class PredictionResult:
    """Hasil prediksi tanaman beserta probabilitas kelas teratas."""

    crop_key: str
    confidence: float | None
    is_preview: bool
    model_name: str
    note: str
    top_probabilities: list[tuple[str, float]] = field(default_factory=list)


def artifacts_ready() -> bool:
    """Memeriksa apakah file .pkl model Gaussian Naïve Bayes, scaler, dan encoder tersedia."""
    model_file = ARTIFACTS_DIR / NAIVE_BAYES_FILENAME
    scaler_file = ARTIFACTS_DIR / SCALER_FILENAME
    encoder_file = ARTIFACTS_DIR / ENCODER_FILENAME
    return model_file.exists() and scaler_file.exists() and encoder_file.exists()


def _fit_fallback_bundle() -> tuple[Any, Any, Any] | None:
    """Melatih ulang bundel (GaussianNB, MinMaxScaler, LabelEncoder) di memori jika unpickle gagal."""
    if not DATASET_PATH.exists():
        return None
    from sklearn.model_selection import train_test_split
    from sklearn.naive_bayes import GaussianNB
    from sklearn.preprocessing import LabelEncoder, MinMaxScaler

    df = pd.read_csv(DATASET_PATH)
    X = df[FEATURE_ORDER].to_numpy()
    encoder = LabelEncoder()
    y = encoder.fit_transform(df["label"])

    X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = MinMaxScaler(feature_range=(0, 1))
    X_train_scaled = scaler.fit_transform(X_train)

    model = GaussianNB()
    model.fit(X_train_scaled, y_train)
    return model, scaler, encoder


@st.cache_resource
def load_naive_bayes_bundle() -> tuple[Any, Any, Any] | None:
    """Memuat (model, scaler, label_encoder) dari model/artifacts/ secara cached."""
    if not artifacts_ready():
        return None
    try:
        with open(ARTIFACTS_DIR / NAIVE_BAYES_FILENAME, "rb") as f:
            model = pickle.load(f)
        with open(ARTIFACTS_DIR / SCALER_FILENAME, "rb") as f:
            scaler = pickle.load(f)
        with open(ARTIFACTS_DIR / ENCODER_FILENAME, "rb") as f:
            encoder = pickle.load(f)
        return model, scaler, encoder
    except Exception:
        return _fit_fallback_bundle()


def _preview_predict_from_dataset(features: dict[str, float]) -> tuple[str, float, list[tuple[str, float]]]:
    """Fallback ringan jika file .pkl belum dibuat."""
    if not DATASET_PATH.exists():
        return "rice", 0.0, [("rice", 0.0)]

    df = pd.read_csv(DATASET_PATH)
    means = df.groupby("label")[FEATURE_ORDER].mean()
    stds = df[FEATURE_ORDER].std().replace(0, 1.0)

    input_vec = np.array([features[col] for col in FEATURE_ORDER], dtype=float)
    normalized_input = (input_vec - df[FEATURE_ORDER].mean().values) / stds.values
    normalized_means = (means.values - df[FEATURE_ORDER].mean().values) / stds.values

    distances = np.linalg.norm(normalized_means - normalized_input, axis=1)
    weights = np.exp(-0.5 * distances)
    probs = weights / np.sum(weights)
    order = np.argsort(probs)[::-1]

    top_probs = [(str(means.index[i]), float(probs[i])) for i in order[:3]]
    best_label, best_prob = top_probs[0]
    return best_label, best_prob, top_probs


def predict_crop(
    features: dict[str, float],
    model_name: str = DEFAULT_MODEL_NAME,
    top_k: int = 3,
) -> PredictionResult:
    """Melakukan prediksi tanaman menggunakan model Gaussian Naïve Bayes (.pkl)."""
    x_input = np.array([[features[col] for col in FEATURE_ORDER]], dtype=float)
    bundle = load_naive_bayes_bundle()

    if bundle is not None:
        model, scaler, encoder = bundle
        x_scaled = scaler.transform(x_input)
        pred_encoded = model.predict(x_scaled)
        pred_label = str(encoder.inverse_transform(pred_encoded)[0])

        confidence = None
        top_probs: list[tuple[str, float]] = []
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(x_scaled)[0]
            top_indices = np.argsort(proba)[::-1][:top_k]
            top_labels = encoder.inverse_transform(top_indices)
            top_probs = [(str(lbl), float(proba[idx])) for lbl, idx in zip(top_labels, top_indices)]
            confidence = float(np.max(proba))

        return PredictionResult(
            crop_key=pred_label,
            confidence=confidence,
            is_preview=False,
            model_name=model_name,
            note="Prediksi dijalankan menggunakan model terlatih Gaussian Naïve Bayes (.pkl).",
            top_probabilities=top_probs,
        )

    preview_label, preview_conf, top_probs = _preview_predict_from_dataset(features)
    return PredictionResult(
        crop_key=preview_label,
        confidence=preview_conf,
        is_preview=True,
        model_name=model_name,
        note="Mode UI Preview: file model .pkl di model/artifacts/ belum tersedia.",
        top_probabilities=top_probs,
    )


def get_scaled_features_df(df: pd.DataFrame) -> pd.DataFrame | None:
    """Menerapkan minmax_scaler.pkl ke 7 fitur dataset untuk visualisasi normalisasi."""
    bundle = load_naive_bayes_bundle()
    if bundle is None:
        return None
    _, scaler, _ = bundle
    scaled_arr = scaler.transform(df[FEATURE_ORDER].to_numpy())
    scaled_df = pd.DataFrame(scaled_arr, columns=FEATURE_ORDER)
    if "label" in df.columns:
        scaled_df["label"] = df["label"].values
    return scaled_df


def get_gaussian_parameters() -> dict[str, Any] | None:
    """Mengambil parameter distribusi Gaussian (theta_ & var_) dari model terlatih."""
    bundle = load_naive_bayes_bundle()
    if bundle is None:
        return None
    model, scaler, encoder = bundle
    if not (hasattr(model, "theta_") and hasattr(model, "var_")):
        return None
    return {
        "classes": list(encoder.classes_),
        "features": FEATURE_ORDER,
        "theta": model.theta_,
        "var": model.var_,
        "data_min": scaler.data_min_,
        "data_max": scaler.data_max_,
    }


def load_evaluation_metrics() -> tuple[dict[str, Any] | None, bool]:
    """Memuat metrik evaluasi dari model/artifacts/evaluation_metrics.json jika tersedia."""
    metrics_path = ARTIFACTS_DIR / METRICS_FILENAME
    if not metrics_path.exists():
        return None, True
    with open(metrics_path, "r", encoding="utf-8") as file:
        return json.load(file), False


def get_confusion_matrix_image_path() -> str | None:
    """Mengembalikan path gambar Confusion Matrix terbaru jika tersedia."""
    image_path = ARTIFACTS_DIR / CONFUSION_MATRIX_FILENAME
    if image_path.exists():
        return str(image_path)
    return None
