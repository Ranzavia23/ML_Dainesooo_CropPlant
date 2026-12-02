"""Entry point utama aplikasi Streamlit PlantClassifier.

Jalankan dari root workspace dengan perintah:
    streamlit run app/main.py
"""

import sys
from pathlib import Path

import streamlit as st

# Pastikan root proyek berada di sys.path agar import paket `app.*` selalu konsisten
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.styles import inject_custom_css
from app.views.beranda import render_beranda
from app.views.evaluasi import render_evaluasi
from app.views.klasifikasi import render_klasifikasi
from app.views.tentang import render_tentang
from app.views.visualisasi import render_visualisasi

MENU_ITEMS = [
    ("Beranda", "🏠"),
    ("Klasifikasi", "🌱"),
    ("Visualisasi", "📊"),
    ("Evaluasi", "📈"),
    ("Tentang", "ℹ️"),
]

PAGE_HANDLERS = {
    "Beranda": render_beranda,
    "Klasifikasi": render_klasifikasi,
    "Visualisasi": render_visualisasi,
    "Evaluasi": render_evaluasi,
    "Tentang": render_tentang,
}


def _render_sidebar() -> str:
    """Merender sidebar navigasi PlantClassifier dan mengembalikan menu aktif."""
    if "active_menu" not in st.session_state:
        st.session_state["active_menu"] = "Beranda"

    with st.sidebar:
        st.markdown(
            """
            <div class="brand-box">
                <div style="font-size: 1.8rem;">🌿</div>
                <div>
                    <p class="brand-title">PlantClassifier</p>
                    <p class="brand-subtitle">Kelompok Dainesooo</p>
                </div>
            </div>
            <div class="sidebar-section-label">Menu Utama</div>
            """,
            unsafe_allow_html=True,
        )

        for label, icon in MENU_ITEMS:
            is_active = st.session_state["active_menu"] == label
            if st.button(
                f"{icon}  {label}",
                key=f"nav_{label}",
                type="primary" if is_active else "secondary",
                width="stretch",
            ):
                st.session_state["active_menu"] = label
                st.rerun()

    return str(st.session_state["active_menu"])


def main() -> None:
    """Mengonfigurasi halaman dan merender menu yang dipilih."""
    st.set_page_config(
        page_title="PlantClassifier - Klasifikasi Tanaman Cerdas",
        page_icon="🌿",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_custom_css()

    active_menu = _render_sidebar()
    handler = PAGE_HANDLERS.get(active_menu, render_beranda)
    handler()

    st.markdown(
        '<div class="app-footer">Dikembangkan oleh Kelompok Dainesooo | Tugas Besar Machine Learning</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
