"""Data Understanding & Data Preparation (CRISP-DM).

Tahap yang dipakai: cek kualitas data, label encoding, dan normalisasi MinMax.
(Tanpa penghapusan outlier dan tanpa SMOTE karena dataset sudah seimbang.)
"""

from pathlib import Path
from typing import Any

import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

from model import config


def load_dataset(csv_path: Path | str) -> pd.DataFrame:
    """Memuat dataset mentah dari file CSV."""
    return pd.read_csv(csv_path)


def check_data_quality(df: pd.DataFrame) -> dict[str, Any]:
    """Memeriksa missing values, duplikat, distribusi kelas, dan rentang nilai fitur."""
    class_counts = df[config.TARGET_COLUMN].value_counts()
    return {
        "n_rows": int(df.shape[0]),
        "n_columns": int(df.shape[1]),
        "total_missing": int(df.isnull().sum().sum()),
        "n_duplicates": int(df.duplicated().sum()),
        "n_classes": int(class_counts.shape[0]),
        "min_samples_per_class": int(class_counts.min()),
        "max_samples_per_class": int(class_counts.max()),
        "feature_ranges": {
            c: [float(df[c].min()), float(df[c].max())] for c in config.FEATURE_COLUMNS
        },
    }


def encode_labels(y: pd.Series) -> tuple[Any, Any]:
    """Mengonversi label kategorikal menjadi numerik. Mengembalikan (y_encoded, encoder)."""
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)
    return y_encoded, encoder


def scale_features_minmax(X_train: Any, X_test: Any | None = None) -> tuple[Any, Any, Any]:
    """Normalisasi ke [0, 1]. Scaler di-fit pada data latih saja.

    Return: (X_train_scaled, X_test_scaled atau None, scaler).
    """
    scaler = MinMaxScaler(feature_range=(0, 1))
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test) if X_test is not None else None
    return X_train_scaled, X_test_scaled, scaler