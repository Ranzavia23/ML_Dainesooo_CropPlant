# Sistem Rekomendasi Tanaman

Tugas Besar Machine Learning — **Kelompok Dainesooo** (*by HabRaRif*).  
Proyek ini merupakan aplikasi **Sistem Rekomendasi Tanaman** berbasis web (**PlantClassifier**) yang memprediksi jenis tanaman paling sesuai berdasarkan parameter unsur hara tanah dan kondisi iklim menggunakan algoritma **Gaussian Naïve Bayes** dengan antarmuka **Streamlit**.

## Akses Aplikasi Web (Live Demo)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://dainesooo-cropplant.streamlit.app/)

- **Tautan Aplikasi**: [https://dainesooo-cropplant.streamlit.app/](https://dainesooo-cropplant.streamlit.app/)

> **Catatan:** Aplikasi di-hosting menggunakan **Streamlit Community Cloud**. Jika aplikasi sedang dalam mode tidur (*sleep*) karena tidak diakses beberapa waktu, cukup klik tombol **"Yes, get this app back up!"** dan tunggu beberapa saat hingga halaman termuat kembali.

---

## Anggota Kelompok

**Kelompok Dainesooo** (*by HabRaRif*):

| Nama | NIM |
| :--- | :--- |
| Habbi Widagdo | 123140204 |
| M. Zahran Dhiyaul Haq | 123140120 |
| Rifka Priseilla Br Silitonga | 123140024 |

---

## Referensi & Dataset

- **Jurnal Acuan**: *Implementasi Naïve Bayes dan Decision Tree Untuk Klasifikasi Jenis Tanaman* — Roni, Asrul Abdullah, & Rachmat Wahid Saleh Insani (*Jurnal Tekno Insentif*, Vol. 19 No. 2, Desember 2025), tersimpan di `referensi/2072-File Naskah Utama-6898-1-10-20251231.pdf`.
- **Dataset**: `dataset/Crop_recommendation.csv` berisi **2.200 baris** data, **7 fitur** (`N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`), dan **22 kelas tanaman** (`label`).

---

## Arsitektur & Strategi Pipeline Machine Learning

Pipeline Machine Learning dirancang secara modular pada direktori `model/` dan terhubung ke antarmuka web pada direktori `app/` melalui modul jembatan `app/utils/model_bridge.py`.

### 1. Data Preparation (`Pra-pemrosesan Data`)

1. **Pengecekan Struktur Data**  
   Memeriksa dimensi dataset (2.200 baris dan 8 kolom), tipe data numerik pada fitur, serta keseimbangan distribusi 22 kelas tanaman (masing-masing 100 sampel per kelas).
2. **Pengecekan *Missing Value***  
   Memverifikasi kelengkapan data di seluruh kolom untuk memastikan tidak terdapat nilai kosong (*null/NaN*).
3. **Pengecekan Duplikasi**  
   Memeriksa ada tidaknya baris data ganda guna menjaga integritas distribusi sampel pelatihan dan pengujian.
4. **Deteksi *Outlier* (IQR)**  
   Melakukan pemeriksaan sebaran data dengan metode *Interquartile Range* (IQR). *Outlier* tidak dihapus secara global karena nilai ekstrem pada fitur tertentu (misalnya kadar Kalium dan Fosfor yang tinggi pada apel serta anggur) merupakan karakteristik alami komoditas yang tetap harus dipelajari model.
5. **Normalisasi Fitur (`MinMaxScaler`)**  
   Menyetarakan skala seluruh fitur numerik ke rentang `[0, 1]`. Proses *fitting* `MinMaxScaler` hanya dilakukan pada data latih untuk mencegah kebocoran informasi (*data leakage*) ke data uji.
6. ***Encoding* Variabel Kategorikal**  
   Mengonversi label target berupa 22 nama tanaman kategorikal menjadi representasi numerik menggunakan `LabelEncoder`.

### 2. Pemodelan & Evaluasi

1. **Algoritma Klasifikasi — Naïve Bayes**  
   Menggunakan pendekatan **Gaussian Naïve Bayes** (`GaussianNB`), yang mengasumsikan bahwa setiap fitur numerik mengikuti distribusi Gaussian (distribusi normal) pada masing-masing kelas tanaman.
2. **Fitur Input (7 Parameter)**
   1. `N` — Kandungan Nitrogen tanah (`mg/kg`)
   2. `P` — Kandungan Fosfor tanah (`mg/kg`)
   3. `K` — Kandungan Kalium tanah (`mg/kg`)
   4. `Temperature` (`temperature`) — Suhu lingkungan (°C)
   5. `Humidity` (`humidity`) — Kelembapan relatif udara (%)
   6. `pH` (`ph`) — Tingkat keasaman atau kebasaan tanah
   7. `Rainfall` (`rainfall`) — Curah hujan (`mm/tahun`)
3. **Data Split**
   - **Metode**: *Train-test split* terstratifikasi (`stratify=y`, `random_state=42`) agar proporsi 22 kelas tetap seimbang di kedua himpunan data.
   - **Rasio Pembagian**: **80%** data pelatihan (1.760 sampel) dan **20%** data pengujian (440 sampel).
4. **Evaluasi Model**
   - **Akurasi** (*Accuracy*) pada data latih dan data uji.
   - **Presisi** (*Weighted Precision*) untuk mengukur ketepatan prediksi positif per kelas.
   - ***Recall*** (*Weighted Recall*) untuk mengukur cakupan prediksi benar terhadap seluruh sampel aktual.
   - ***F1-Score*** (*Weighted F1-Score*) sebagai rata-rata harmonik presisi dan *recall*.
   - ***Confusion Matrix*** untuk memetakan distribusi prediksi benar dan kekeliruan klasifikasi di seluruh 22 kelas data uji.
   - ***Cross-Validation*** menggunakan *Stratified k-Fold Cross-Validation* untuk nilai **`k = 3` sampai `10`** (dengan `MinMaxScaler` yang di-*fit* ulang di setiap lipatan melalui `Pipeline`) guna mengukur stabilitas performa model.

---

## Struktur Folder

```text
ML_Dainesooo_CropPlant/
├── .streamlit/
│   └── config.toml                # Konfigurasi tema tampilan Streamlit
├── app/
│   ├── main.py                    # Titik masuk utama aplikasi web Streamlit dan navigasi sidebar
│   ├── styles.py                  # Definisi CSS kustom, tipografi, palet warna, komponen kartu, dan animasi UI
│   ├── utils/
│   │   ├── crop_catalog.py        # Katalog metadata 22 tanaman, spesifikasi input, preset lahan, dan tips agronomi
│   │   ├── model_bridge.py        # Penghubung antara UI Streamlit dengan artefak model (.pkl), metrik JSON, dan gambar evaluasi
│   │   └── pdf_generator.py       # Pembuat dokumen PDF untuk mengekspor riwayat hasil prediksi tanaman
│   └── views/
│       ├── beranda.py             # Halaman utama berisi ringkasan sistem, status model, tips harian, dan daftar komoditas
│       ├── klasifikasi.py         # Halaman input 7 parameter lahan, hasil prediksi probabilitas, dan ekspor riwayat PDF
│       ├── visualisasi.py         # Halaman eksplorasi dataset, statistik deskriptif, heatmap korelasi, normalisasi, dan kurva Gaussian NB
│       ├── evaluasi.py            # Halaman dashboard metrik pelatihan/pengujian, tabel k-Fold CV (3–10), dan Confusion Matrix
│       └── tentang.py             # Halaman informasi proyek, rujukan jurnal, arsitektur folder, dan tahapan CRISP-DM
├── model/
│   ├── config.py                  # Konfigurasi path dataset, daftar fitur, rasio split, nilai k-Fold, dan lokasi artefak
│   ├── preprocessing.py           # Fungsi pemuatan data, pemeriksaan kualitas data, LabelEncoder, dan MinMaxScaler
│   ├── train.py                   # Pipeline pelatihan Gaussian Naïve Bayes, evaluasi penuh, dan penyimpanan artefak
│   ├── evaluate.py                # Perhitungan metrik klasifikasi, Stratified k-Fold CV, ekspor JSON, dan pembuatan gambar Confusion Matrix
│   └── artifacts/
│       ├── naive_bayes_model.pkl   # Objek model Gaussian Naïve Bayes hasil pelatihan
│       ├── minmax_scaler.pkl       # Objek MinMaxScaler yang telah di-fit pada data latih
│       ├── label_encoder.pkl       # Objek LabelEncoder untuk pemetaan label 22 kelas tanaman
│       ├── evaluation_metrics.json # Ringkasan metrik latih/uji, skor k-Fold CV (k=3–10), dan matriks konfusi
│       └── confusion_matrix.png    # Gambar visualisasi Confusion Matrix pada data uji
├── dataset/
│   ├── Crop_recommendation.csv    # Dataset utama berisi 2.200 sampel parameter tanah/iklim dan label tanaman
│   └── dataset-metadata.json      # Metadata deskriptif mengenai sumber dan struktur dataset
├── referensi/
│   └── 2072-File Naskah Utama-6898-1-10-20251231.pdf  # Naskah jurnal ilmiah acuan proyek
└── requirements.txt               # Daftar dependensi library Python yang diperlukan aplikasi
```

---

## Cara Menjalankan Aplikasi

Anda dapat langsung mencoba aplikasi melalui web pada [https://dainesooo-cropplant.streamlit.app/](https://dainesooo-cropplant.streamlit.app/), atau mengikuti langkah-langkah berikut untuk menjalankannya secara lokal di komputer Anda:

1. **Siapkan Python**  
   Pastikan Python (disarankan versi 3.10 atau lebih baru) dan `pip` sudah terpasang di sistem Anda.

2. **Unduh atau Clone Repositori & Masuk ke Direktori Proyek**
   ```bash
   git clone <url-repositori>
   cd ML_Dainesooo_CropPlant
   ```

3. **Buat *Virtual Environment* (Opsional, Direkomendasikan)**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

4. **Instal Dependensi**
   ```bash
   pip install -r requirements.txt
   ```

5. **Jalankan Aplikasi Web Streamlit**  
   Jalankan perintah berikut dari direktori root proyek:
   ```bash
   streamlit run app/main.py
   ```

6. **Buka Aplikasi di Browser**  
   Akses URL lokal yang ditampilkan di terminal (umumnya `http://localhost:8501`).

> **Opsional — Melatih Ulang Model:**  
> Artefak model terlatih sudah tersedia di `model/artifacts/` sehingga aplikasi dapat langsung digunakan. Apabila Anda ingin menjalankan ulang proses pra-pemrosesan, pelatihan, dan pembaruan metrik evaluasi (`k = 3–10`) serta gambar *Confusion Matrix*, jalankan perintah berikut dari direktori root proyek sebelum membuka aplikasi:
> ```bash
> python -m model.train
> ```
