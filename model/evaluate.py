"""Evaluation (CRISP-DM): metrik klasifikasi, k-Fold CV, dan ekspor JSON untuk Streamlit."""

import json
from pathlib import Path
from typing import Any, Sequence

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score


def compute_classification_metrics(y_true: Any, y_pred: Any) -> dict[str, Any]:
    """Accuracy, Precision, Recall, F1 (weighted, dalam %) dan Confusion Matrix."""
    return {
        "Akurasi": accuracy_score(y_true, y_pred) * 100,
        "Presisi": precision_score(y_true, y_pred, average="weighted", zero_division=0) * 100,
        "Recall": recall_score(y_true, y_pred, average="weighted", zero_division=0) * 100,
        "F1-Score": f1_score(y_true, y_pred, average="weighted", zero_division=0) * 100,
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
    }


def run_kfold_cross_validation(
    model: Any,
    X: Any,
    y: Any,
    k_values: Sequence[int] = (3, 5, 7, 9, 10),
    random_state: int = 42,
) -> dict[int, dict[str, float]]:
    """Stratified k-Fold CV untuk tiap k. Return {k: {"mean": %, "std": %}}.

    `model` sebaiknya Pipeline (scaler + model) agar scaler di-fit ulang di setiap fold.
    """
    results: dict[int, dict[str, float]] = {}
    for k in k_values:
        cv = StratifiedKFold(n_splits=k, shuffle=True, random_state=random_state)
        scores = cross_val_score(model, X, y, cv=cv, scoring="accuracy")
        results[int(k)] = {
            "mean": float(np.mean(scores) * 100),
            "std": float(np.std(scores) * 100),
        }
    return results


def export_evaluation_summary(results: dict[str, Any], output_path: Path | str) -> None:
    """Menyimpan hasil evaluasi ke JSON (dibaca halaman Evaluasi di Streamlit)."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)