"""Halaman Klasifikasi Tanaman - Interaktif & Terintegrasi dengan Gaussian Naïve Bayes."""

import time

import pandas as pd
import streamlit as st

from app.utils.crop_catalog import PARAMETER_SPEC, SAMPLE_PRESETS, get_crop_info
from app.utils.model_bridge import DEFAULT_MODEL_NAME, artifacts_ready, predict_crop
from app.utils.pdf_generator import generate_prediction_history_pdf

INPUT_KEYS = ("N", "P", "K", "ph", "temperature", "humidity", "rainfall")


def _init_state() -> None:
    if "prediction_history" not in st.session_state:
        st.session_state["prediction_history"] = []
    if "prediction_seq" not in st.session_state:
        st.session_state["prediction_seq"] = 0
    for key in INPUT_KEYS:
        state_key = f"inp_{key}"
        if state_key not in st.session_state:
            st.session_state[state_key] = float(PARAMETER_SPEC[key]["default"])


def _apply_values(values: dict[str, float]) -> None:
    for key in INPUT_KEYS:
        st.session_state[f"inp_{key}"] = float(values[key])


def _classify_ph(ph: float) -> str:
    if ph < 5.5:
        return "Asam"
    if ph <= 7.2:
        return "Netral"
    return "Basa"


def _classify_temp(temp: float) -> str:
    if temp < 20.0:
        return "Sejuk"
    if temp <= 28.0:
        return "Hangat"
    return "Panas"


def _classify_rainfall(rain: float) -> str:
    if rain < 90.0:
        return "Rendah"
    if rain <= 180.0:
        return "Sedang"
    return "Tinggi"


