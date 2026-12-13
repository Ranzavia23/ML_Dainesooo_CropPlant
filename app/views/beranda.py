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


def _render_unified_crop_grid(keys: list[str]) -> None:
    """Merender seluruh kartu tanaman dalam satu CSS Grid menyatu dengan animasi staggered."""
    cards: list[str] = []
    for idx, key in enumerate(keys):
        info = get_crop_info(key)
        delay = min(idx * 0.03, 0.45)
        cards.append(
            f'<div class="crop-card" style="animation-delay: {delay:.2f}s;">'
            f'<div class="crop-icon-wrap" style="background-color: {info.bg_color};"><span>{info.emoji}</span></div>'
            f'<p class="crop-name">{info.nama_id}</p>'
            f'<p class="crop-en">{info.key}</p>'
            f'</div>'
        )
    st.markdown(f'<div class="crop-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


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
    if "show_all_crops" not in st.session_state:
        st.session_state["show_all_crops"] = False

    hero_svg = get_hero_svg()
    hero_html = (
        '<div class="hero-card">'
        '<div class="hero-text">'
        '<span class="hero-eyebrow">Pertanian Presisi &middot; Gaussian Naïve Bayes</span>'
        '<h1 class="hero-title">Klasifikasi Tanaman <em>Cerdas</em></h1>'
        '<p class="hero-desc">'
        'Rekomendasi jenis komoditas berbasis probabilitas berdasarkan tujuh parameter '
        'unsur hara tanah dan kondisi iklim lahan secara cepat dan terukur.'
        '</p>'
        '</div>'
        f'<div class="hero-visual">{hero_svg}</div>'
        '</div>'
    )
    st.markdown(hero_html, unsafe_allow_html=True)

    cta_col1, cta_col2, _ = st.columns([1.45, 1.45, 3.1])
    with cta_col1:
        if st.button("Mulai Klasifikasi →", key="cta_klasifikasi", type="primary", width="stretch"):
            st.session_state["active_menu"] = "Klasifikasi"
            st.rerun()
    with cta_col2:
        if st.button("Eksplorasi Visualisasi", key="cta_visualisasi", width="stretch"):
            st.session_state["active_menu"] = "Visualisasi"
            st.rerun()

    is_ready = artifacts_ready()
    status_dot = "status-dot" if is_ready else "status-dot status-dot-warn"
    status_text = "Aktif" if is_ready else "Preview"

    stat_html = (
        '<div class="stat-strip">'
        '<div class="stat-cell">'
        '<div class="stat-label">Status Model</div>'
        f'<p class="stat-val"><span class="{status_dot}"></span>{status_text}</p>'
        '</div>'
        '<div class="stat-cell">'
        '<div class="stat-label">Algoritma</div>'
        '<p class="stat-val">Gaussian NB</p>'
        '</div>'
        '<div class="stat-cell">'
        '<div class="stat-label">Komoditas</div>'
        f'<p class="stat-val">{len(CROP_CATALOG)} Jenis</p>'
        '</div>'
        '<div class="stat-cell">'
        '<div class="stat-label">Akurasi Uji</div>'
        f'<p class="stat-val">{_get_test_accuracy_label()}</p>'
        '</div>'
        '</div>'
    )
    st.markdown(stat_html, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-head page-enter-d1">'
        '<p class="section-eyebrow">01 &mdash; Ringkasan Sistem</p>'
        '<h2 class="section-title">Tentang Aplikasi Klasifikasi Tanaman</h2>'
        '<p class="section-sub">Dirancang dengan pendekatan probabilistik Gaussian Naïve Bayes untuk data numerik tanah dan iklim.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.expander("Apa itu Aplikasi Klasifikasi Tanaman?", expanded=False):
        st.write(
            "PlantClassifier adalah sistem pendukung keputusan berbasis web yang menggunakan "
            "algoritma **Gaussian Naïve Bayes** untuk merekomendasikan jenis tanaman paling "
            "sesuai berdasarkan 7 parameter unsur hara tanah dan kondisi iklim."
        )

    with st.expander("Mengapa Menggunakan Aplikasi Ini?", expanded=False):
        st.write(
            "- Mengurangi risiko salah pilih komoditas dibanding perkiraan tradisional.\n"
            "- Memberikan rekomendasi lengkap dengan probabilitas keyakinan dan perbandingan profil ideal.\n"
            "- Menggunakan model **Gaussian Naïve Bayes** yang ringan, cepat, dan stabil pada data numerik."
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
        '<div class="section-head page-enter-d2">'
        '<p class="section-eyebrow">02 &mdash; Catatan Agronomi</p>'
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

    ordered_keys = list(FEATURED_CROP_KEYS) + [
        k for k in CROP_CATALOG if k not in FEATURED_CROP_KEYS
    ]
    show_all = bool(st.session_state["show_all_crops"])
    visible_keys = ordered_keys if show_all else ordered_keys[:10]

    st.markdown(
        f'<div class="section-head-flex page-enter-d3">'
        f'<div>'
        f'<p class="section-eyebrow">03 &mdash; Cakupan Komoditas</p>'
        f'<h2 class="section-title">Tanaman yang Didukung</h2>'
        f'<p class="section-sub">Menampilkan {len(visible_keys)} dari {len(ordered_keys)} jenis komoditas pangan, buah, dan perkebunan.</p>'
        f'</div>'
        f'<span class="count-chip">{len(ordered_keys)} Komoditas</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    _render_unified_crop_grid(visible_keys)

    _, toggle_col, _ = st.columns([2, 2.2, 2])
    with toggle_col:
        if not show_all:
            if st.button(
                f"Tampilkan Seluruhnya ({len(ordered_keys)} Tanaman)",
                key="btn_toggle_crops",
                width="stretch",
            ):
                st.session_state["show_all_crops"] = True
                st.rerun()
        else:
            if st.button(
                "Sembunyikan Lebih Sedikit",
                key="btn_toggle_crops",
                width="stretch",
            ):
                st.session_state["show_all_crops"] = False
                st.rerun()
