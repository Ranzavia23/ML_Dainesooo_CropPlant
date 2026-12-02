"""Template kosong modul Modeling & Serialisasi Model (CRISP-DM).

Isi fungsi-fungsi di bawah ini untuk melatih model Gaussian Naïve Bayes
dan Decision Tree (dengan GridSearchCV) lalu menyimpan file .pkl.
"""

from pathlib import Path
from typing import Any


def split_train_test(
    X: Any,
    y: Any,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[Any, Any, Any, Any]:
    """Membagi dataset menjadi data latih (80%) dan data uji (20%) secara stratified."""
    raise NotImplementedError("Implementasikan fungsi split_train_test().")


def train_naive_bayes(X_train: Any, y_train: Any) -> Any:
    """Melatih model klasifikasi Gaussian Naïve Bayes."""
    raise NotImplementedError("Implementasikan fungsi train_naive_bayes().")


def train_decision_tree(
    X_train: Any,
    y_train: Any,
    param_grid: dict[str, list[Any]] | None = None,
    cv: int = 5,
) -> Any:
    """Melatih model Decision Tree dengan hyperparameter tuning (GridSearchCV)."""
    raise NotImplementedError("Implementasikan fungsi train_decision_tree().")


def save_artifacts(artifacts: dict[str, Any], output_dir: Path | str) -> None:
    """Menyimpan model, scaler, dan label encoder ke format .pkl menggunakan pickle."""
    raise NotImplementedError("Implementasikan fungsi save_artifacts().")


def main() -> None:
    """Entry point orkestrasi training model (akan diisi saat tahap modeling)."""
    raise NotImplementedError("Lengkapi alur training utama di model/train.py.")


if __name__ == "__main__":
    main()
