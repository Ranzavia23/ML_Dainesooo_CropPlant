"""Halaman Beranda (Home) - Replikasi Gambar 7 jurnal referensi."""

import random
import streamlit as st

from app.utils.crop_catalog import (
    AGRICULTURE_TIPS,
    CROP_CATALOG,
    FEATURED_CROP_KEYS,
    get_crop_info,
    get_hero_svg,
)


def _render_crop_grid(keys: list[str], columns_per_row: int = 5) -> None:
    """Merender kartu tanaman dalam grid responsif."""
    for start in range(0, len(keys), columns_per_row):
        row_keys = keys[start : start + columns_per_row]
        cols = st.columns(columns_per_row)
        for col, key in zip(cols, row_keys):
            info = get_crop_info(key)
            with col:
                st.markdown(
                    f"""
                    <div class="crop-card">
                        <div class="crop-icon-wrap" style="background-color: {info.bg_color};">
                            <span>{info.emoji}</span>
                        </div>
                        <p class="crop-name">{info.nama_id}</p>
                        <p class="crop-en">{info.key}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_beranda() -> None:
    """Menampilkan halaman utama PlantClassifier."""
    st.markdown('<div class="hero-card">', unsafe_allow_html=True)
    col_text, col_img = st.columns([1.65, 1.0], vertical_alignment="center")
    with col_text:
        st.markdown(
            """
            <span class="hero-badge">Selamat Datang</span>
            <h1 class="hero-title">"Klasifikasi Tanaman Cerdas"</h1>
            <p class="hero-desc">
                Membantu petani dan praktisi agrikultur menentukan jenis tanaman ideal
                berdasarkan kondisi tanah dan iklim secara interaktif.
            </p>
            """,
            unsafe_allow_html=True,
        )
    with col_img:
        st.markdown(get_hero_svg(), unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.subheader("Aplikasi Klasifikasi Tanaman")
    st.caption("Berbasis Machine Learning - Naïve Bayes & Decision Tree")

    with st.expander("Apa itu Aplikasi Klasifikasi Tanaman?", expanded=False):
        st.write(
            "PlantClassifier adalah sistem pendukung keputusan berbasis web yang "
            "memanfaatkan algoritma Machine Learning (**Gaussian Naïve Bayes** dan "
            "**Decision Tree**) untuk merekomendasikan jenis tanaman yang paling sesuai "
            "berdasarkan 7 parameter tanah dan iklim."
        )

    with st.expander("Mengapa Menggunakan Aplikasi Ini?", expanded=False):
        st.write(
            "- Mengurangi risiko salah pilih komoditas dibanding metode tradisional.\n"
            "- Memberikan rekomendasi berbasis data secara cepat dan interaktif.\n"
            "- Membandingkan performa dua algoritma klasifikasi yang ringan untuk web."
        )

    with st.expander("Parameter yang Digunakan", expanded=False):
        st.markdown(
            """
            1. **Nitrogen (N)** — Kandungan unsur hara nitrogen dalam tanah (`mg/kg`).
            2. **Fosfor (P)** — Kandungan unsur hara fosfor dalam tanah (`mg/kg`).
            3. **Kalium (K)** — Kandungan unsur hara kalium dalam tanah (`mg/kg`).
            4. **pH Tanah** — Tingkat keasaman/kebasaan tanah.
            5. **Suhu (°C)** — Rata-rata temperatur lingkungan sekitar lahan.
            6. **Kelembapan Udara (%)** — Persentase kelembapan relatif udara.
            7. **Curah Hujan (mm/tahun)** — Intensitas curah hujan di area tanam.
            """
        )

    st.markdown("### Tips Pertanian Hari Ini")
    if "daily_tip" not in st.session_state:
        st.session_state["daily_tip"] = random.choice(AGRICULTURE_TIPS)

    tip_col, btn_col = st.columns([5, 1], vertical_alignment="center")
    with tip_col:
        st.markdown(
            f'<div class="tip-box">🌱 {st.session_state["daily_tip"]}</div>',
            unsafe_allow_html=True,
        )
    with btn_col:
        if st.button("Tips Lain", width="stretch"):
            st.session_state["daily_tip"] = random.choice(AGRICULTURE_TIPS)
            st.rerun()

    st.markdown("### Contoh Tanaman yang Didukung")
    _render_crop_grid(FEATURED_CROP_KEYS, columns_per_row=5)

    with st.expander(f"Lihat seluruh {len(CROP_CATALOG)} jenis tanaman pada dataset"):
        _render_crop_grid(list(CROP_CATALOG.keys()), columns_per_row=5)
