"""Halaman Klasifikasi Tanaman - Replikasi Gambar 8 jurnal referensi."""

import pandas as pd
import streamlit as st

from app.utils.crop_catalog import PARAMETER_SPEC, get_crop_info
from app.utils.model_bridge import predict_crop
from app.utils.pdf_generator import generate_prediction_history_pdf


def _init_history_state() -> None:
    if "prediction_history" not in st.session_state:
        st.session_state["prediction_history"] = []


def render_klasifikasi() -> None:
    """Menampilkan form input 7 parameter, hasil rekomendasi, dan riwayat prediksi."""
    _init_history_state()

    st.title("Klasifikasi Tanaman")
    st.subheader("Input Data Tanah & Iklim")
    st.write(
        "Silakan masukkan parameter tanah dan iklim di bawah ini untuk "
        "memprediksi jenis tanaman yang cocok."
    )

    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        n_val = st.number_input(
            PARAMETER_SPEC["N"]["label"],
            min_value=float(PARAMETER_SPEC["N"]["min"]),
            max_value=float(PARAMETER_SPEC["N"]["max"]),
            value=float(PARAMETER_SPEC["N"]["default"]),
            step=float(PARAMETER_SPEC["N"]["step"]),
        )
        p_val = st.number_input(
            PARAMETER_SPEC["P"]["label"],
            min_value=float(PARAMETER_SPEC["P"]["min"]),
            max_value=float(PARAMETER_SPEC["P"]["max"]),
            value=float(PARAMETER_SPEC["P"]["default"]),
            step=float(PARAMETER_SPEC["P"]["step"]),
        )
        k_val = st.number_input(
            PARAMETER_SPEC["K"]["label"],
            min_value=float(PARAMETER_SPEC["K"]["min"]),
            max_value=float(PARAMETER_SPEC["K"]["max"]),
            value=float(PARAMETER_SPEC["K"]["default"]),
            step=float(PARAMETER_SPEC["K"]["step"]),
        )

    with col_right:
        ph_val = st.slider(
            PARAMETER_SPEC["ph"]["label"],
            min_value=float(PARAMETER_SPEC["ph"]["min"]),
            max_value=float(PARAMETER_SPEC["ph"]["max"]),
            value=float(PARAMETER_SPEC["ph"]["default"]),
            step=float(PARAMETER_SPEC["ph"]["step"]),
        )
        temp_val = st.slider(
            PARAMETER_SPEC["temperature"]["label"],
            min_value=float(PARAMETER_SPEC["temperature"]["min"]),
            max_value=float(PARAMETER_SPEC["temperature"]["max"]),
            value=float(PARAMETER_SPEC["temperature"]["default"]),
            step=float(PARAMETER_SPEC["temperature"]["step"]),
        )
        humidity_val = st.slider(
            PARAMETER_SPEC["humidity"]["label"],
            min_value=float(PARAMETER_SPEC["humidity"]["min"]),
            max_value=float(PARAMETER_SPEC["humidity"]["max"]),
            value=float(PARAMETER_SPEC["humidity"]["default"]),
            step=float(PARAMETER_SPEC["humidity"]["step"]),
        )
        rainfall_val = st.slider(
            PARAMETER_SPEC["rainfall"]["label"],
            min_value=float(PARAMETER_SPEC["rainfall"]["min"]),
            max_value=float(PARAMETER_SPEC["rainfall"]["max"]),
            value=float(PARAMETER_SPEC["rainfall"]["default"]),
            step=float(PARAMETER_SPEC["rainfall"]["step"]),
        )

    model_choice = st.selectbox(
        "Pilih Model Klasifikasi",
        options=["Naïve Bayes", "Decision Tree"],
        index=0,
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
        result = predict_crop(features, model_choice)
        crop_info = get_crop_info(result.crop_key)
        st.session_state["last_prediction"] = result

        st.session_state["prediction_history"].append(
            {
                "Nitrogen": int(n_val),
                "Fosfor": int(p_val),
                "Kalium": int(k_val),
                "pH": round(ph_val, 2),
                "Suhu": round(temp_val, 1),
                "Kelembapan": round(humidity_val, 1),
                "Curah Hujan": round(rainfall_val, 1),
                "Model": model_choice,
                "Tanaman": f"{crop_info.nama_id} ({crop_info.key})",
            }
        )

    if "last_prediction" in st.session_state:
        last = st.session_state["last_prediction"]
        crop_info = get_crop_info(last.crop_key)
        conf_text = (
            f" | Tingkat keyakinan: {last.confidence * 100:.1f}%"
            if last.confidence is not None
            else ""
        )
        st.markdown(
            f"""
            <div class="result-banner">
                <p class="result-title">✅ Tanaman yang direkomendasikan: {crop_info.nama_id} ({crop_info.key})</p>
                <p class="result-sub">Model: {last.model_name}{conf_text}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        card_col, desc_col = st.columns([1, 3.5], vertical_alignment="center")
        with card_col:
            st.markdown(
                f"""
                <div class="crop-card" style="margin-bottom:0;">
                    <div class="crop-icon-wrap" style="background-color:{crop_info.bg_color}; width:68px; height:68px; font-size:2.2rem;">
                        <span>{crop_info.emoji}</span>
                    </div>
                    <p class="crop-name">{crop_info.nama_id}</p>
                    <p class="crop-en">{crop_info.kategori}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with desc_col:
            st.write(crop_info.ringkasan)
            if last.is_preview:
                st.info(
                    "ℹ️ **Mode UI Preview**: File `.pkl` di `model/artifacts/` belum dibuat, "
                    "sehingga rekomendasi sementara menggunakan profil rata-rata dataset. "
                    "Setelah modul di `model/` dilatih, halaman ini otomatis memakai model `.pkl`."
                )

    st.markdown("---")
    st.subheader("Riwayat Prediksi")
    history = st.session_state["prediction_history"]

    if not history:
        st.caption("Belum ada riwayat prediksi. Isi parameter di atas lalu klik **Prediksi Tanaman**.")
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
