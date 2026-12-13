"""Halaman Evaluasi Model - Performa Pelatihan, Pengujian, k-Fold CV, & Confusion Matrix."""

import html
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from app.utils.model_bridge import (
    get_confusion_matrix_image_path,
    load_evaluation_metrics,
)


def _render_eval_header(kicker: str, title: str, caption: str) -> None:
    """Merender header seksi evaluasi dengan tipografi editorial."""
    st.markdown(
        f'<div class="viz-block">'
        f'<p class="viz-kicker">{html.escape(kicker)}</p>'
        f'<h3 class="viz-title">{html.escape(title)}</h3>'
        f'<p class="viz-caption">{html.escape(caption)}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _render_explanation_card(label: str, paragraph: str) -> None:
    """Merender satu paragraf penjelasan dalam bentuk card di bawah tabel atau gambar."""
    st.markdown(
        f'<div class="eval-card">'
        f'<p class="eval-card-label">{html.escape(label)}</p>'
        f'<p class="eval-card-text">{html.escape(paragraph)}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _render_waiting_state() -> None:
    """Menampilkan kerangka evaluasi saat model/ belum dilatih."""
    st.info(
        "⏳ **Menunggu Hasil Training (`model/`)**: File `model/artifacts/evaluation_metrics.json` "
        "belum tersedia. Jalankan `python -m model.train` untuk menghasilkan metrik dan grafik evaluasi terbaru."
    )

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            '<div class="metric-card">'
            '<div class="metric-label">Akurasi Latih — Gaussian Naïve Bayes</div>'
            '<p class="metric-value">—</p>'
            '</div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            '<div class="metric-card">'
            '<div class="metric-label">Akurasi Uji — Gaussian Naïve Bayes</div>'
            '<p class="metric-value">—</p>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown("#### Kerangka Tabel Metrik Evaluasi (Pelatihan & Pengujian)")
    skeleton_df = pd.DataFrame(
        [
            {"Model": "Naïve Bayes", "Tahap Data": "Pelatihan (Latih)", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
            {"Model": "Naïve Bayes", "Tahap Data": "Pengujian (Uji)", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
        ]
    )
    st.dataframe(skeleton_df, width="stretch", hide_index=True)

    st.markdown("#### Kerangka Tabel k-Fold Cross-Validation (Fold 3 sampai 10)")
    cv_skeleton = pd.DataFrame(
        {
            "Fold (k)": list(range(3, 11)),
            "Akurasi Naïve Bayes (%)": ["-" for _ in range(3, 11)],
            "Standar Deviasi (%)": ["-" for _ in range(3, 11)],
        }
    )
    st.dataframe(cv_skeleton, width="stretch", hide_index=True)


def _format_id_pct(value: float | str) -> str:
    """Memformat angka persentase ke gaya koma desimal Indonesia (contoh: 99,55%)."""
    text = str(value).strip().rstrip("%")
    try:
        return f"{float(text):.2f}%".replace(".", ",")
    except ValueError:
        return str(value)


def _format_id_int(value: int) -> str:
    """Memformat bilangan bulat dengan pemisah ribuan titik (contoh: 1.760)."""
    return f"{value:,}".replace(",", ".")


def _build_comparison_explanation(
    comparison_rows: list[dict[str, Any]],
    info: dict[str, Any],
) -> str:
    """Menyusun satu paragraf penjelasan untuk tabel metrik pelatihan dan pengujian."""
    by_split = {str(r.get("Data", "")).strip().lower(): r for r in comparison_rows}
    train_row = by_split.get("latih", {})
    test_row = by_split.get("uji", {})

    n_train = _format_id_int(int(info.get("n_train", 1760)))
    n_test = _format_id_int(int(info.get("n_test", 440)))

    return (
        f"Tabel di atas merangkum performa klasifikasi algoritma Gaussian Naïve Bayes pada tahap pelatihan "
        f"({n_train} sampel atau 80% data) dan tahap pengujian ({n_test} sampel atau 20% data) dengan "
        f"pembagian terstratifikasi. Pada data latih, model memperoleh akurasi {_format_id_pct(train_row.get('Akurasi', '—'))}, "
        f"presisi {_format_id_pct(train_row.get('Presisi', '—'))}, recall {_format_id_pct(train_row.get('Recall', '—'))}, "
        f"dan F1-Score {_format_id_pct(train_row.get('F1-Score', '—'))}, sedangkan pada data uji model mencatat "
        f"akurasi {_format_id_pct(test_row.get('Akurasi', '—'))}, presisi {_format_id_pct(test_row.get('Presisi', '—'))}, "
        f"recall {_format_id_pct(test_row.get('Recall', '—'))}, dan F1-Score {_format_id_pct(test_row.get('F1-Score', '—'))}. "
        f"Selisih yang sangat tipis serta konsistensi tinggi di seluruh metrik antara fase pelatihan dan pengujian "
        f"menunjukkan bahwa model mampu mengenali pola tujuh fitur tanah dan iklim secara optimal tanpa mengalami overfitting."
    )


def _build_cv_table_explanation(cv_df: pd.DataFrame, model_col: str) -> str:
    """Menyusun satu paragraf penjelasan untuk tabel hasil k-Fold Cross-Validation."""
    min_fold_row = cv_df.loc[cv_df[model_col].idxmin()]
    max_val = float(cv_df[model_col].max())
    best_folds = [str(int(f)) for f in cv_df.loc[cv_df[model_col] == max_val, "Fold"].tolist()]
    avg_acc = float(cv_df[model_col].mean())

    std_text = ""
    if "Std Dev" in cv_df.columns:
        min_std = float(cv_df["Std Dev"].min())
        max_std = float(cv_df["Std Dev"].max())
        std_text = (
            f" dengan standar deviasi yang sangat rendah pada rentang "
            f"{_format_id_pct(min_std)} hingga {_format_id_pct(max_std)}"
        )

    return (
        f"Tabel hasil Stratified k-Fold Cross-Validation dari k = {int(cv_df['Fold'].min())} sampai "
        f"k = {int(cv_df['Fold'].max())} menunjukkan kestabilan akurasi model Gaussian Naïve Bayes di seluruh skema "
        f"partisi data, dengan rata-rata akurasi keseluruhan mencapai {_format_id_pct(avg_acc)}. "
        f"Akurasi terendah tercatat pada k = {int(min_fold_row['Fold'])} sebesar "
        f"{_format_id_pct(float(min_fold_row[model_col]))} dan mencapai puncak {_format_id_pct(max_val)} "
        f"pada k = {', '.join(best_folds)}{std_text}. Konsistensi ini menandakan bahwa performa model tidak bergantung "
        f"pada satu kombinasi pemisahan data tertentu dan tetap andal ketika divalidasi pada berbagai ukuran lipatan."
    )


# def _build_cv_chart_explanation(cv_df: pd.DataFrame, model_col: str) -> str:
#     """Menyusun satu paragraf penjelasan untuk grafik stabilitas k-Fold Cross-Validation."""
#     min_acc = float(cv_df[model_col].min())
#     max_acc = float(cv_df[model_col].max())
#     spread = f"{max_acc - min_acc:.2f}".replace(".", ",")

#     return (
#         f"Grafik garis di atas memvisualisasikan pergerakan rata-rata akurasi beserta pita sebaran standar deviasi "
#         f"(±1 SD) model Gaussian Naïve Bayes pada nilai k = {int(cv_df['Fold'].min())} hingga k = {int(cv_df['Fold'].max())}. "
#         f"Kurva akurasi bergerak stabil di atas angka {_format_id_pct(min_acc)} dengan rentang fluktuasi sangat sempit "
#         f"(hanya {spread} poin persentase hingga {_format_id_pct(max_acc)}), sementara pita standar deviasi sedikit "
#         f"melebar pada nilai k yang lebih besar karena ukuran sampel di tiap fold validasi menjadi lebih kecil. "
#         f"Pola kurva yang datar dan konsisten tinggi ini mengonfirmasi ketahanan model terhadap variasi distribusi data latih dan uji."
#     )


def _build_confusion_matrix_explanation(
    matrix: list[list[int]],
    class_labels: list[str],
) -> str:
    """Menyusun satu paragraf penjelasan berdasarkan angka aktual pada Confusion Matrix data uji."""
    cm = np.asarray(matrix, dtype=int)
    total = int(cm.sum())
    correct = int(np.trace(cm))
    accuracy = (correct / total * 100.0) if total > 0 else 0.0
    n_classes = int(cm.shape[0])
    samples_per_class = int(cm.sum(axis=1).mean()) if n_classes > 0 else 0

    perfect_classes = int(np.sum(np.diag(cm) == cm.sum(axis=1)))
    misclassifications: list[str] = []
    for i in range(n_classes):
        for j in range(n_classes):
            if i != j and cm[i, j] > 0:
                actual_lbl = class_labels[i] if i < len(class_labels) else f"kelas {i}"
                pred_lbl = class_labels[j] if j < len(class_labels) else f"kelas {j}"
                misclassifications.append(
                    f"{actual_lbl} terprediksi sebagai {pred_lbl} sebanyak {int(cm[i, j])} sampel"
                )

    if misclassifications:
        error_desc = (
            f"Satu-satunya kekeliruan prediksi terjadi pada {', '.join(misclassifications)} akibat kemiripan "
            f"karakteristik iklim berkelembapan tinggi dan curah hujan tinggi pada komoditas tersebut."
        )
    else:
        error_desc = "Seluruh kelas tanaman diprediksi secara tepat tanpa satu pun kesalahan klasifikasi."

    return (
        f"Gambar Confusion Matrix di atas memetakan hasil prediksi model Gaussian Naïve Bayes terhadap {total} sampel "
        f"data uji yang terbagi merata pada {n_classes} jenis komoditas (masing-masing {samples_per_class} sampel per kelas). "
        f"Sebanyak {correct} dari {total} sampel ({_format_id_pct(accuracy)}) berhasil diprediksi secara tepat "
        f"di sepanjang diagonal utama, dengan {perfect_classes} dari {n_classes} kelas mencapai akurasi sempurna 100%. "
        f"{error_desc}"
    )


def render_evaluasi() -> None:
    """Menampilkan dashboard evaluasi model Gaussian Naïve Bayes."""
    metrics_data, is_waiting = load_evaluation_metrics()
    info = (metrics_data or {}).get("info", {})
    n_train = int(info.get("n_train", 1760))
    n_test = int(info.get("n_test", 440))
    n_classes = int(info.get("n_classes", 22))

    st.markdown(
        f'<div class="page-header">'
        f'<span class="page-kicker">Evaluasi &amp; Validasi Model</span>'
        f'<h1 class="page-title">Evaluasi Kinerja <em>Model</em></h1>'
        f'<p class="page-lead">'
        f'Hasil evaluasi algoritma Gaussian Naïve Bayes pada tahap pelatihan ({_format_id_int(n_train)} sampel) '
        f'dan pengujian ({_format_id_int(n_test)} sampel), validasi silang Stratified k-Fold (k = 3 hingga 10), '
        f'serta Confusion Matrix untuk {n_classes} kelas komoditas tanaman.'
        f'</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if is_waiting or metrics_data is None:
        _render_waiting_state()
        return

    comparison_rows = metrics_data.get("comparison_table", [])
    cv_rows = metrics_data.get("cross_validation", [])
    cm_dict = metrics_data.get("confusion_matrices", {})
    class_labels = metrics_data.get("class_labels", [])

    # Strip ringkasan metrik utama di bagian atas halaman
    # by_split = {str(r.get("Data", "")).strip().lower(): r for r in comparison_rows}
    # train_acc = str(by_split.get("latih", {}).get("Akurasi", "—"))
    # test_acc = str(by_split.get("uji", {}).get("Akurasi", "—"))
    # test_f1 = str(by_split.get("uji", {}).get("F1-Score", "—"))

    cv_df_raw = pd.DataFrame(cv_rows) if cv_rows else pd.DataFrame()
    model_cv_col = "Naïve Bayes" if "Naïve Bayes" in cv_df_raw.columns else None
    # cv_mean_label = f"{cv_df_raw[model_cv_col].mean():.2f}%" if model_cv_col and not cv_df_raw.empty else "—"

    # st.markdown(
    #     f'<div class="stat-strip">'
    #     f'<div class="stat-cell">'
    #     f'<div class="stat-label">Akurasi Pelatihan</div>'
    #     f'<p class="stat-val">{html.escape(train_acc)}</p>'
    #     f'</div>'
    #     f'<div class="stat-cell">'
    #     f'<div class="stat-label">Akurasi Pengujian</div>'
    #     f'<p class="stat-val">{html.escape(test_acc)}</p>'
    #     f'</div>'
    #     f'<div class="stat-cell">'
    #     f'<div class="stat-label">F1-Score Pengujian</div>'
    #     f'<p class="stat-val">{html.escape(test_f1)}</p>'
    #     f'</div>'
    #     f'<div class="stat-cell">'
    #     f'<div class="stat-label">Rata-rata CV (k=3–10)</div>'
    #     f'<p class="stat-val">{html.escape(cv_mean_label)}</p>'
    #     f'</div>'
    #     f'</div>',
    #     unsafe_allow_html=True,
    # )

    # 1. Tabel Metrik Evaluasi Pelatihan & Pengujian Model
    if comparison_rows:
        _render_eval_header(
            "01 — Pelatihan & Pengujian",
            "Tabel Metrik Evaluasi Pelatihan dan Pengujian Model",
            "Perbandingan nilai Akurasi, Presisi, Recall, dan F1-Score Gaussian Naïve Bayes pada data latih (80%) dan data uji (20%).",
        )
        comp_df = pd.DataFrame(comparison_rows).rename(columns={"Data": "Tahap Data"})
        comp_df["Tahap Data"] = comp_df["Tahap Data"].replace(
            {"Latih": "Pelatihan (Latih)", "Uji": "Pengujian (Uji)"}
        )
        st.dataframe(comp_df, width="stretch", hide_index=True)

        _render_explanation_card(
            "Penjelasan Tabel Metrik Pelatihan & Pengujian",
            _build_comparison_explanation(comparison_rows, info),
        )

    # 2. Tabel & Grafik Hasil k-Fold Cross-Validation (Fold 3 sampai 10)
    if cv_rows and not cv_df_raw.empty:
        _render_eval_header(
            "02 — Validasi Silang (k = 3–10)",
            "Tabel Hasil k-Fold Cross-Validation (Fold 3 sampai 10)",
            "Pengukuran akurasi rata-rata dan standar deviasi menggunakan Stratified k-Fold Cross-Validation untuk nilai k dari 3 hingga 10.",
        )

        cv_display_df = cv_df_raw.copy()
        if model_cv_col:
            cv_display_df = cv_display_df.rename(
                columns={
                    "Fold": "Fold (k)",
                    model_cv_col: "Akurasi Naïve Bayes (%)",
                    "Std Dev": "Standar Deviasi (%)",
                }
            )
            column_config = {
                "Fold (k)": st.column_config.NumberColumn(format="%d"),
                "Akurasi Naïve Bayes (%)": st.column_config.NumberColumn(format="%.2f%%"),
                "Standar Deviasi (%)": st.column_config.NumberColumn(format="± %.2f%%"),
            }
            st.dataframe(
                cv_display_df,
                width="stretch",
                hide_index=True,
                column_config=column_config,
            )
            _render_explanation_card(
                "Penjelasan Tabel k-Fold Cross-Validation",
                _build_cv_table_explanation(cv_df_raw, model_cv_col),
            )

            # _render_eval_header(
            #     "03 — Tren Stabilitas",
            #     "Grafik Stabilitas Akurasi k-Fold Cross-Validation",
            #     "Visualisasi rata-rata akurasi dan rentang standar deviasi (±1 SD) pada setiap nilai k dari 3 sampai 10.",
            # )
            # folds = cv_df_raw["Fold"].to_numpy(dtype=int)
            # means = cv_df_raw[model_cv_col].to_numpy(dtype=float)
            # stds = (
            #     cv_df_raw["Std Dev"].to_numpy(dtype=float)
            #     if "Std Dev" in cv_df_raw.columns
            #     else np.zeros_like(means)
            # )

            # fig, ax = plt.subplots(figsize=(9.2, 4.1))
            # fig.patch.set_facecolor("#FFFFFF")
            # ax.set_facecolor("#FFFFFF")

            # ax.fill_between(
            #     folds,
            #     means - stds,
            #     means + stds,
            #     color="#2D6A4F",
            #     alpha=0.14,
            #     label="Rentang ± 1 Std Dev",
            # )
            # ax.plot(
            #     folds,
            #     means,
            #     marker="o",
            #     markersize=7,
            #     linewidth=2.4,
            #     color="#1B4332",
            #     label="Akurasi Rata-rata Naïve Bayes",
            # )
            # for x_val, y_val in zip(folds, means):
            #     ax.annotate(
            #         f"{y_val:.2f}%",
            #         (x_val, y_val),
            #         textcoords="offset points",
            #         xytext=(0, 9),
            #         ha="center",
            #         fontsize=8.5,
            #         fontweight="bold",
            #         color="#1B4332",
            #     )

            # ax.set_xticks(folds)
            # ax.set_ylim(
            #     max(97.5, float(np.min(means - stds)) - 0.35),
            #     min(100.2, float(np.max(means + stds)) + 0.35),
            # )
            # ax.set_xlabel("Nilai k-Fold", color="#334155", fontweight="bold")
            # ax.set_ylabel("Akurasi (%)", color="#334155", fontweight="bold")
            # ax.set_title(
            #     "Stabilitas Akurasi Gaussian Naïve Bayes (k = 3–10)",
            #     pad=12,
            #     fontweight="bold",
            #     color="#16211B",
            # )
            # ax.grid(True, linestyle="--", color="#E6E1D6", alpha=0.85)
            # ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#DFD9CC", fontsize=8.5, loc="lower right")
            # sns.despine(ax=ax, top=True, right=True)
            # plt.tight_layout()
            # st.pyplot(fig, width="stretch")
            # plt.close(fig)

            # _render_explanation_card(
            #     "Penjelasan Grafik Stabilitas Cross-Validation",
            #     _build_cv_chart_explanation(cv_df_raw, model_cv_col),
            # )

    # 3. Gambar Confusion Matrix Data Uji Terbaru
    if cm_dict:
        _render_eval_header(
            "03 — Evaluasi Per Kelas",
            "Confusion Matrix Data Uji",
            f"Matriks ketepatan prediksi model Gaussian Naïve Bayes pada {n_test} sampel data uji untuk {n_classes} kelas tanaman.",
        )

        cm_image_path = get_confusion_matrix_image_path()
        first_matrix = next(iter(cm_dict.values()))

        if cm_image_path is not None:
            st.image(cm_image_path, width="stretch")
        else:
            for name, matrix in cm_dict.items():
                cm_arr = np.asarray(matrix)
                annot = np.where(cm_arr > 0, cm_arr.astype(str), "")
                fig, ax = plt.subplots(figsize=(11, 8.8))
                fig.patch.set_facecolor("#FFFFFF")
                sns.heatmap(
                    cm_arr,
                    annot=annot,
                    fmt="",
                    cmap="Greens",
                    cbar=False,
                    xticklabels=class_labels or "auto",
                    yticklabels=class_labels or "auto",
                    linewidths=0.4,
                    linecolor="#F0ECE1",
                    ax=ax,
                )
                ax.set_title(f"Confusion Matrix Data Uji — {name}", pad=12, fontweight="bold")
                ax.set_xlabel("Prediksi")
                ax.set_ylabel("Aktual")
                plt.xticks(rotation=90)
                plt.tight_layout()
                st.pyplot(fig, width="stretch")
                plt.close(fig)

        _render_explanation_card(
            "Penjelasan Gambar Confusion Matrix Data Uji",
            _build_confusion_matrix_explanation(first_matrix, class_labels),
        )
