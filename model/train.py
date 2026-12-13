"""Modeling & Serialisasi Model (CRISP-DM) - Gaussian Naive Bayes.

Jalankan dari root proyek:
    python -m model.train
"""

import pickle
from pathlib import Path
from typing import Any

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler

from model import config
from model.evaluate import (
    compute_classification_metrics,
    export_evaluation_summary,
    run_kfold_cross_validation,
    save_confusion_matrix_figure,
)
from model.preprocessing import (
    check_data_quality,
    encode_labels,
    load_dataset,
    scale_features_minmax,
)

MODEL_NAME = "Naïve Bayes"


def split_train_test(
    X: Any,
    y: Any,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[Any, Any, Any, Any]:
    """Membagi dataset menjadi data latih (80%) dan data uji (20%) secara stratified."""
    return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)


def train_naive_bayes(X_train: Any, y_train: Any) -> Any:
    """Melatih model klasifikasi Gaussian Naive Bayes."""
    model = GaussianNB()
    model.fit(X_train, y_train)
    return model


def save_artifacts(artifacts: dict[str, Any], output_dir: Path | str) -> None:
    """Menyimpan objek ke .pkl. Key = nama file (tanpa ekstensi)."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, obj in artifacts.items():
        with open(output_dir / f"{name}.pkl", "wb") as f:
            pickle.dump(obj, f)


def main() -> None:
    """Alur: load -> cek data -> encode -> split -> scale -> latih -> evaluasi -> simpan."""
    # 1. Data understanding
    df = load_dataset(config.DATASET_PATH)
    info = check_data_quality(df)
    print(
        f"Data: {info['n_rows']} baris, {info['n_classes']} kelas "
        f"({info['min_samples_per_class']}-{info['max_samples_per_class']} sampel/kelas), "
        f"missing={info['total_missing']}, duplikat={info['n_duplicates']}"
    )

    # 2. Fitur (array polos agar cocok dengan model_bridge.py) dan label
    X = df[config.FEATURE_COLUMNS].to_numpy()
    y, label_encoder = encode_labels(df[config.TARGET_COLUMN])

    # 3. Split stratified 80:20
    X_train, X_test, y_train, y_test = split_train_test(
        X, y, config.TEST_SIZE, config.RANDOM_STATE
    )

    # 4. Normalisasi (scaler di-fit pada data latih saja)
    X_train_s, X_test_s, scaler = scale_features_minmax(X_train, X_test)

    # 5. Latih Gaussian Naive Bayes
    nb = train_naive_bayes(X_train_s, y_train)

    # 6. Evaluasi data latih vs data uji
    m_train = compute_classification_metrics(y_train, nb.predict(X_train_s))
    m_test = compute_classification_metrics(y_test, nb.predict(X_test_s))

    # 7. Cross-validation (Pipeline agar scaler di-fit ulang di tiap fold)
    cv = run_kfold_cross_validation(
        make_pipeline(MinMaxScaler(), GaussianNB()),
        X,
        y,
        config.KFOLD_VALUES,
        config.RANDOM_STATE,
    )

    # 8. Susun ringkasan untuk halaman Evaluasi Streamlit
    def fmt(m: dict[str, Any]) -> dict[str, str]:
        return {k: f"{m[k]:.2f}%" for k in ("Akurasi", "Presisi", "Recall", "F1-Score")}

    summary = {
        "comparison_table": [
            {"Model": MODEL_NAME, "Data": "Latih", **fmt(m_train)},
            {"Model": MODEL_NAME, "Data": "Uji", **fmt(m_test)},
        ],
        "cross_validation": [
            {"Fold": k, MODEL_NAME: round(v["mean"], 2), "Std Dev": round(v["std"], 2)}
            for k, v in cv.items()
        ],
        "confusion_matrices": {MODEL_NAME: m_test["confusion_matrix"]},
        "class_labels": list(label_encoder.classes_),
        "info": {
            "n_rows": info["n_rows"],
            "n_classes": info["n_classes"],
            "n_train": int(len(y_train)),
            "n_test": int(len(y_test)),
            "outlier_removal": False,
            "smote": False,
        },
    }

    # 9. Simpan artefak
    save_artifacts(
        {
            config.NAIVE_BAYES_MODEL_PATH.stem: nb,
            config.SCALER_PATH.stem: scaler,
            config.LABEL_ENCODER_PATH.stem: label_encoder,
        },
        config.ARTIFACTS_DIR,
    )
    export_evaluation_summary(summary, config.EVALUATION_METRICS_PATH)
    save_confusion_matrix_figure(
        m_test["confusion_matrix"],
        list(label_encoder.classes_),
        config.CONFUSION_MATRIX_PATH,
        model_name="Gaussian Naïve Bayes",
    )

    print(f"Latih: akurasi {m_train['Akurasi']:.2f}%")
    print(f"Uji  : akurasi {m_test['Akurasi']:.2f}% | F1 {m_test['F1-Score']:.2f}%")
    print("CV   :", {k: round(v["mean"], 2) for k, v in cv.items()})
    print(f"Artefak tersimpan di {config.ARTIFACTS_DIR}")


if __name__ == "__main__":
    main()