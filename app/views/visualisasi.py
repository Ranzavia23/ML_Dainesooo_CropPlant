"""Halaman Visualisasi Data - Eksplorasi Dataset & Profil Gaussian Naïve Bayes."""

import html

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from app.utils.crop_catalog import DATASET_PATH, get_crop_info
from app.utils.model_bridge import (
    FEATURE_ORDER,
    get_gaussian_parameters,
    get_scaled_features_df,
)

PALETTE_LINES = ["#1B4332", "#C86428", "#2B6CB0", "#7C3AED", "#B83280", "#0D9488"]


@st.cache_data
def _load_dataset_preview() -> pd.DataFrame | None:
    if not DATASET_PATH.exists():
        return None
    return pd.read_csv(DATASET_PATH)


def _render_viz_header(kicker: str, title: str, caption: str) -> None:
    """Merender judul dan deskripsi visualisasi dengan animasi slide-in 1 detik."""
    st.markdown(
        f'<div class="viz-block">'
        f'<p class="viz-kicker">{kicker}</p>'
        f'<h3 class="viz-title">{title}</h3>'
        f'<p class="viz-caption">{caption}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _render_viz_card(label: str, paragraph: str) -> None:
    """Merender satu paragraf penjelasan analitik atau konsep dalam format card."""
    st.markdown(
        f'<div class="eval-card">'
        f'<p class="eval-card-label">{html.escape(label)}</p>'
        f'<p class="eval-card-text">{html.escape(paragraph)}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _style_figure(fig: plt.Figure, ax: plt.Axes) -> None:
    """Menyelaraskan tipografi dan grid grafik Matplotlib dengan tema PlantClassifier."""
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.title.set_color("#18221A")
    ax.title.set_fontweight("bold")
    ax.title.set_fontsize(11)
    ax.xaxis.label.set_color("#334155")
    ax.yaxis.label.set_color("#334155")
    ax.tick_params(colors="#475569", labelsize=9)
    sns.despine(ax=ax, top=True, right=True)


def render_visualisasi() -> None:
    """Menampilkan eksplorasi dataset, hasil normalisasi Min-Max, dan profil Gaussian NB."""
    st.markdown(
        '<div class="page-header">'
        '<span class="page-kicker">Eksplorasi &amp; Distribusi</span>'
        '<h1 class="page-title">Visualisasi <em>Data</em></h1>'
        '<p class="page-lead">'
        'Telusuri karakteristik tujuh parameter tanah dan iklim, perbandingan skala '
        'sebelum dan sesudah normalisasi, serta kurva probabilitas yang dipelajari '
        'model Gaussian Naïve Bayes.'
        '</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    df = _load_dataset_preview()
    if df is None:
        st.error("Dataset tanaman tidak ditemukan.")
        return

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Ringkasan Dataset",
            "Heatmap Korelasi",
            "Distribusi & Normalisasi",
            "Kelas & Profil Gaussian NB",
        ]
    )

    with tab1:
        _render_viz_header(
            "Gambaran Umum",
            "Struktur dan Kualitas Dataset",
            "Ringkasan dimensi data, kelengkapan nilai, dan statistik deskriptif dari 7 fitur numerik.",
        )

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Jumlah Sampel", f"{len(df):,}")
        c2.metric("Jumlah Fitur", str(len(FEATURE_ORDER)))
        c3.metric("Jumlah Komoditas", str(df["label"].nunique()))
        c4.metric(
            "Missing / Duplikat",
            f"{int(df.isnull().sum().sum())} / {int(df.duplicated().sum())}",
        )

        _render_viz_header(
            "Sampel Data",
            "Sepuluh Baris Pertama Dataset",
            "Contoh pasangan nilai parameter unsur hara tanah, iklim, dan label tanaman.",
        )
        st.dataframe(df.head(10), width="stretch", hide_index=True)

        _render_viz_header(
            "Statistik Deskriptif",
            "Rentang dan Sebaran Nilai Fitur",
            "Nilai minimum, kuartil, rata-rata, standar deviasi, dan maksimum setiap fitur.",
        )
        st.dataframe(df[FEATURE_ORDER].describe().round(2), width="stretch")

        _render_viz_card(
            "Analisis Statistik Deskriptif",
            "Tabel statistik deskriptif di atas menunjukkan bahwa seluruh 2.200 sampel memiliki perbedaan skala "
            "dan sebaran nilai yang sangat kontras antar tujuh parameter tanah maupun iklim. Fitur pH tanah berada "
            "pada rentang sempit (3,50–9,94 dengan rata-rata 6,47 dan standar deviasi 0,77), sedangkan curah hujan "
            "(20,21–298,56 mm; rata-rata 103,46) dan Kalium (5,00–205,00 mg/kg; median 32,00 namun maksimum 205,00) "
            "memiliki rentang jauh lebih lebar serta sebaran yang condong ke kanan akibat beberapa komoditas buah "
            "berkebutuhan mineral tinggi. Perbedaan besaran skala tersebut menjadi alasan utama diperlukannya "
            "normalisasi Min-Max ke rentang [0, 1] sebelum proses pelatihan model.",
        )

    with tab2:
        _render_viz_header(
            "Analisis Hubungan Fitur",
            "Heatmap Korelasi Antar Fitur Numerik",
            "Mengukur arah dan kekuatan hubungan linear antar parameter tanah dan iklim.",
        )
        fig, ax = plt.subplots(figsize=(8.6, 5.8))
        fig.patch.set_facecolor("#FFFFFF")
        corr = df[FEATURE_ORDER].corr()
        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="YlGnBu",
            center=0,
            square=True,
            linewidths=0.6,
            linecolor="#FFFFFF",
            cbar_kws={"shrink": 0.82},
            ax=ax,
        )
        ax.set_title("Matriks Korelasi Parameter Tanah & Iklim", pad=12, fontweight="bold", color="#18221A")
        ax.tick_params(colors="#334155", labelsize=9.5)
        plt.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        _render_viz_card(
            "Analisis & Konsep Heatmap Korelasi",
            "Heatmap korelasi Pearson di atas mengukur kekuatan dan arah hubungan linear antar fitur numerik pada "
            "skala -1 hingga +1. Terlihat bahwa Fosfor (P) dan Kalium (K) memiliki korelasi positif paling kuat "
            "(r = 0,74) karena komoditas tertentu seperti apel dan anggur sama-sama membutuhkan pasokan kedua unsur "
            "hara tersebut dalam jumlah tinggi, sementara Nitrogen (N) dan Fosfor (P) berkorelasi negatif lemah "
            "(r = -0,23). Sebagian besar pasangan fitur lainnya mencatat nilai korelasi mendekati nol (berkisar "
            "antara -0,17 hingga +0,21), sehingga gejala multikolinearitas sangat rendah dan selaras dengan "
            "asumsi independensi kondisional antar fitur pada algoritma Gaussian Naïve Bayes.",
        )

    with tab3:
        _render_viz_header(
            "Sebaran Nilai",
            "Perbandingan Fitur Mentah dan Hasil Normalisasi Min-Max",
            "Inspeksi rentang tiap fitur sebelum disetarakan ke skala [0, 1] oleh MinMaxScaler.",
        )
        selected_features = st.multiselect(
            "Pilih fitur untuk inspeksi boxplot data mentah:",
            options=FEATURE_ORDER,
            default=["P", "temperature", "rainfall"],
        )

        if not selected_features:
            st.info("Pilih minimal satu fitur untuk menampilkan boxplot.")
        else:
            fig, axes = plt.subplots(
                1,
                len(selected_features),
                figsize=(4.0 * len(selected_features), 4.0),
            )
            if len(selected_features) == 1:
                axes = [axes]
            for ax, col in zip(axes, selected_features):
                sns.boxplot(y=df[col], ax=ax, color="#2D6A4F", width=0.45, fliersize=3.5)
                ax.set_title(f"Fitur Mentah: {col}", pad=8)
                ax.grid(axis="y", linestyle="--", color="#E6E1D6", alpha=0.8)
                _style_figure(fig, ax)
            plt.tight_layout()
            st.pyplot(fig, width="stretch")
            plt.close(fig)

        scaled_df = get_scaled_features_df(df)
        if scaled_df is not None:
            _render_viz_header(
                "Tahap Preprocessing",
                "Distribusi Seluruh Fitur Setelah Normalisasi Min-Max [0, 1]",
                "Seluruh parameter kini berada pada skala seragam tanpa mengubah pola sebaran relatifnya.",
            )
            fig, ax = plt.subplots(figsize=(9.2, 4.1))
            sns.boxplot(data=scaled_df[FEATURE_ORDER], color="#1B4332", width=0.52, fliersize=3, ax=ax)
            ax.set_ylabel("Nilai Ternormalisasi")
            ax.set_title("Sebaran 7 Fitur pada Rentang [0, 1]", pad=10)
            ax.grid(axis="y", linestyle="--", color="#E6E1D6", alpha=0.8)
            _style_figure(fig, ax)
            plt.tight_layout()
            st.pyplot(fig, width="stretch")
            plt.close(fig)

        _render_viz_card(
            "Analisis Distribusi Fitur Mentah & Normalisasi Min-Max",
            "Perbandingan boxplot sebelum dan sesudah normalisasi memperlihatkan bagaimana MinMaxScaler menyetarakan "
            "seluruh fitur yang semula berskala sangat timpang—seperti pH (3,50–9,94), suhu (8,83–43,68 °C), hingga "
            "curah hujan (20,21–298,56 mm)—ke dalam rentang seragam [0, 1] tanpa mengubah bentuk sebaran maupun "
            "jarak relatif antar data. Titik pencilan (outlier) di atas batas kuartil pada fitur mentah maupun "
            "ternormalisasi (terutama pada Kalium dan Fosfor) sengaja tidak dihapus secara global karena nilai "
            "tinggi tersebut merupakan karakteristik alami komoditas spesifik seperti apel dan anggur, sehingga "
            "penghapusan global justru berisiko menghilangkan informasi kelas tanaman tersebut.",
        )

    with tab4:
        _render_viz_header(
            "Keseimbangan Kelas",
            "Distribusi Jumlah Sampel per Jenis Tanaman",
            "Setiap komoditas memiliki tepat 100 sampel sehingga tidak diperlukan oversampling SMOTE.",
        )
        counts = df["label"].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(10, 4.1))
        sns.barplot(x=counts.index, y=counts.values, color="#1B4332", ax=ax)
        ax.set_xlabel("Jenis Tanaman")
        ax.set_ylabel("Jumlah Sampel")
        ax.set_title("Distribusi 22 Komoditas (100 Sampel per Kelas)", pad=10)
        ax.set_ylim(0, 118)
        ax.grid(axis="y", linestyle="--", color="#E6E1D6", alpha=0.8)
        _style_figure(fig, ax)
        plt.xticks(rotation=42, ha="right")
        plt.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        gaussian_params = get_gaussian_parameters()
        if gaussian_params is not None:
            st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
            _render_viz_header(
                "Model Probabilistik",
                "Kurva Likelihood Gaussian Naïve Bayes per Komoditas",
                "Bandingkan kurva distribusi normal (rata-rata dan variansi ternormalisasi) yang dipelajari model untuk membedakan antar komoditas.",
            )

            col_f, col_c = st.columns([1, 2.2])
            with col_f:
                chosen_feature = st.selectbox("Pilih parameter:", options=FEATURE_ORDER, index=6)
            with col_c:
                default_crops = [
                    c for c in ["rice", "jute", "maize", "apple"] if c in gaussian_params["classes"]
                ]
                chosen_crops = st.multiselect(
                    "Pilih komoditas untuk dibandingkan:",
                    options=gaussian_params["classes"],
                    default=default_crops,
                )

            if chosen_crops:
                f_idx = FEATURE_ORDER.index(chosen_feature)
                x_grid = np.linspace(-0.05, 1.05, 320)
                fig, ax = plt.subplots(figsize=(9.2, 4.2))
                for idx, crop_key in enumerate(chosen_crops):
                    c_idx = gaussian_params["classes"].index(crop_key)
                    mu = float(gaussian_params["theta"][c_idx, f_idx])
                    var = float(gaussian_params["var"][c_idx, f_idx])
                    sigma = max(np.sqrt(var), 1e-4)
                    pdf = (1.0 / (sigma * np.sqrt(2.0 * np.pi))) * np.exp(
                        -0.5 * ((x_grid - mu) / sigma) ** 2
                    )
                    color = PALETTE_LINES[idx % len(PALETTE_LINES)]
                    crop_label = f"{get_crop_info(crop_key).nama_id} ({crop_key})"
                    ax.plot(x_grid, pdf, linewidth=2.2, color=color, label=crop_label)
                    ax.fill_between(x_grid, pdf, color=color, alpha=0.11)

                ax.set_xlabel(f"Nilai Ternormalisasi {chosen_feature} [0 – 1]")
                ax.set_ylabel("Densitas Probabilitas (PDF)")
                ax.set_title(f"Kurva Distribusi Gaussian — Parameter {chosen_feature}", pad=10)
                ax.grid(True, linestyle="--", color="#E2E8F0", alpha=0.8)
                ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#DCEBDC", fontsize=8.5)
                _style_figure(fig, ax)
                plt.tight_layout()
                st.pyplot(fig, width="stretch")
                plt.close(fig)

                crop_names_text = ", ".join(get_crop_info(c).nama_id for c in chosen_crops)
                _render_viz_card(
                    "Konsep & Analisis Kurva Likelihood Gaussian Naïve Bayes",
                    f"Kurva Probability Density Function (PDF) di atas merepresentasikan distribusi probabilitas "
                    f"bersyarat P(x | kelas) untuk parameter {chosen_feature} yang dipelajari model Gaussian Naïve Bayes "
                    f"dari rata-rata (μ) dan variansi (σ²) setiap komoditas pada skala ternormalisasi [0, 1] "
                    f"(saat ini menampilkan: {crop_names_text}). Puncak kurva yang tinggi dan sempit menandakan "
                    f"kebutuhan parameter yang sangat konsisten untuk tanaman tersebut, sedangkan kurva yang melebar "
                    f"menggambarkan toleransi rentang nilai yang lebih luas. Ketika dua komoditas memiliki kurva yang "
                    f"beririsan pada satu parameter, model menggabungkan perkalian nilai likelihood dari keenam "
                    f"parameter lainnya melalui Teorema Bayes untuk tetap menghasilkan prediksi kelas yang akurat.",
                )
            else:
                st.info("Pilih minimal satu komoditas untuk menampilkan kurva Gaussian.")
