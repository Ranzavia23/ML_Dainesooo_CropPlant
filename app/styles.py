"""Styling CSS terpusat untuk antarmuka PlantClassifier."""

import streamlit as st


def inject_custom_css() -> None:
    """Menyuntikkan CSS kustom bertema hijau agrikultur ke aplikasi Streamlit."""
    st.markdown(
        """
        <style>
        /* Latar utama dan tipografi */
        .stApp {
            background-color: #FAFDF9;
            color: #1E293B;
        }

        /* Sidebar PlantClassifier */
        section[data-testid="stSidebar"] {
            background-color: #F4F9F4;
            border-right: 1px solid #DCEBDC;
        }

        .brand-box {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 0.4rem 0.2rem 0.9rem 0.2rem;
            border-bottom: 1px solid #DCEBDC;
            margin-bottom: 0.9rem;
        }
        .brand-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: #2E7D32;
            margin: 0;
            line-height: 1.2;
        }
        .brand-subtitle {
            font-size: 0.75rem;
            color: #558B2F;
            margin: 0;
        }
        .sidebar-section-label {
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #64748B;
            margin-bottom: 0.45rem;
        }

        /* Tombol navigasi sidebar */
        section[data-testid="stSidebar"] .stButton > button {
            width: 100%;
            justify-content: flex-start;
            text-align: left;
            border-radius: 10px;
            padding: 0.55rem 0.85rem;
            border: 1px solid transparent;
            font-weight: 500;
            transition: all 0.18s ease;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: #388E3C;
            color: #FFFFFF;
            border-color: #2E7D32;
            box-shadow: 0 2px 6px rgba(46, 125, 50, 0.22);
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
            background-color: transparent;
            color: #334155;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
            background-color: #E8F5E9;
            color: #1B5E20;
        }

        /* Hero Banner Halaman Beranda */
        .hero-card {
            background: linear-gradient(135deg, #F1F8E9 0%, #E8F5E9 60%, #DCEDC8 100%);
            border: 1px solid #C8E6C9;
            border-radius: 18px;
            padding: 1.75rem 2rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 14px rgba(46, 125, 50, 0.08);
        }
        .hero-badge {
            display: inline-block;
            background-color: #2E7D32;
            color: #FFFFFF;
            font-size: 0.78rem;
            font-weight: 600;
            padding: 0.28rem 0.85rem;
            border-radius: 999px;
            margin-bottom: 0.75rem;
        }
        .hero-title {
            font-size: 2rem;
            font-weight: 800;
            color: #1B5E20;
            margin: 0 0 0.5rem 0;
            line-height: 1.2;
        }
        .hero-desc {
            font-size: 1rem;
            color: #33691E;
            margin: 0;
            line-height: 1.55;
        }

        /* Kotak Tips & Info */
        .tip-box {
            background-color: #E8F5E9;
            border-left: 5px solid #43A047;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            color: #1B5E20;
            margin: 0.5rem 0 1.2rem 0;
        }
        .result-banner {
            background-color: #E8F5E9;
            border: 1px solid #A5D6A7;
            border-left: 6px solid #2E7D32;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            margin: 1rem 0;
        }
        .result-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #1B5E20;
            margin: 0;
        }
        .result-sub {
            font-size: 0.88rem;
            color: #33691E;
            margin: 0.25rem 0 0 0;
        }

        /* Kartu Tanaman */
        .crop-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 0.9rem 0.6rem;
            text-align: center;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
            margin-bottom: 0.75rem;
            transition: transform 0.15s ease, border-color 0.15s ease;
        }
        .crop-card:hover {
            transform: translateY(-2px);
            border-color: #81C784;
        }
        .crop-icon-wrap {
            width: 54px;
            height: 54px;
            margin: 0 auto 0.45rem auto;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.75rem;
        }
        .crop-name {
            font-size: 0.92rem;
            font-weight: 700;
            color: #1E293B;
            margin: 0;
        }
        .crop-en {
            font-size: 0.75rem;
            color: #64748B;
            margin: 0.1rem 0 0 0;
        }

        /* Kartu Metrik Evaluasi */
        .metric-card {
            background-color: #FFFFFF;
            border: 1px solid #DCEBDC;
            border-radius: 14px;
            padding: 1rem 1.15rem;
            box-shadow: 0 2px 8px rgba(46, 125, 50, 0.05);
        }
        .metric-label {
            font-size: 0.82rem;
            color: #64748B;
            margin-bottom: 0.2rem;
        }
        .metric-value {
            font-size: 1.55rem;
            font-weight: 800;
            color: #2E7D32;
            margin: 0;
        }

        /* Footer */
        .app-footer {
            margin-top: 2.5rem;
            padding-top: 1rem;
            border-top: 1px solid #E2E8F0;
            text-align: center;
            font-size: 0.82rem;
            color: #64748B;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
