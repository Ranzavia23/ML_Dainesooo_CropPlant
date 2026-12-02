"""Halaman Tentang - Informasi Proyek Kelompok Dainesooo dan Referensi Jurnal."""

import streamlit as st


def render_tentang() -> None:
    """Menampilkan informasi proyek, metodologi CRISP-DM, dan arsitektur folder."""
    st.title("Tentang PlantClassifier")
    st.write(
        "Aplikasi ini dikembangkan sebagai bagian dari Tugas Besar Machine Learning "
        "oleh **Kelompok Dainesooo**, mereplikasi penelitian klasifikasi jenis tanaman "
        "berbasis parameter tanah dan iklim."
    )

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("#### Rujukan Jurnal Utama")
        st.info(
            "**Judul**: *Implementasi Naïve Bayes dan Decision Tree Untuk Klasifikasi Jenis Tanaman*\n\n"
            "**Penulis**: Roni, Asrul Abdullah, Rachmat Wahid Saleh Insani (2025)\n\n"
            "**Publikasi**: Jurnal Tekno Insentif, Vol. 19 No. 2, Halaman 197–212"
        )

    with col2:
        st.markdown("#### Pemisahan Arsitektur Proyek")
        st.success(
            "- **`app/`**: Seluruh modul antarmuka web Streamlit (`PlantClassifier`).\n"
            "- **`model/`**: Modul Machine Learning (template CRISP-DM untuk training & `.pkl`).\n"
            "- **`dataset/`**: Sumber data `Crop_recommendation.csv` (2.200 sampel, 22 tanaman)."
        )

    st.markdown("#### Tahapan Metodologi CRISP-DM")
    steps = [
        ("1. Business Understanding", "Merumuskan rekomendasi tanaman berbasis parameter N, P, K, suhu, kelembapan, pH, dan curah hujan."),
        ("2. Data Understanding", "Eksplorasi struktur, statistik, dan korelasi dataset 2.200 baris."),
        ("3. Data Preparation", "Pembersihan data, penanganan outlier (IQR), balancing kelas (SMOTE), encoding, dan MinMaxScaler."),
        ("4. Modeling", "Pelatihan algoritma Gaussian Naïve Bayes dan Decision Tree (GridSearchCV)."),
        ("5. Evaluation", "Pengujian dengan Confusion Matrix dan k-Fold Cross-Validation (k = 3, 5, 7, 9, 10)."),
        ("6. Deployment", "Integrasi model `.pkl` ke antarmuka web interaktif berbasis Streamlit."),
    ]
    for title, desc in steps:
        st.markdown(f"- **{title}**: {desc}")
