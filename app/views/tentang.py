"""Halaman Tentang - Identitas Tim Kelompok Dainesooo, Dosen Pengampu, & Metodologi CRISP-DM."""

import html
import streamlit as st

LECTURER_NAME = "Rahman Indra Kesuma, S.Kom., M.Cs."
COURSE_NAME = "Mata Kuliah Machine Learning"

TEAM_MEMBERS = [
    {"initials": "HW", "name": "Habbi Widagdo", "nim": "123140204"},
    {"initials": "ZD", "name": "M. Zahran Dhiyaul Haq", "nim": "123140120"},
    {"initials": "RP", "name": "Rifka Priseilla Br Silitonga", "nim": "123140024"},
]

CRISP_DM_STEPS = [
    (
        "01",
        "Business Understanding",
        "Merumuskan sistem rekomendasi 22 jenis tanaman berbasis 7 parameter unsur hara tanah (N, P, K, pH) dan iklim (suhu, kelembapan, curah hujan).",
    ),
    (
        "02",
        "Data Understanding",
        "Memeriksa dimensi dataset (2.200 sampel, 8 kolom), kualitas data (0 missing value, 0 duplikat), keseimbangan 100 sampel per kelas, dan korelasi antar fitur.",
    ),
    (
        "03",
        "Data Preparation",
        "Inspeksi outlier IQR tanpa penghapusan global agar komoditas berkadar hara ekstrem alami tetap terjaga, tanpa SMOTE karena kelas sudah seimbang, LabelEncoder untuk 22 kelas, serta MinMaxScaler [0, 1] yang di-fit khusus pada data latih.",
    ),
    (
        "04",
        "Modeling",
        "Pembagian data latih (80% / 1.760 sampel) dan uji (20% / 440 sampel) secara terstratifikasi serta pelatihan algoritma Gaussian Naïve Bayes.",
    ),
    (
        "05",
        "Evaluation",
        "Evaluasi Akurasi, Presisi, Recall, F1-Score (weighted), Confusion Matrix 22 kelas, serta validasi silang Stratified k-Fold (k = 3 hingga 10) menggunakan Pipeline.",
    ),
    (
        "06",
        "Deployment",
        "Integrasi model dan hasil evaluasi ke antarmuka web Streamlit interaktif dengan prediksi probabilistik, analisis kecocokan parameter, ekspor riwayat PDF, visualisasi data, dan dashboard evaluasi.",
    ),
]


def render_tentang() -> None:
    """Menampilkan profil proyek, dosen pengampu, anggota kelompok, referensi, dan alur CRISP-DM."""
    st.markdown(
        '<div class="page-header">'
        '<span class="page-kicker">Profil Proyek &amp; Tim</span>'
        '<h1 class="page-title">Tentang <em>PlantClassifier</em></h1>'
        '<p class="page-lead">'
        'Aplikasi Sistem Rekomendasi Tanaman berbasis web untuk Tugas Besar Mata Kuliah '
        'Machine Learning oleh <strong>Kelompok Dainesooo</strong> (<em>by HabRaRif</em>), '
        'menggunakan algoritma <strong>Gaussian Naïve Bayes</strong> dan framework Streamlit.'
        '</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-head page-enter-d1">'
        '<p class="section-eyebrow">01 &mdash; Identitas Akademik</p>'
        '<h2 class="section-title">Dosen Pengampu &amp; Anggota Kelompok</h2>'
        '<p class="section-sub">Tim pengembang Kelompok Dainesooo (HabRaRif).</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="lecturer-card">'
        f'<div>'
        f'<p class="lecturer-role">Dosen Pengampu</p>'
        f'<p class="lecturer-name">{html.escape(LECTURER_NAME)}</p>'
        f'</div>'
        f'<span class="lecturer-course">{html.escape(COURSE_NAME)}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    member_cards: list[str] = []
    for idx, member in enumerate(TEAM_MEMBERS):
        delay = 0.08 + idx * 0.07
        member_cards.append(
            f'<div class="team-card" style="animation-delay: {delay:.2f}s;">'
            f'<div class="team-avatar">{html.escape(member["initials"])}</div>'
            f'<div>'
            f'<p class="team-name">{html.escape(member["name"])}</p>'
            f'<p class="team-nim">NIM {html.escape(member["nim"])}</p>'
            f'</div>'
            f'</div>'
        )
    st.markdown(f'<div class="team-grid">{"".join(member_cards)}</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-head page-enter-d2">'
        '<p class="section-eyebrow">02 &mdash; Landasan &amp; Arsitektur</p>'
        '<h2 class="section-title">Referensi Jurnal &amp; Struktur Proyek</h2>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="about-grid">'
        '<div class="about-card">'
        '<p class="about-card-kicker">Jurnal Acuan</p>'
        '<h3 class="about-card-title">Rujukan Penelitian Utama</h3>'
        '<p style="margin:0 0 0.55rem 0;"><strong>Judul:</strong> <em>Implementasi Naïve Bayes dan Decision Tree Untuk Klasifikasi Jenis Tanaman</em></p>'
        '<p style="margin:0 0 0.55rem 0;"><strong>Penulis:</strong> Roni, Asrul Abdullah, &amp; Rachmat Wahid Saleh Insani (2025)</p>'
        '<p style="margin:0 0 0.55rem 0;"><strong>Publikasi:</strong> Jurnal Tekno Insentif, Vol. 19 No. 2, Hal. 197&ndash;212</p>'
        '<p style="margin:0; color:#5A675F; font-size:0.85rem;">Proyek ini memfokuskan implementasi pada algoritma <strong>Gaussian Naïve Bayes</strong> sebagai model yang paling stabil dan andal untuk klasifikasi jenis tanaman.</p>'
        '</div>'
        '<div class="about-card">'
        '<p class="about-card-kicker">Arsitektur Modular</p>'
        '<h3 class="about-card-title">Pemisahan Lapisan Sistem</h3>'
        '<ul>'
        '<li><strong>Antarmuka Web (<code>app/</code>):</strong> Seluruh modul tampilan Streamlit (Beranda, Klasifikasi, Visualisasi, Evaluasi, Tentang), jembatan model, serta ekspor PDF riwayat prediksi.</li>'
        '<li><strong>Pipeline ML (<code>model/</code>):</strong> Modul pra-pemrosesan data, pelatihan Gaussian Naïve Bayes, evaluasi metrik &amp; <em>k-Fold CV</em> (k = 3&ndash;10), serta artefak model terlatih.</li>'
        '<li><strong>Dataset (<code>dataset/</code>):</strong> Data rekomendasi tanaman berisi 2.200 sampel, 7 fitur numerik, dan 22 kelas komoditas seimbang.</li>'
        '</ul>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-head page-enter-d3">'
        '<p class="section-eyebrow">03 &mdash; Alur Pengembangan</p>'
        '<h2 class="section-title">Tahapan Metodologi CRISP-DM</h2>'
        '<p class="section-sub">Alur kerja terstruktur dari pemahaman masalah hingga deployment aplikasi web.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    step_cards: list[str] = []
    for idx, (num, title, desc) in enumerate(CRISP_DM_STEPS):
        delay = 0.06 + idx * 0.05
        step_cards.append(
            f'<div class="crisp-step" style="animation-delay: {delay:.2f}s;">'
            f'<p class="crisp-num">TAHAP {html.escape(num)}</p>'
            f'<h3 class="crisp-title">{html.escape(title)}</h3>'
            f'<p class="crisp-desc">{html.escape(desc)}</p>'
            f'</div>'
        )
    st.markdown(f'<div class="crisp-grid">{"".join(step_cards)}</div>', unsafe_allow_html=True)
