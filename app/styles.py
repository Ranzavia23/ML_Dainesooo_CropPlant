"""Styling CSS, tipografi editorial botani (Fraunces + DM Sans + JetBrains Mono), dan animasi."""

import streamlit as st


def inject_custom_css() -> None:
    """Menyuntikkan sistem tipografi editorial, palet botani hangat, dan animasi slide-in."""
    st.markdown(
        """<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --pc-bg: #F7F5F0;
    --pc-surface: #FFFFFF;
    --pc-surface-warm: #FAF8F3;
    --pc-sidebar: #EFECE4;
    --pc-border: #DFD9CC;
    --pc-border-subtle: #EAE5DA;
    --pc-primary: #1B4332;
    --pc-primary-mid: #2D6A4F;
    --pc-primary-soft: #E9F2EC;
    --pc-accent: #C86428;
    --pc-accent-soft: #FBF1EA;
    --pc-text: #16211B;
    --pc-muted: #5A675F;
    --pc-font-display: 'Fraunces', Georgia, 'Times New Roman', serif;
    --pc-font-body: 'DM Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --pc-font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}

/* Tipografi & latar utama */
html, body, .stApp {
    font-family: var(--pc-font-body);
    background-color: var(--pc-bg);
    color: var(--pc-text);
    -webkit-font-smoothing: antialiased;
}
header[data-testid="stHeader"] {
    background-color: var(--pc-bg);
    border-bottom: 1px solid var(--pc-border-subtle);
}
h1, h2 {
    font-family: var(--pc-font-display) !important;
    letter-spacing: -0.02em;
    color: var(--pc-text);
}
h3, h4 {
    font-family: var(--pc-font-body) !important;
    letter-spacing: -0.015em;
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
    gap: 11px;
    padding: 0.45rem 0.2rem 1rem 0.2rem;
    border-bottom: 1px solid var(--pc-border);
    margin-bottom: 1rem;
}
.brand-title {
    font-family: var(--pc-font-display);
    font-size: 1.32rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--pc-primary);
    margin: 0;
    line-height: 1.15;
}
.brand-subtitle {
    font-family: var(--pc-font-mono);
    font-size: 0.69rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: var(--pc-muted);
    margin: 0.18rem 0 0 0;
}
.sidebar-section-label {
    font-family: var(--pc-font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #747E75;
    margin-bottom: 0.55rem;
}

/* Tombol navigasi sidebar */
section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    justify-content: flex-start;
    text-align: left;
    border-radius: 10px;
    padding: 0.58rem 0.9rem;
    border: 1px solid transparent;
    font-family: var(--pc-font-body);
    font-weight: 600;
    font-size: 0.92rem;
    transition: all 0.2s ease;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"],
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background-color: var(--pc-primary);
    color: #FAF8F3;
    border-color: var(--pc-primary);
    box-shadow: 0 3px 10px rgba(27, 67, 50, 0.2);
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] p,
section[data-testid="stSidebar"] .stButton > button[kind="primary"] p {
    color: #FAF8F3;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"],
section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    background-color: transparent;
    color: #2B3A30;
}
section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"]:hover,
section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background-color: #E4DFD4;
    color: var(--pc-primary);
}

/* Tombol konten utama agar terasa taktil */
div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-secondary"],
div[data-testid="stMain"] .stButton > button[kind="secondary"] {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    color: var(--pc-text);
    border-radius: 10px;
    font-weight: 500;
    transition: all 0.18s ease;
}
div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-secondary"]:hover,
div[data-testid="stMain"] .stButton > button[kind="secondary"]:hover {
    border-color: var(--pc-primary-mid);
    color: var(--pc-primary);
    background-color: var(--pc-surface-warm);
}
div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-primary"],
div[data-testid="stMain"] .stButton > button[kind="primary"] {
    background-color: var(--pc-primary);
    border-color: var(--pc-primary);
    color: #FAF8F3;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.55rem 1.25rem;
    box-shadow: 0 4px 12px rgba(27, 67, 50, 0.16);
    transition: all 0.18s ease;
}
div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-primary"]:hover,
div[data-testid="stMain"] .stButton > button[kind="primary"]:hover {
    background-color: #133225;
    transform: translateY(-1px);
}

/* Animasi Slide-In saat Halaman Dimuat */
.page-enter {
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.page-enter-d1 {
    animation: pageSlideIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.08s both;
}
.page-enter-d2 {
    animation: pageSlideIn 0.95s cubic-bezier(0.22, 1, 0.36, 1) 0.16s both;
}
.page-enter-d3 {
    animation: pageSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) 0.24s both;
}

/* Header Editorial Halaman */
.page-header {
    padding-bottom: 1.15rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid var(--pc-border);
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.page-kicker {
    display: inline-block;
    font-family: var(--pc-font-mono);
    font-size: 0.71rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: var(--pc-accent);
    margin-bottom: 0.4rem;
}
.page-title {
    font-family: var(--pc-font-display);
    font-size: 2.3rem;
    font-weight: 600;
    letter-spacing: -0.03em;
    color: var(--pc-text);
    margin: 0 0 0.45rem 0;
    line-height: 1.12;
}
.page-title em {
    font-style: italic;
    color: var(--pc-primary);
    font-weight: 600;
}
.page-lead {
    font-size: 0.98rem;
    line-height: 1.65;
    color: var(--pc-muted);
    max-width: 66ch;
    margin: 0;
}

/* Section Headers Editorial */
.section-head {
    margin: 2rem 0 0.85rem 0;
}
.section-head-flex {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin: 2.1rem 0 1rem 0;
    padding-bottom: 0.65rem;
    border-bottom: 1px solid var(--pc-border);
}
.section-eyebrow {
    font-family: var(--pc-font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--pc-accent);
    margin: 0 0 0.25rem 0;
}
.section-title {
    font-family: var(--pc-font-display);
    font-size: 1.48rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--pc-text);
    margin: 0;
    line-height: 1.2;
}
.section-sub {
    font-size: 0.9rem;
    color: var(--pc-muted);
    margin: 0.28rem 0 0 0;
}
.count-chip {
    font-family: var(--pc-font-mono);
    font-size: 0.73rem;
    font-weight: 600;
    color: var(--pc-primary);
    background-color: var(--pc-primary-soft);
    border: 1px solid #C8DDD0;
    padding: 0.26rem 0.72rem;
    border-radius: 999px;
}

/* Hero Banner Editorial (Beranda) */
.hero-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #F4F1E8 62%, #EAEFE8 100%);
    border: 1px solid var(--pc-border);
    border-radius: 20px;
    padding: 2.15rem 2.35rem;
    margin-bottom: 1rem;
    box-shadow: 0 10px 30px rgba(22, 33, 27, 0.05);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 2rem;
    flex-wrap: wrap;
    position: relative;
    overflow: hidden;
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.hero-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 4px;
    background: linear-gradient(90deg, var(--pc-primary) 0%, var(--pc-primary-mid) 65%, var(--pc-accent) 100%);
}
.hero-text {
    flex: 1.7 1 320px;
}
.hero-visual {
    flex: 1 1 230px;
    max-width: 285px;
    margin: 0 auto;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-family: var(--pc-font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--pc-accent);
    margin-bottom: 0.75rem;
}
.hero-title {
    font-family: var(--pc-font-display);
    font-size: 2.55rem;
    font-weight: 600;
    letter-spacing: -0.03em;
    color: var(--pc-text);
    margin: 0 0 0.75rem 0;
    line-height: 1.08;
}
.hero-title em {
    font-style: italic;
    color: var(--pc-primary);
}
.hero-desc {
    font-size: 1rem;
    color: #3F4E44;
    margin: 0;
    line-height: 1.68;
    max-width: 52ch;
}

/* Strip Metrik Editorial (4 Kolom) */
.stat-strip {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 16px;
    margin: 0.9rem 0 1.4rem 0;
    overflow: hidden;
    box-shadow: 0 2px 10px rgba(22, 33, 27, 0.03);
    animation: pageSlideIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.1s both;
}
.stat-cell {
    padding: 1.05rem 1.25rem;
    border-right: 1px solid var(--pc-border-subtle);
}
.stat-cell:last-child {
    border-right: none;
}
.stat-label {
    font-family: var(--pc-font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--pc-muted);
    margin-bottom: 0.38rem;
}
.stat-val {
    font-family: var(--pc-font-display);
    font-size: 1.48rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary);
    margin: 0;
    display: flex;
    align-items: center;
    gap: 0.45rem;
}
@media (max-width: 760px) {
    .stat-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .stat-cell:nth-child(2) {
        border-right: none;
    }
    .stat-cell:nth-child(1), .stat-cell:nth-child(2) {
        border-bottom: 1px solid var(--pc-border-subtle);
    }
}

/* Tetap kompatibel dengan halaman Evaluasi (.metric-card) */
.metric-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 14px;
    padding: 1rem 1.2rem;
    box-shadow: 0 2px 8px rgba(22, 33, 27, 0.04);
    margin-bottom: 0.75rem;
}
.metric-label {
    font-family: var(--pc-font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--pc-muted);
    margin-bottom: 0.25rem;
}
.metric-value {
    font-family: var(--pc-font-display);
    font-size: 1.5rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary);
    margin: 0;
}

/* Status dot & pill model aktif */
.status-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background-color: #2D6A4F;
    display: inline-block;
    box-shadow: 0 0 0 3px rgba(45, 106, 79, 0.18);
    animation: pulseDot 2.2s infinite ease-in-out;
}
.status-dot-warn {
    background-color: var(--pc-accent);
    box-shadow: 0 0 0 3px rgba(200, 100, 40, 0.2);
}
.model-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    color: var(--pc-primary);
    font-family: var(--pc-font-mono);
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    padding: 0.42rem 0.95rem;
    border-radius: 999px;
    margin: 0 0 1.2rem 0;
    box-shadow: 0 1px 4px rgba(22, 33, 27, 0.04);
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.06s both;
}
.model-pill-warn {
    background-color: var(--pc-accent-soft);
    border-color: #E7C3A8;
    color: #9A4818;
}

/* Form Klasifikasi & Live Env Chips */
.form-section-title {
    font-family: var(--pc-font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.11em;
    color: var(--pc-primary);
    margin: 0 0 0.8rem 0;
    padding-bottom: 0.45rem;
    border-bottom: 1px solid var(--pc-border);
}
.env-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
    margin: 0.5rem 0 1.15rem 0;
    animation: pageSlideIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.14s both;
}
.env-chip {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 10px;
    padding: 0.42rem 0.78rem;
    font-size: 0.8rem;
    color: var(--pc-muted);
    font-variant-numeric: tabular-nums;
}
.env-chip strong {
    color: var(--pc-text);
    font-weight: 600;
    font-family: var(--pc-font-mono);
    font-size: 0.77rem;
}

/* Kotak Tips */
.tip-box {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-accent);
    border-radius: 12px;
    padding: 1.05rem 1.3rem;
    color: #2A382F;
    font-size: 0.95rem;
    line-height: 1.62;
    font-style: italic;
    box-shadow: 0 2px 8px rgba(22, 33, 27, 0.03);
}

/* Grid Tanaman Unified (Beranda - Expand / Collapse menyatu) */
.crop-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 0.4rem 0 1.1rem 0;
}
@media (max-width: 960px) {
    .crop-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
}
@media (max-width: 600px) {
    .crop-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
.crop-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 14px;
    padding: 1rem 0.75rem 0.9rem 0.75rem;
    text-align: center;
    box-shadow: 0 2px 6px rgba(22, 33, 27, 0.03);
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    animation: cardReveal 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.crop-card:hover {
    transform: translateY(-3px);
    border-color: var(--pc-primary-mid);
    box-shadow: 0 8px 18px rgba(27, 67, 50, 0.08);
}
.crop-icon-wrap {
    width: 50px;
    height: 50px;
    margin: 0 auto 0.55rem auto;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.6rem;
}
.crop-name {
    font-family: var(--pc-font-display);
    font-size: 0.98rem;
    font-weight: 600;
    color: var(--pc-text);
    margin: 0;
    line-height: 1.25;
}
.crop-en {
    font-family: var(--pc-font-mono);
    font-size: 0.7rem;
    color: var(--pc-muted);
    margin: 0.2rem 0 0 0;
}

/* Kartu Hasil Prediksi + Animasi Masuk (Klasifikasi) */
.result-shell {
    background-color: var(--pc-surface);
    border: 1px solid #C4D9CC;
    border-top: 4px solid var(--pc-primary);
    border-radius: 16px;
    padding: 1.5rem 1.7rem;
    margin: 1.25rem 0 1.2rem 0;
    box-shadow: 0 12px 28px rgba(22, 33, 27, 0.07);
    animation: predReveal 0.7s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.result-top {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
    padding-bottom: 1.05rem;
    border-bottom: 1px solid var(--pc-border-subtle);
    margin-bottom: 1.1rem;
}
.result-kicker {
    font-family: var(--pc-font-mono);
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--pc-accent);
    margin: 0 0 0.3rem 0;
}
.result-crop-heading {
    font-family: var(--pc-font-display);
    font-size: 1.9rem;
    font-weight: 600;
    letter-spacing: -0.025em;
    color: var(--pc-text);
    margin: 0;
    line-height: 1.15;
}
.result-crop-key {
    font-family: var(--pc-font-mono);
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--pc-muted);
    margin-left: 0.45rem;
}
.confidence-badge {
    background-color: var(--pc-primary-soft);
    border: 1px solid #C2DACB;
    border-radius: 12px;
    padding: 0.55rem 1rem;
    text-align: right;
    animation: popScale 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.16s both;
}
.confidence-label {
    font-family: var(--pc-font-mono);
    font-size: 0.66rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--pc-muted);
}
.confidence-num {
    font-family: var(--pc-font-display);
    font-size: 1.45rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary);
}
.result-body {
    display: flex;
    align-items: flex-start;
    gap: 1.5rem;
    flex-wrap: wrap;
}
.result-summary {
    flex: 1 1 240px;
}
.result-probs {
    flex: 1.35 1 280px;
}
.prob-heading {
    font-family: var(--pc-font-mono);
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--pc-muted);
    margin: 0 0 0.65rem 0;
}
.prob-item {
    margin-bottom: 0.65rem;
}
.prob-meta {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 0.87rem;
    margin-bottom: 0.28rem;
}
.prob-name {
    font-weight: 600;
    color: var(--pc-text);
}
.prob-code {
    font-family: var(--pc-font-mono);
    color: var(--pc-muted);
    font-size: 0.74rem;
    margin-left: 0.3rem;
}
.prob-pct {
    font-family: var(--pc-font-mono);
    font-size: 0.82rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    color: var(--pc-primary);
}
.prob-track {
    width: 100%;
    height: 7px;
    background-color: #EBE7DC;
    border-radius: 999px;
    overflow: hidden;
}
.prob-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, var(--pc-primary-mid), var(--pc-primary));
    transform-origin: left center;
    animation: growBar 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.14s both;
}
.prob-fill-muted {
    background: linear-gradient(90deg, #B5C8BC, #89A896);
}

/* Visualisasi: Tipografi Editorial & Animasi Slide-In (1 detik) */
.viz-block {
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.viz-kicker {
    font-family: var(--pc-font-mono);
    font-size: 0.69rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--pc-accent);
    margin: 0.3rem 0 0.22rem 0;
}
.viz-title {
    font-family: var(--pc-font-display);
    font-size: 1.38rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--pc-text);
    margin: 0 0 0.3rem 0;
}
.viz-caption {
    font-size: 0.91rem;
    line-height: 1.6;
    color: var(--pc-muted);
    margin: 0 0 0.9rem 0;
    max-width: 72ch;
}
.viz-note {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-primary-mid);
    border-radius: 10px;
    padding: 0.9rem 1.15rem;
    font-size: 0.89rem;
    line-height: 1.6;
    color: #2A3930;
    margin: 0.8rem 0 0.45rem 0;
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) 0.1s both;
}

/* Kartu Penjelasan Halaman Evaluasi */
.eval-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-primary-mid);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin: 0.85rem 0 1.45rem 0;
    box-shadow: 0 2px 10px rgba(22, 33, 27, 0.035);
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) 0.1s both;
}
.eval-card-label {
    font-family: var(--pc-font-mono);
    font-size: 0.69rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.11em;
    color: var(--pc-accent);
    margin: 0 0 0.38rem 0;
}
.eval-card-text {
    font-size: 0.92rem;
    line-height: 1.65;
    color: #2A3930;
    margin: 0;
}

/* Kartu Halaman Tentang (Dosen, Tim, Info, & CRISP-DM) */
.lecturer-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #FAF8F3 100%);
    border: 1px solid var(--pc-border);
    border-left: 4px solid var(--pc-accent);
    border-radius: 14px;
    padding: 1.15rem 1.4rem;
    margin: 0.35rem 0 1rem 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
    box-shadow: 0 3px 12px rgba(22, 33, 27, 0.04);
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.06s both;
}
.lecturer-role {
    font-family: var(--pc-font-mono);
    font-size: 0.69rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--pc-accent);
    margin: 0 0 0.25rem 0;
}
.lecturer-name {
    font-family: var(--pc-font-display);
    font-size: 1.35rem;
    font-weight: 600;
    color: var(--pc-text);
    margin: 0;
}
.lecturer-course {
    font-family: var(--pc-font-mono);
    font-size: 0.75rem;
    color: var(--pc-primary);
    background-color: var(--pc-primary-soft);
    border: 1px solid #C8DDD0;
    padding: 0.3rem 0.78rem;
    border-radius: 999px;
}
.team-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.95rem;
    margin: 0.4rem 0 1.4rem 0;
}
@media (max-width: 760px) {
    .team-grid {
        grid-template-columns: 1fr;
    }
}
.team-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-top: 3px solid var(--pc-primary);
    border-radius: 14px;
    padding: 1.15rem 1.2rem;
    display: flex;
    align-items: center;
    gap: 0.95rem;
    box-shadow: 0 2px 8px rgba(22, 33, 27, 0.035);
    animation: cardReveal 0.75s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.team-avatar {
    width: 46px;
    height: 46px;
    flex-shrink: 0;
    border-radius: 12px;
    background-color: var(--pc-primary-soft);
    border: 1px solid #C8DDD0;
    color: var(--pc-primary);
    font-family: var(--pc-font-display);
    font-size: 1.05rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}
.team-name {
    font-family: var(--pc-font-display);
    font-size: 1.04rem;
    font-weight: 600;
    color: var(--pc-text);
    margin: 0 0 0.18rem 0;
    line-height: 1.25;
}
.team-nim {
    font-family: var(--pc-font-mono);
    font-size: 0.75rem;
    color: var(--pc-muted);
    margin: 0;
}
.about-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1rem;
    margin: 0.4rem 0 1.4rem 0;
}
@media (max-width: 820px) {
    .about-grid {
        grid-template-columns: 1fr;
    }
}
.about-card {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    box-shadow: 0 2px 8px rgba(22, 33, 27, 0.035);
    animation: pageSlideIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 0.14s both;
}
.about-card-kicker {
    font-family: var(--pc-font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--pc-accent);
    margin: 0 0 0.3rem 0;
}
.about-card-title {
    font-family: var(--pc-font-display);
    font-size: 1.18rem;
    font-weight: 600;
    color: var(--pc-text);
    margin: 0 0 0.65rem 0;
}
.about-card p, .about-card li {
    font-size: 0.9rem;
    line-height: 1.62;
    color: #2E3E34;
}
.about-card ul {
    margin: 0;
    padding-left: 1.15rem;
}
.about-card li {
    margin-bottom: 0.38rem;
}
.crisp-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.9rem;
    margin: 0.45rem 0 1rem 0;
}
@media (max-width: 820px) {
    .crisp-grid {
        grid-template-columns: 1fr;
    }
}
.crisp-step {
    background-color: var(--pc-surface);
    border: 1px solid var(--pc-border);
    border-radius: 14px;
    padding: 1.05rem 1.2rem;
    box-shadow: 0 2px 6px rgba(22, 33, 27, 0.03);
    animation: cardReveal 0.8s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.crisp-num {
    font-family: var(--pc-font-mono);
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    color: var(--pc-accent);
    margin: 0 0 0.2rem 0;
}
.crisp-title {
    font-family: var(--pc-font-display);
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--pc-primary);
    margin: 0 0 0.35rem 0;
}
.crisp-desc {
    font-size: 0.88rem;
    line-height: 1.58;
    color: #36473C;
    margin: 0;
}

/* Animasi slide-in 1 detik otomatis untuk tiap plot, tabel & metrik di panel tab */
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stFullScreenFrame"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stPyplotGlobalUse"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stImage"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stDataFrame"],
div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stMetric"] {
    animation: vizSlideIn 1s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Animasi halus untuk elemen widget utama saat halaman dimuat */
div[data-testid="stMain"] div[data-testid="stExpander"],
div[data-testid="stMain"] div[data-testid="stHorizontalBlock"] {
    animation: pageSlideIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Footer */
.app-footer {
    margin-top: 2.8rem;
    padding-top: 1.1rem;
    border-top: 1px solid var(--pc-border);
    text-align: center;
    font-family: var(--pc-font-mono);
    font-size: 0.74rem;
    letter-spacing: 0.04em;
    color: var(--pc-muted);
}

/* Keyframes */
@keyframes pulseDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.18); opacity: 0.75; }
}
@keyframes pageSlideIn {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes cardReveal {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes predReveal {
    from { opacity: 0; transform: translateY(18px); }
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
    .page-enter, .page-enter-d1, .page-enter-d2, .page-enter-d3,
    .hero-card, .stat-strip, .page-header, .model-pill, .env-strip,
    .crop-card, .result-shell, .confidence-badge, .prob-fill,
    .viz-block, .viz-note, .eval-card, .status-dot,
    .lecturer-card, .team-card, .about-card, .crisp-step,
    div[data-testid="stMain"] div[data-testid="stExpander"],
    div[data-testid="stMain"] div[data-testid="stHorizontalBlock"],
    div[data-testid="stTabs"] div[data-baseweb="tab-panel"] div[data-testid="stFullScreenFrame"],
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
