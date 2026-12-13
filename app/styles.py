"""Styling CSS, tipografi editorial, dan animasi antarmuka PlantClassifier."""

import streamlit as st


def inject_custom_css() -> None:
    """Menyuntikkan tipografi, tema hijau agrikultur, dan animasi transisi."""
    st.markdown(
        """<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --pc-bg: #FAFDF9;
    --pc-surface: #FFFFFF;
    --pc-sidebar: #F1F8F1;
    --pc-border: #DCEBDC;
    --pc-border-subtle: #E6EFE6;
    --pc-primary: #2E7D32;
    --pc-primary-dark: #1B5E20;
    --pc-primary-soft: #E8F5E9;
    --pc-text: #18221A;
    --pc-muted: #546558;
    --pc-font: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

/* Tipografi & latar utama */
html, body, .stApp, [class*="css"] {
    font-family: var(--pc-font);
}
.stApp {
    background-color: var(--pc-bg);
    color: var(--pc-text);
}
header[data-testid="stHeader"] {
    background-color: var(--pc-bg);
    border-bottom: 1px solid var(--pc-border-subtle);
}
h1, h2, h3, h4 {
    font-family: var(--pc-font) !important;
    letter-spacing: -0.025em;
    color: var(--pc-text);
}

/* Sidebar PlantClassifier */
section[data-testid="stSidebar"] {
    background-color: var(--pc-sidebar);
    border-right: 1px solid var(--pc-border);
}
.brand-box {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0.4rem 0.2rem 0.95rem 0.2rem;
    border-bottom: 1px solid var(--pc-border);
    margin-bottom: 0.95rem;
}
.brand-title {
    font-size: 1.2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--pc-primary-dark);
    margin: 0;
    line-height: 1.2;
}
.brand-subtitle {
    font-size: 0.74rem;
    font-weight: 500;
    color: #4E7A52;
    margin: 0.1rem 0 0 0;
}
.sidebar-section-label {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #6B7E6E;
    margin-bottom: 0.5rem;
}

/* Tombol navigasi sidebar */
section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    justify-content: flex-start;
    text-align: left;
    border-radius: 10px;
    padding: 0.58rem 0.9rem;
    border: 1px solid transparent;
    font-weight: 600;
    font-size: 0.92rem;
    transition: all 0.18s ease;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"],
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background-color: var(--pc-primary);
    color: #FFFFFF;
    border-color: var(--pc-primary-dark);
    box-shadow: 0 2px 8px rgba(46, 125, 50, 0.22);
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] p,
section[data-testid="stSidebar"] .stButton > button[kind="primary"] p {
    color: #FFFFFF;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"],
section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    background-color: transparent;
    color: #2E3F31;
    border-color: transparent;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"]:hover,
section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background-color: #E3F3E4;
    color: var(--pc-primary-dark);
    border-color: #C8E6C9;
}

/* Header & Tipografi Halaman */
.page-header {
    margin-bottom: 1.35rem;
}
.page-kicker {
    display: inline-block;
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--pc-primary);
    margin-bottom: 0.35rem;
}
.page-title {
    font-size: 2.05rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--pc-text);
    margin: 0 0 0.4rem 0;
    line-height: 1.15;
}
.page-lead {
    font-size: 0.98rem;
    line-height: 1.62;
    color: var(--pc-muted);
    max-width: 68ch;
    margin: 0;
}

/* Section header rapi */
.section-head {
    margin: 1.75rem 0 0.9rem 0;
}
.section-head-flex {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin: 1.85rem 0 0.85rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid var(--pc-border-subtle);
}
.section-title {
    font-size: 1.25rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--pc-text);
    margin: 0;
}
.section-sub {
    font-size: 0.88rem;
    color: var(--pc-muted);
    margin: 0.2rem 0 0 0;
}
.count-chip {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--pc-primary-dark);
    background-color: var(--pc-primary-soft);
    border: 1px solid #C8E6C9;
    padding: 0.22rem 0.68rem;
    border-radius: 999px;
}

/* Hero Banner Beranda */
.hero-card {
    background: linear-gradient(135deg, #F2F9F0 0%, #E7F4E6 55%, #DCEDD9 100%);
    border: 1px solid #C8E2C6;
    border-radius: 20px;
    padding: 2rem 2.2rem;
    margin-bottom: 1.35rem;
    box-shadow: 0 6px 20px rgba(27, 94, 32, 0.06);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.75rem;
    flex-wrap: wrap;
}
.hero-text {
    flex: 1.65 1 320px;
}
.hero-visual {
    flex: 1 1 220px;
    max-width: 270px;
    margin: 0 auto;
}
.hero-badge {
    display: inline-block;
    background-color: var(--pc-primary);
    color: #FFFFFF;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    margin-bottom: 0.85rem;
}
.hero-title {
    font-size: 2.15rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: #15431A;
    margin: 0 0 0.6rem 0;
    line-height: 1.15;
}
.hero-desc {
    font-size: 0.98rem;
    color: #2E5732;
    margin: 0;
    line-height: 1.65;
    max-width: 54ch;
}

/* Kartu Metrik Beranda */
.metric-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 14px;
    padding: 0.95rem 1.15rem;
    box-shadow: 0 2px 8px rgba(27, 94, 32, 0.04);
    margin-bottom: 0.75rem;
}
.metric-label {
    font-size: 0.76rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--pc-muted);
    margin-bottom: 0.3rem;
}
.metric-value {
    font-size: 1.32rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary-dark);
    margin: 0;
    display: flex;
    align-items: center;
    gap: 0.45rem;
}

/* Status dot & pill model aktif */
.status-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background-color: #2E7D32;
    display: inline-block;
    box-shadow: 0 0 0 3px rgba(46, 125, 50, 0.18);
    animation: pulseDot 2.2s infinite ease-in-out;
}
.status-dot-warn {
    background-color: #D97706;
    box-shadow: 0 0 0 3px rgba(217, 119, 6, 0.2);
}
.model-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    background-color: var(--pc-surface);
    border: 1px solid #C8E6C9;
    color: var(--pc-primary-dark);
    font-size: 0.84rem;
    font-weight: 600;
    padding: 0.38rem 0.9rem;
    border-radius: 999px;
    margin: 0.15rem 0 1.1rem 0;
    box-shadow: 0 1px 4px rgba(27, 94, 32, 0.05);
}
.model-pill-warn {
    background-color: #FFFBEB;
    border-color: #FCD34D;
    color: #92400E;
}

/* Panel Form & Indikator Kondisi Lingkungan (Klasifikasi) */
.form-section-title {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--pc-primary);
    margin: 0 0 0.75rem 0;
    padding-bottom: 0.4rem;
    border-bottom: 1px solid var(--pc-border-subtle);
}
.env-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 0.35rem 0 1rem 0;
}
.env-chip {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 10px;
    padding: 0.4rem 0.75rem;
    font-size: 0.81rem;
    color: var(--pc-muted);
    font-variant-numeric: tabular-nums;
}
.env-chip strong {
    color: var(--pc-text);
    font-weight: 700;
}

/* Kotak Tips */
.tip-box {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-primary);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    color: #243827;
    font-size: 0.94rem;
    line-height: 1.55;
    box-shadow: 0 2px 6px rgba(27, 94, 32, 0.03);
}

/* Kartu Hasil Prediksi + Animasi Masuk */
.result-shell {
    background-color: var(--pc-surface);
    border: 1px solid #B9DFBA;
    border-radius: 16px;
    padding: 1.35rem 1.5rem;
    margin: 1.2rem 0 1.4rem 0;
    box-shadow: 0 10px 26px rgba(27, 94, 32, 0.08);
    animation: predReveal 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.result-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
    padding-bottom: 1rem;
    border-bottom: 1px solid var(--pc-border-subtle);
    margin-bottom: 1rem;
}
.result-kicker {
    font-size: 0.73rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--pc-primary);
    margin: 0 0 0.25rem 0;
}
.result-crop-heading {
    font-size: 1.65rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: var(--pc-text);
    margin: 0;
    line-height: 1.2;
}
.result-crop-key {
    font-size: 0.9rem;
    font-weight: 500;
    color: var(--pc-muted);
    margin-left: 0.35rem;
}
.confidence-badge {
    background-color: var(--pc-primary-soft);
    border: 1px solid #B7DFBA;
    border-radius: 12px;
    padding: 0.55rem 0.95rem;
    text-align: right;
    animation: popScale 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.15s both;
}
.confidence-label {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--pc-muted);
}
.confidence-num {
    font-size: 1.3rem;
    font-weight: 800;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary-dark);
}
.result-body {
    display: flex;
    align-items: flex-start;
    gap: 1.25rem;
    flex-wrap: wrap;
}
.result-summary {
    flex: 1 1 240px;
}
.result-probs {
    flex: 1.35 1 280px;
}
.prob-heading {
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--pc-muted);
    margin: 0 0 0.6rem 0;
}
.prob-item {
    margin-bottom: 0.6rem;
}
.prob-meta {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 0.86rem;
    margin-bottom: 0.25rem;
}
.prob-name {
    font-weight: 600;
    color: var(--pc-text);
}
.prob-code {
    color: var(--pc-muted);
    font-size: 0.78rem;
    margin-left: 0.25rem;
}
.prob-pct {
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary-dark);
}
.prob-track {
    width: 100%;
    height: 8px;
    background-color: #EAF3EA;
    border-radius: 999px;
    overflow: hidden;
}
.prob-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #43A047, #2E7D32);
    transform-origin: left center;
    animation: growBar 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.12s both;
}
.prob-fill-muted {
    background: linear-gradient(90deg, #9CCC9E, #81B684);
}

/* Kartu Tanaman */
.crop-card {
    background-color: var(--pc-surface);
    border: 1px solid #E2ECE2;
    border-radius: 14px;
    padding: 0.95rem 0.65rem;
    text-align: center;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
    margin-bottom: 0.75rem;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
}
.crop-card:hover {
    transform: translateY(-2px);
    border-color: #81C784;
    box-shadow: 0 6px 14px rgba(46, 125, 50, 0.08);
}
.crop-icon-wrap {
    width: 52px;
    height: 52px;
    margin: 0 auto 0.5rem auto;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.65rem;
}
.crop-name {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--pc-text);
    margin: 0;
}
.crop-en {
    font-size: 0.74rem;
    color: var(--pc-muted);
    margin: 0.14rem 0 0 0;
}

/* Visualisasi: Tipografi & Animasi Slide-In (~1 detik) */
.viz-block {
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.viz-kicker {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--pc-primary);
    margin: 0.25rem 0 0.2rem 0;
}
.viz-title {
    font-size: 1.22rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--pc-text);
    margin: 0 0 0.3rem 0;
}
.viz-caption {
    font-size: 0.9rem;
    line-height: 1.55;
    color: var(--pc-muted);
    margin: 0 0 0.85rem 0;
    max-width: 72ch;
}
.viz-note {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-primary);
    border-radius: 10px;
    padding: 0.85rem 1.05rem;
    font-size: 0.88rem;
    line-height: 1.55;
    color: #2B402E;
    margin: 0.75rem 0 0.4rem 0;
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) 0.12s both;
}

/* Animasi slide-in 1 detik otomatis untuk tiap plot & tabel di dalam panel tab */
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stFullScreenFrame"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stPyplotGlobalUse"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stImage"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stDataFrame"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stMetric"] {
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Footer */
.app-footer {
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid var(--pc-border-subtle);
    text-align: center;
    font-size: 0.8rem;
    color: var(--pc-muted);
}

/* Keyframes */
@keyframes pulseDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.18); opacity: 0.78; }
}
@keyframes predReveal {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes popScale {
    from { opacity: 0; transform: scale(0.92); }
    to { opacity: 1; transform: scale(1); }
}
@keyframes growBar {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}
@keyframes vizSlideIn {
    from { opacity: 0; transform: translateX(-20px); }
    to { opacity: 1; transform: translateX(0); }
}

@media (prefers-reduced-motion: reduce) {
    .result-shell, .confidence-badge, .prob-fill, .viz-block, .viz-note,
    .status-dot,
    div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stPyplotGlobalUse"],
    div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stImage"],
    div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stDataFrame"],
    div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stMetric"] {
        animation: none !important;
    }
}
</style>""",
        unsafe_allow_html=True,
    )
