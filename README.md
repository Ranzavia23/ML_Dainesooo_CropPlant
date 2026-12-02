# ML_Dainesooo_CropPlant

Project Tugas Besar Machine Learning Kelompok **Dainesooo** (*by HabRaRif*).  
Proyek ini mereplikasi penelitian klasifikasi jenis tanaman berbasis kondisi tanah dan iklim menggunakan algoritma **Gaussian Naïve Bayes** dan **Decision Tree** dengan antarmuka web **Streamlit** (`PlantClassifier`).

---

## Referensi & Dataset

- **Jurnal Acuan**: *Implementasi Naïve Bayes dan Decision Tree Untuk Klasifikasi Jenis Tanaman* — Roni, Asrul Abdullah, & Rachmat Wahid Saleh Insani (*Jurnal Tekno Insentif*, Vol. 19 No. 2, Desember 2025), tersimpan di `referensi/2072-File Naskah Utama-6898-1-10-20251231.pdf`.
- **Dataset**: `dataset/Crop_recommendation.csv` berisi **2.200 baris** data, **7 fitur** (`N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`), dan **22 kelas tanaman** (`label`).

---

## Struktur Folder

Biar pengerjaan kelompok rapi dan nggak saling tabrakan, kodenya dipisah jadi 2 folder utama:

```text
ML_Dainesooo_CropPlant/
├── app/                         # Khusus tampilan Web Streamlit (PlantClassifier)
│   ├── main.py                  # Entry point utama Streamlit
│   ├── styles.py                # Custom CSS tema hijau agrikultur
│   ├── utils/
│   │   ├── crop_catalog.py      # Metadata 22 tanaman, spec input, tips, & ilustrasi SVG
│   │   ├── model_bridge.py      # Penghubung UI <-> file .pkl (ada Mode UI Preview)
│   │   └── pdf_generator.py     # Export Riwayat Prediksi ke file PDF (ReportLab)
│   └── views/
│       ├── beranda.py           # Halaman Beranda
│       ├── klasifikasi.py       # Halaman input 7 parameter, prediksi, & riwayat PDF
│       ├── visualisasi.py       # Eksplorasi dataset (Heatmap, Boxplot, Distribusi Label)
│       ├── evaluasi.py          # Dashboard evaluasi model & k-Fold CV
│       └── tentang.py           # Info proyek & tahapan CRISP-DM
├── model/                       # Khusus modul Machine Learning (masih template kosong)
│   ├── config.py                # Konstanta path dataset, fitur, & lokasi artefak
│   ├── preprocessing.py         # Stub: cek data, IQR outlier, LabelEncoder, SMOTE, MinMaxScaler
│   ├── train.py                 # Stub: split 80:20, Naive Bayes, Decision Tree, simpan .pkl
│   ├── evaluate.py              # Stub: Confusion Matrix, metrik klasifikasi, k-Fold CV
│   └── artifacts/               # Folder target buat nyimpan .pkl & evaluation_metrics.json
├── dataset/                     # File CSV & metadata dataset
├── referensi/                   # File PDF jurnal acuan
└── requirements.txt             # Daftar library Python yang dipakai
```

---

## Cara Menjalankan di Laptop Masing-Masing

1. **Pastikan Python sudah terpasang** (proyek ini diuji di Python 3.10).
2. **Install semua library yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan aplikasi web Streamlit dari folder root proyek:**
   ```bash
   streamlit run app/main.py
   ```
4. Buka URL lokal yang muncul di terminal (biasanya `http://localhost:8501`).

> **Catatan:** Selama file `.pkl` di `model/artifacts/` belum dibuat, halaman **Klasifikasi** otomatis jalan di **Mode UI Preview** dan halaman **Evaluasi** menampilkan kerangka tabel tunggu, jadi tampilan webnya tetap bisa dites dan dipresentasikan dulu.

---

## Next Steps (Pembagian Lanjutan Kelompok)

1. Lengkapi fungsi preprocessing di `model/preprocessing.py` (cek *missing/duplikat*, IQR *outlier*, `LabelEncoder`, `SMOTE`, dan `MinMaxScaler`).
2. Lengkapi proses training `GaussianNB` dan `DecisionTreeClassifier` (`GridSearchCV`) di `model/train.py`, lalu simpan hasilnya ke `model/artifacts/`:
   - `naive_bayes_model.pkl`
   - `decision_tree_model.pkl`
   - `minmax_scaler.pkl`
   - `label_encoder.pkl`
3. Lengkapi perhitungan metrik & *k-Fold Cross-Validation* di `model/evaluate.py` dan ekspor ke `model/artifacts/evaluation_metrics.json`.
4. Begitu file-file di `model/artifacts/` sudah ada, aplikasi Streamlit di `app/` otomatis langsung memakai model dan hasil evaluasi aslinya tanpa perlu ubah kode UI lagi.
