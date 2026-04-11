# Analisis Algoritma KNN untuk Klasifikasi Jenis Kelamin Berdasarkan Karakteristik Suara

Repositori ini berisi implementasi lengkap tugas akhir dengan judul **"Analisis Algoritma K-Nearest Neighbor (KNN) untuk Klasifikasi Jenis Kelamin Berdasarkan Karakteristik Suara"**.

## Deskripsi

Penelitian ini mengklasifikasikan jenis kelamin (male/female) berdasarkan 20 fitur akustik suara menggunakan algoritma K-Nearest Neighbor (KNN) dengan metrik jarak Euclidean. Dataset berisi 3.168 sampel dengan distribusi kelas yang seimbang (50% male, 50% female).

## Fitur Akustik yang Digunakan

Dataset memiliki 20 fitur numerik hasil ekstraksi sinyal suara:
`meanfreq`, `sd`, `median`, `Q25`, `Q75`, `IQR`, `skew`, `kurt`, `sp.ent`, `sfm`, `mode`, `centroid`, `meanfun`, `minfun`, `maxfun`, `meandom`, `mindom`, `maxdom`, `dfrange`, `modindx`

## Alur Penelitian

1. **Eksplorasi Data (EDA)** — distribusi label, statistik deskriptif, deteksi outlier, analisis korelasi
2. **Preprocessing** — label encoding (male=1, female=0), pemisahan fitur dan label
3. **Pembagian Data** — train 80% (2.534 sampel) / test 20% (634 sampel), stratified split
4. **Feature Scaling** — StandardScaler (fit pada training set, transform pada test set)
5. **Pemilihan K Optimal** — K-Fold Cross Validation (StratifiedKFold, k=5) pada K=1 hingga K=50
6. **Pelatihan Model** — KNeighborsClassifier dengan K terbaik, metrik Euclidean
7. **Evaluasi** — Accuracy, Precision, Recall, F1-Score pada training set dan test set
8. **Analisis Overfitting** — perbandingan metrik train vs test

## Struktur File
├── knn_gender_classification.ipynb   # Notebook utama (pipeline lengkap)
├── kalkulator_knn.py                 # Aplikasi GUI untuk menghitung jarak Euclidean manual
├── Gender Recognition by Voice.csv  # Dataset
└── README.md

## Dataset

Sumber: [Gender Recognition by Voice — Kaggle](https://www.kaggle.com/datasets/primaryobjects/voicegender)  
Jumlah data: 3.168 baris × 21 kolom (20 fitur + 1 label)

## Teknologi

- Python 3.12
- scikit-learn (KNeighborsClassifier, StandardScaler, StratifiedKFold)
- Pandas, NumPy
- Matplotlib, Seaborn
- Tkinter (untuk `kalkulator_knn.py`)

## Cara Menjalankan

### Notebook Utama
1. Pastikan semua library terinstall:
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
2. Letakkan file `Gender Recognition by Voice.csv` di direktori yang sama dengan notebook
3. Jalankan `knn_gender_classification.ipynb` secara berurutan dari sel pertama

### Kalkulator Euclidean (GUI)
python kalkulator_knn.py
Upload file CSV berisi data X_training dan Y_testing, lalu klik "Hitung Jarak" untuk melihat perhitungan jarak Euclidean langkah per langkah.

## Informasi

- **Institusi**: UIN Sumatera Utara
- **Program Studi**: Ilmu Komputer
- **Tahun**: 2026