"""Template kosong modul Evaluation (CRISP-DM).

Isi fungsi-fungsi di bawah ini untuk menghitung Confusion Matrix,
metrik klasifikasi, serta k-Fold Cross-Validation.
"""

from pathlib import Path
from typing import Any, Sequence


def compute_classification_metrics(y_true: Any, y_pred: Any) -> dict[str, Any]:
    """Menghitung Accuracy, Precision, Recall, F1-Score, dan Confusion Matrix."""
    raise NotImplementedError("Implementasikan fungsi compute_classification_metrics().")


def run_kfold_cross_validation(
    model: Any,
    X: Any,
    y: Any,
    k_values: Sequence[int] = (3, 5, 7, 9, 10),
) -> dict[int, float]:
    """Menjalankan k-Fold Cross-Validation untuk berbagai variasi nilai k."""
    raise NotImplementedError("Implementasikan fungsi run_kfold_cross_validation().")


def export_evaluation_summary(results: dict[str, Any], output_path: Path | str) -> None:
    """Menyimpan hasil evaluasi model ke JSON agar dapat dibaca oleh aplikasi Streamlit."""
    raise NotImplementedError("Implementasikan fungsi export_evaluation_summary().")
