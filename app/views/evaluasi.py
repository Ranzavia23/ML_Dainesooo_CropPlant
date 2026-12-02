"""Halaman Evaluasi Model - Perbandingan Naïve Bayes dan Decision Tree."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from app.utils.model_bridge import load_evaluation_metrics


def _render_waiting_state() -> None:
    """Menampilkan kerangka evaluasi saat model/ belum dilatih."""
    st.info(
        "⏳ **Menunggu Hasil Training (`model/`)**: File `model/artifacts/evaluation_metrics.json` "
        "belum tersedia karena modul di folder `model/` masih berupa template kosong. "
        "Struktur tabel dan grafik evaluasi sudah disiapkan di bawah ini."
    )

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-label">Akurasi Uji — Naïve Bayes</div>
                <p class="metric-value">—</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-label">Akurasi Uji — Decision Tree</div>
                <p class="metric-value">—</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("#### Kerangka Tabel Perbandingan Metrik (Data Latih & Data Uji)")
    skeleton_df = pd.DataFrame(
        [
            {"Model": "Naïve Bayes", "Data": "Latih", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
            {"Model": "Naïve Bayes", "Data": "Uji", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
            {"Model": "Decision Tree", "Data": "Latih", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
            {"Model": "Decision Tree", "Data": "Uji", "Akurasi": "-", "Presisi": "-", "Recall": "-", "F1-Score": "-"},
        ]
    )
    st.dataframe(skeleton_df, width="stretch", hide_index=True)

    st.markdown("#### Kerangka Tabel k-Fold Cross-Validation (k = 3, 5, 7, 9, 10)")
    cv_skeleton = pd.DataFrame(
        {"Fold (k)": [3, 5, 7, 9, 10], "Naïve Bayes": ["-", "-", "-", "-", "-"], "Decision Tree": ["-", "-", "-", "-", "-"]}
    )
    st.dataframe(cv_skeleton, width="stretch", hide_index=True)

    with st.expander("Referensi Benchmark Jurnal (Roni dkk., 2025)"):
        st.caption(
            "Angka berikut adalah hasil eksperimen pada naskah jurnal referensi "
            "(sebagai pembanding ketika modul `model/` sudah selesai dilatih):"
        )
        journal_df = pd.DataFrame(
            [
                {"Model": "Naïve Bayes", "Data": "Latih", "Akurasi": "95.25%", "Presisi": "95.56%", "Recall": "95.25%", "F1-Score": "95.25%"},
                {"Model": "Naïve Bayes", "Data": "Uji", "Akurasi": "95.32%", "Presisi": "95.43%", "Recall": "95.32%", "F1-Score": "95.30%"},
                {"Model": "Decision Tree", "Data": "Latih", "Akurasi": "97.95%", "Presisi": "98.02%", "Recall": "97.95%", "F1-Score": "97.97%"},
                {"Model": "Decision Tree", "Data": "Uji", "Akurasi": "91.57%", "Presisi": "92.14%", "Recall": "91.57%", "F1-Score": "91.76%"},
            ]
        )
        st.dataframe(journal_df, width="stretch", hide_index=True)


def render_evaluasi() -> None:
    """Menampilkan dashboard evaluasi model Naïve Bayes dan Decision Tree."""
    st.title("Evaluasi Kinerja Model")
    st.write(
        "Perbandingan performa algoritma **Gaussian Naïve Bayes** dan "
        "**Decision Tree** menggunakan *Confusion Matrix* dan *k-Fold Cross-Validation*."
    )

    metrics_data, is_waiting = load_evaluation_metrics()
    if is_waiting or metrics_data is None:
        _render_waiting_state()
        return

    # Tampilan otomatis ketika model/artifacts/evaluation_metrics.json sudah dihasilkan
    comparison_rows = metrics_data.get("comparison_table", [])
    if comparison_rows:
        st.markdown("#### Perbandingan Metrik Klasifikasi")
        st.dataframe(pd.DataFrame(comparison_rows), width="stretch", hide_index=True)

    cv_rows = metrics_data.get("cross_validation", [])
    if cv_rows:
        st.markdown("#### Hasil k-Fold Cross-Validation")
        cv_df = pd.DataFrame(cv_rows)
        st.dataframe(cv_df, width="stretch", hide_index=True)

        if {"Fold", "Naïve Bayes", "Decision Tree"}.issubset(cv_df.columns):
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(cv_df["Fold"], cv_df["Naïve Bayes"], marker="o", label="Naïve Bayes", color="#2E7D32")
            ax.plot(cv_df["Fold"], cv_df["Decision Tree"], marker="s", label="Decision Tree", color="#F59E0B")
            ax.set_xlabel("Nilai k-Fold")
            ax.set_ylabel("Akurasi (%)")
            ax.set_title("Stabilitas Akurasi Cross-Validation")
            ax.legend()
            ax.grid(True, linestyle="--", alpha=0.4)
            st.pyplot(fig, width="stretch")
            plt.close(fig)

    cm_dict = metrics_data.get("confusion_matrices", {})
    if cm_dict:
        st.markdown("#### Confusion Matrix Data Uji")
        cols = st.columns(len(cm_dict))
        for col, (name, matrix) in zip(cols, cm_dict.items()):
            with col:
                st.write(f"**{name}**")
                fig, ax = plt.subplots(figsize=(5.5, 4.5))
                sns.heatmap(matrix, cmap="Greens", ax=ax)
                ax.set_xlabel("Prediksi")
                ax.set_ylabel("Aktual")
                st.pyplot(fig, width="stretch")
                plt.close(fig)