def render_klasifikasi() -> None:
    """Menampilkan form interaktif 7 parameter, hasil prediksi beranimasi, dan riwayat."""
    _init_state()

    st.markdown(
        '<div class="page-header">'
        '<span class="page-kicker">Prediksi Komoditas</span>'
        '<h1 class="page-title">Klasifikasi Tanaman</h1>'
        '<p class="page-lead">'
        'Sesuaikan parameter unsur hara tanah dan iklim lahan Anda, lalu jalankan '
        'prediksi probabilistik untuk memperoleh rekomendasi komoditas terbaik.'
        '</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    if artifacts_ready():
        st.markdown(
            '<span class="model-pill">'
            '<span class="status-dot"></span>Model Aktif &middot; Gaussian Naïve Bayes'
            '</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="model-pill model-pill-warn">'
            '<span class="status-dot status-dot-warn"></span>Model dalam Mode Preview'
            '</span>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<p class="form-section-title">Coba Cepat Profil Lahan</p>',
        unsafe_allow_html=True,
    )
    preset_names = list(SAMPLE_PRESETS.keys())
    preset_cols = st.columns(len(preset_names) + 1)
    for col, preset_label in zip(preset_cols[:-1], preset_names):
        with col:
            if st.button(preset_label, key=f"preset_{preset_label}", width="stretch"):
                _apply_values(SAMPLE_PRESETS[preset_label])
                st.rerun()
    with preset_cols[-1]:
        if st.button("Reset", key="preset_reset", width="stretch"):
            _apply_values({k: float(PARAMETER_SPEC[k]["default"]) for k in INPUT_KEYS})
            st.rerun()

    st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)

    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        st.markdown(
            '<p class="form-section-title">Unsur Hara Tanah (N · P · K)</p>',
            unsafe_allow_html=True,
        )
        n_val = st.number_input(
            PARAMETER_SPEC["N"]["label"],
            min_value=float(PARAMETER_SPEC["N"]["min"]),
            max_value=float(PARAMETER_SPEC["N"]["max"]),
            step=float(PARAMETER_SPEC["N"]["step"]),
            key="inp_N",
        )
        p_val = st.number_input(
            PARAMETER_SPEC["P"]["label"],
            min_value=float(PARAMETER_SPEC["P"]["min"]),
            max_value=float(PARAMETER_SPEC["P"]["max"]),
            step=float(PARAMETER_SPEC["P"]["step"]),
            key="inp_P",
        )
        k_val = st.number_input(
            PARAMETER_SPEC["K"]["label"],
            min_value=float(PARAMETER_SPEC["K"]["min"]),
            max_value=float(PARAMETER_SPEC["K"]["max"]),
            step=float(PARAMETER_SPEC["K"]["step"]),
            key="inp_K",
        )

    with col_right:
        st.markdown(
            '<p class="form-section-title">Kondisi Lingkungan &amp; Iklim</p>',
            unsafe_allow_html=True,
        )
        ph_val = st.slider(
            PARAMETER_SPEC["ph"]["label"],
            min_value=float(PARAMETER_SPEC["ph"]["min"]),
            max_value=float(PARAMETER_SPEC["ph"]["max"]),
            step=float(PARAMETER_SPEC["ph"]["step"]),
            key="inp_ph",
        )
        temp_val = st.slider(
            PARAMETER_SPEC["temperature"]["label"],
            min_value=float(PARAMETER_SPEC["temperature"]["min"]),
            max_value=float(PARAMETER_SPEC["temperature"]["max"]),
            step=float(PARAMETER_SPEC["temperature"]["step"]),
            key="inp_temperature",
        )
        humidity_val = st.slider(
            PARAMETER_SPEC["humidity"]["label"],
            min_value=float(PARAMETER_SPEC["humidity"]["min"]),
            max_value=float(PARAMETER_SPEC["humidity"]["max"]),
            step=float(PARAMETER_SPEC["humidity"]["step"]),
            key="inp_humidity",
        )
        rainfall_val = st.slider(
            PARAMETER_SPEC["rainfall"]["label"],
            min_value=float(PARAMETER_SPEC["rainfall"]["min"]),
            max_value=float(PARAMETER_SPEC["rainfall"]["max"]),
            step=float(PARAMETER_SPEC["rainfall"]["step"]),
            key="inp_rainfall",
        )

    st.markdown(
        f'<div class="env-strip">'
        f'<span class="env-chip">pH Tanah: <strong>{_classify_ph(ph_val)} ({ph_val:.2f})</strong></span>'
        f'<span class="env-chip">Suhu: <strong>{_classify_temp(temp_val)} ({temp_val:.1f}&deg;C)</strong></span>'
        f'<span class="env-chip">Kelembapan: <strong>{humidity_val:.1f}%</strong></span>'
        f'<span class="env-chip">Curah Hujan: <strong>{_classify_rainfall(rainfall_val)} ({rainfall_val:.0f} mm)</strong></span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if st.button("Prediksi Tanaman", type="primary"):
        features = {
            "N": n_val,
            "P": p_val,
            "K": k_val,
            "ph": ph_val,
            "temperature": temp_val,
            "humidity": humidity_val,
            "rainfall": rainfall_val,
        }
        with st.spinner("Menganalisis parameter tanah dan iklim..."):
            time.sleep(0.35)
            result = predict_crop(features, DEFAULT_MODEL_NAME)

        crop_info = get_crop_info(result.crop_key)
        st.session_state["last_prediction"] = result
        st.session_state["prediction_seq"] += 1

        conf_str = (
            f"{result.confidence * 100:.2f}%"
            if result.confidence is not None
            else "-"
        )
        st.session_state["prediction_history"].append(
            {
                "Nitrogen": int(n_val),
                "Fosfor": int(p_val),
                "Kalium": int(k_val),
                "pH": round(ph_val, 2),
                "Suhu": round(temp_val, 1),
                "Kelembapan": round(humidity_val, 1),
                "Curah Hujan": round(rainfall_val, 1),
                "Keyakinan": conf_str,
                "Tanaman": f"{crop_info.nama_id} ({crop_info.key})",
            }
        )
        st.toast(f"Prediksi selesai: {crop_info.nama_id} ({conf_str})")

    if "last_prediction" in st.session_state:
        last = st.session_state["last_prediction"]
        crop_info = get_crop_info(last.crop_key)
        conf_display = (
            f"{last.confidence * 100:.2f}%"
            if last.confidence is not None
            else "—"
        )

        probs_html_parts: list[str] = []
        for idx, (label_key, prob) in enumerate(last.top_probabilities):
            item = get_crop_info(label_key)
            pct = max(min(float(prob) * 100.0, 100.0), 0.0)
            bar_class = "prob-fill" if idx == 0 else "prob-fill prob-fill-muted"
            probs_html_parts.append(
                f'<div class="prob-item">'
                f'<div class="prob-meta">'
                f'<span><span class="prob-name">{idx + 1}. {item.nama_id}</span>'
                f'<span class="prob-code">({item.key})</span></span>'
                f'<span class="prob-pct">{pct:.2f}%</span>'
                f'</div>'
                f'<div class="prob-track">'
                f'<div class="{bar_class}" style="width: {pct:.2f}%;"></div>'
                f'</div>'
                f'</div>'
            )

        probs_section = (
            '<div class="result-probs">'
            '<p class="prob-heading">Top-3 Probabilitas Kelas</p>'
            f'{"".join(probs_html_parts)}'
            '</div>'
            if probs_html_parts
            else ""
        )

        seq = st.session_state["prediction_seq"]
        result_html = (
            f'<div class="result-shell" data-pred-seq="{seq}">'
            '<div class="result-top">'
            '<div>'
            '<p class="result-kicker">Hasil Rekomendasi &middot; Gaussian Naïve Bayes</p>'
            f'<h2 class="result-crop-heading">{crop_info.emoji} {crop_info.nama_id}'
            f'<span class="result-crop-key">({crop_info.key})</span></h2>'
            '</div>'
            '<div class="confidence-badge">'
            '<div class="confidence-label">Keyakinan Model</div>'
            f'<div class="confidence-num">{conf_display}</div>'
            '</div>'
            '</div>'
            '<div class="result-body">'
            '<div class="result-summary">'
            f'<p class="prob-heading">Kategori: {crop_info.kategori}</p>'
            f'<p style="margin:0; color:#2B402E; font-size:0.93rem; line-height:1.6;">{crop_info.ringkasan}</p>'
            '</div>'
            f'{probs_section}'
            '</div>'
            '</div>'
        )
        st.markdown(result_html, unsafe_allow_html=True)

        if last.is_preview:
            st.warning(
                "Model belum aktif secara penuh sehingga hasil masih menggunakan mode preview."
            )

    st.markdown(
        '<div class="section-head-flex">'
        '<div><h2 class="section-title">Riwayat Prediksi</h2>'
        '<p class="section-sub">Rekam jejak pengujian parameter pada sesi ini.</p></div>'
        f'<span class="count-chip">{len(st.session_state["prediction_history"])} Catatan</span>'
        '</div>',
        unsafe_allow_html=True,
    )
    history = st.session_state["prediction_history"]

    if not history:
        st.caption("Belum ada riwayat prediksi. Atur parameter atau pilih profil lahan lalu klik Prediksi Tanaman.")
        return

    history_df = pd.DataFrame(history)
    st.dataframe(history_df, width="stretch", hide_index=True)

    dl_col, clear_col, _ = st.columns([1.8, 1.2, 3.0])
    with dl_col:
        pdf_bytes = generate_prediction_history_pdf(history)
        st.download_button(
            label="Unduh Riwayat Prediksi (PDF)",
            data=pdf_bytes,
            file_name="riwayat_prediksi_tanaman.pdf",
            mime="application/pdf",
            width="stretch",
        )
    with clear_col:
        if st.button("Hapus Riwayat", width="stretch"):
            st.session_state["prediction_history"] = []
            st.session_state.pop("last_prediction", None)
            st.rerun()
