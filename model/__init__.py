"""Paket modul Machine Learning untuk klasifikasi jenis tanaman.

Deskripsi
---------
Modul ini membangun model Gaussian Naive Bayes yang merekomendasikan jenis
tanaman (22 kelas) berdasarkan 7 parameter tanah dan iklim:
N, P, K, temperature, humidity, ph, dan rainfall.
Dataset: Crop_recommendation.csv (2200 baris, 22 kelas x 100 sampel).

Alur kerja (CRISP-DM)
---------------------
1. Data Understanding  : preprocessing.check_data_quality
                         (missing, duplikat, jumlah per kelas, rentang fitur)
2. Data Preparation    : preprocessing.encode_labels
                         preprocessing.scale_features_minmax
                         (tanpa SMOTE dan tanpa hapus outlier karena data seimbang)
3. Modeling            : train.split_train_test (80:20, stratified)
                         train.train_naive_bayes
4. Evaluation          : evaluate.compute_classification_metrics
                         evaluate.run_kfold_cross_validation
5. Deployment          : train.save_artifacts dan evaluate.export_evaluation_summary
                         menghasilkan file di model/artifacts/ yang dibaca aplikasi
                         Streamlit (app/utils/model_bridge.py)

Struktur modul
--------------
config.py         : path, daftar fitur, dan parameter eksperimen
preprocessing.py  : pemeriksaan data, encoding label, normalisasi
train.py          : split data, pelatihan model, penyimpanan artefak
evaluate.py       : metrik evaluasi, cross-validation, ekspor JSON

Cara menjalankan (dari root proyek)
-----------------------------------
    python -m model.train
"""