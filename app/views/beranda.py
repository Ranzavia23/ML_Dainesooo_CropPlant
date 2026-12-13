"""Halaman Beranda (Home) - PlantClassifier berbasis Gaussian Naïve Bayes."""

import random
import streamlit as st

from app.utils.crop_catalog import (
    AGRICULTURE_TIPS,
    CROP_CATALOG,
    FEATURED_CROP_KEYS,
    get_crop_info,
    get_hero_svg,
)
from app.utils.model_bridge import artifacts_ready, load_evaluation_metrics


def _render_crop_grid(keys: list[str], columns_per_row: int = 5) -> None:
    """Merender kartu tanaman dalam grid responsif tanpa indentasi Markdown bermasalah."""
    for start in range(0, len(keys), columns_per_row):
        row_keys = keys[start : start + columns_per_row]
        cols = st.columns(columns_per_row)
        for col, key in zip(cols, row_keys):
            info = get_crop_info(key)
            with col:
                st.markdown(
                    f'<div class="crop-card">'
                    f'<div class="crop-icon-wrap" style="background-color: {info.bg_color};"><span>{info.emoji}</span></div>'
                    f'<p class="crop-name">{info.nama_id}</p>'
                    f'<p class="crop-en">{info.key}</p>'
                    f'</div>',
                    unsafe_allow_html=True,
                )


def _get_test_accuracy_label() -> str:
    """Mengambil akurasi uji Gaussian Naïve Bayes dari hasil evaluasi jika tersedia."""
    metrics, is_waiting = load_evaluation_metrics()
    if is_waiting or not metrics:
        return "—"
    for row in metrics.get("comparison_table", []):
        if str(row.get("Data", "")).lower() == "uji":
            return str(row.get("Akurasi", "—"))
    return "—"


def render_beranda() -> None:
    """Menampilkan halaman utama PlantClassifier."""
    hero_svg = get_hero_svg()
    hero_html = (
        '<div class="hero-card">'
        '<div class="hero-text">'
        '<span class="hero-badge">Selamat Datang</span>'
        '<h1 class="hero-title">Klasifikasi Tanaman Cerdas</h1>'
        '<p class="hero-desc">'
        'Sistem pendukung keputusan berbasis <strong>Gaussian Naïve Bayes</strong> untuk '
        'membantu menentukan jenis tanaman yang paling sesuai dengan kondisi tanah dan iklim lahan.'
        '</p>'
        '</div>'
        f'<div class="hero-visual">{hero_svg}</div>'
        '</div>'
    )
    st.markdown(hero_html, unsafe_allow_html=True)

    is_ready = artifacts_ready()
    status_dot = "status-dot" if is_ready else "status-dot status-dot-warn"
    status_text = "Aktif" if is_ready else "Preview"

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(
        f'<div class="metric-card">'
        f'<div class="metric-label">Status Model</div>'
        f'<p class="metric-value"><span class="{status_dot}"></span>{status_text}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )
    c2.markdown(
        '<div class="metric-card">'
        '<div class="metric-label">Algoritma</div>'
        '<p class="metric-value">Gaussian NB</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    c3.markdown(
        f'<div class="metric-card">'
        f'<div class="metric-label">Komoditas</div>'
        f'<p class="metric-value">{len(CROP_CATALOG)} Jenis</p>'
        f'</div>',
        unsafe_allow_html=True,
    )
    c4.markdown(
        f'<div class="metric-card">'
        f'<div class="metric-label">Akurasi Uji</div>'
        f'<p class="metric-value">{_get_test_accuracy_label()}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-head">'
        '<h2 class="section-title">Tentang Aplikasi Klasifikasi Tanaman</h2>'
        '<p class="section-sub">Berbasis Machine Learning — Gaussian Naïve Bayes</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.expander("Apa itu Aplikasi Klasifikasi Tanaman?", expanded=False):
        st.write(
            "PlantClassifier adalah aplikasi web pendukung keputusan yang menggunakan "
            "algoritma **Gaussian Naïve Bayes** untuk merekomendasikan jenis tanaman "
            "paling sesuai berdasarkan 7 parameter unsur hara tanah dan kondisi iklim."
        )

    with st.expander("Mengapa Menggunakan Aplikasi Ini?", expanded=False):
        st.write(
            "- Membantu mengurangi risiko salah pilih komoditas dibanding perkiraan tradisional.\n"
            "- Memberikan rekomendasi lengkap dengan probabilitas keyakinan secara cepat.\n"
            "- Menggunakan model **Gaussian Naïve Bayes** yang ringan, stabil, dan akurat pada data numerik."
        )

    with st.expander("Parameter yang Digunakan", expanded=False):
        st.markdown(
            """
            1. **Nitrogen (N)** — Kandungan unsur hara nitrogen dalam tanah (`mg/kg`).
            2. **Fosfor (P)** — Kandungan unsur hara fosfor dalam tanah (`mg/kg`).
            3. **Kalium (K)** — Kandungan unsur hara kalium dalam tanah (`mg/kg`).
            4. **pH Tanah** — Tingkat keasaman atau kebasaan tanah.
            5. **Suhu (°C)** — Rata-rata temperatur lingkungan di sekitar lahan.
            6. **Kelembapan Udara (%)** — Persentase kelembapan relatif udara.
            7. **Curah Hujan (mm/tahun)** — Intensitas curah hujan di area tanam.
            """
        )

    st.markdown(
        '<div class="section-head">'
        '<h2 class="section-title">Tips Pertanian Hari Ini</h2>'
        '</div>',
        unsafe_allow_html=True,
    )
    if "daily_tip" not in st.session_state:
        st.session_state["daily_tip"] = random.choice(AGRICULTURE_TIPS)

    tip_col, btn_col = st.columns([5.2, 1], vertical_alignment="center")
    with tip_col:
        st.markdown(
            f'<div class="tip-box">{st.session_state["daily_tip"]}</div>',
            unsafe_allow_html=True,
        )
    with btn_col:
        if st.button("Tips Lain", width="stretch"):
            other_tips = [t for t in AGRICULTURE_TIPS if t != st.session_state["daily_tip"]]
            st.session_state["daily_tip"] = random.choice(other_tips or AGRICULTURE_TIPS)
            st.rerun()

    remaining_keys = [k for k in CROP_CATALOG if k not in FEATURED_CROP_KEYS]
    st.markdown(
        f'<div class="section-head-flex">'
        f'<div><h2 class="section-title">Tanaman yang Didukung</h2>'
        f'<p class="section-sub">Cakupan komoditas pangan, hortikultura, dan perkebunan pada model.</p></div>'
        f'<span class="count-chip">{len(CROP_CATALOG)} Jenis Tanaman</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
    _render_crop_grid(FEATURED_CROP_KEYS, columns_per_row=5)

    with st.expander(f"Lihat seluruh jenis tanaman lainnya (+{len(remaining_keys)} komoditas)"):
        _render_crop_grid(remaining_keys, columns_per_row=4)
