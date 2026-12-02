"""Template kosong modul Data Understanding & Data Preparation (CRISP-DM).

Isi fungsi-fungsi pada modul ini saat kelompok mulai mengimplementasikan
pipeline preprocessing dari dataset Crop_recommendation.csv.
"""

from pathlib import Path
from typing import Any, Iterable

import pandas as pd


def load_dataset(csv_path: Path | str) -> pd.DataFrame:
    """Memuat dataset mentah dari file CSV."""
    raise NotImplementedError("Implementasikan fungsi load_dataset().")


def check_missing_and_duplicates(df: pd.DataFrame) -> dict[str, Any]:
    """Memeriksa jumlah missing values dan baris duplikat pada dataset."""
    raise NotImplementedError("Implementasikan fungsi check_missing_and_duplicates().")


def remove_outliers_iqr(df: pd.DataFrame, columns: Iterable[str]) -> pd.DataFrame:
    """Mendeteksi dan menghapus outlier menggunakan metode Interquartile Range (IQR)."""
    raise NotImplementedError("Implementasikan fungsi remove_outliers_iqr().")


def encode_labels(y: pd.Series) -> tuple[Any, Any]:
    """Mengonversi label kategorikal menjadi numerik menggunakan LabelEncoder."""
    raise NotImplementedError("Implementasikan fungsi encode_labels().")


def balance_classes_smote(X: Any, y: Any, random_state: int = 42) -> tuple[Any, Any]:
    """Menyeimbangkan distribusi kelas minoritas menggunakan metode SMOTE."""
    raise NotImplementedError("Implementasikan fungsi balance_classes_smote().")


def scale_features_minmax(X_train: Any, X_test: Any | None = None) -> tuple[Any, Any, Any]:
    """Menormalisasi fitur numerik ke rentang [0, 1] menggunakan MinMaxScaler."""
    raise NotImplementedError("Implementasikan fungsi scale_features_minmax().")
