"""Halaman Visualisasi Data - Eksplorasi Dataset Crop_recommendation.csv."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from app.utils.crop_catalog import DATASET_PATH


@st.cache_data
def _load_dataset_preview() -> pd.DataFrame | None:
    if not DATASET_PATH.exists():
        return None
    return pd.read_csv(DATASET_PATH)


def render_visualisasi() -> None:
    """Menampilkan visualisasi eksplorasi data (Heatmap, Boxplot, Distribusi Label)."""
    st.title("Visualisasi & Eksplorasi Data")
    st.write(
        "Visualisasi pola fitur tanah dan iklim berdasarkan dataset "
        "`dataset/Crop_recommendation.csv` (mengacu pada Gambar 2–6 di jurnal)."
    )

    df = _load_dataset_preview()
    if df is None:
        st.error("File `dataset/Crop_recommendation.csv` tidak ditemukan.")
        return

    feature_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Ringkasan Dataset",
            "Heatmap Korelasi",
            "Boxplot Outlier",
            "Distribusi Label",
        ]
    )

    with tab1:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Jumlah Sampel", f"{len(df):,}")
        c2.metric("Jumlah Fitur", "7")
        c3.metric("Jumlah Kelas Tanaman", str(df["label"].nunique()))
        c4.metric("Missing Values", str(int(df.isnull().sum().sum())))

        st.markdown("#### Sampel Data Awal")
        st.dataframe(df.head(10), width="stretch", hide_index=True)

        st.markdown("#### Statistik Deskriptif")
        st.dataframe(df[feature_cols].describe().round(2), width="stretch")

    with tab2:
        st.markdown("#### Heatmap Korelasi Antar Fitur Numerik")
        fig, ax = plt.subplots(figsize=(8.5, 6.2))
        corr = df[feature_cols].corr()
        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            center=0,
            square=True,
            linewidths=0.5,
            ax=ax,
        )
        ax.set_title("Korelasi Fitur Tanah & Iklim")
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    with tab3:
        st.markdown("#### Deteksi Outlier Menggunakan Boxplot")
        selected_features = st.multiselect(
            "Pilih fitur untuk inspeksi boxplot:",
            options=feature_cols,
            default=["P", "temperature"],
        )
        if not selected_features:
            st.info("Pilih minimal satu fitur untuk menampilkan boxplot.")
        else:
            fig, axes = plt.subplots(
                1,
                len(selected_features),
                figsize=(4.8 * len(selected_features), 4.5),
            )
            if len(selected_features) == 1:
                axes = [axes]
            for ax, col in zip(axes, selected_features):
                sns.boxplot(y=df[col], ax=ax, color="#4CAF50")
                ax.set_title(f"Boxplot {col}")
                ax.grid(axis="y", linestyle="--", alpha=0.4)
            plt.tight_layout()
            st.pyplot(fig, width="stretch")
            plt.close(fig)

        st.info(
            "Catatan: Grafik perbandingan **sebelum vs sesudah penghapusan outlier IQR** "
            "akan aktif setelah fungsi preprocessing pada folder `model/` diimplementasikan."
        )

    with tab4:
        st.markdown("#### Distribusi Jumlah Sampel per Jenis Tanaman")
        counts = df["label"].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(10, 4.6))
        sns.barplot(x=counts.index, y=counts.values, color="#388E3C", ax=ax)
        ax.set_xlabel("Label Tanaman")
        ax.set_ylabel("Jumlah Sampel")
        ax.set_title("Distribusi Kelas Dataset Mentah")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        st.info(
            "Catatan: Perbandingan distribusi kelas **sebelum vs sesudah SMOTE** "
            "disiapkan untuk terhubung dengan pipeline di folder `model/`."
        )
