# Klasterisasi Kondisi Fasilitas Pendidikan di Wilayah Jawa Barat Menggunakan Algoritma K-Means

## 📌 Project Overview

Proyek ini menerapkan algoritma Machine Learning K-Means untuk mengelompokkan kondisi fasilitas pendidikan pada kabupaten/kota di Provinsi Jawa Barat.

Pengelompokan dilakukan berdasarkan ketersediaan fasilitas pendidikan, yaitu ruang kelas, perpustakaan, dan toilet. Hasil klasterisasi diharapkan dapat memberikan gambaran mengenai distribusi fasilitas pendidikan serta perbedaan kondisi sarana dan prasarana antarwilayah.

## 🎯 Research Objectives

- Mengidentifikasi kondisi fasilitas pendidikan di wilayah Jawa Barat.
- Mengelompokkan kabupaten/kota berdasarkan ketersediaan fasilitas pendidikan.
- Menganalisis karakteristik setiap kelompok (cluster).
- Mengevaluasi kualitas hasil pengelompokan menggunakan metrik evaluasi clustering.

## 📊 Dataset Description

Dataset yang digunakan merupakan data sekunder pendidikan di wilayah Jawa Barat.

Data awal terdiri dari 64.533 baris data sekolah yang mencakup 27 kabupaten/kota.

Variabel yang digunakan dalam proses klasterisasi:

| Variabel | Keterangan |
|---|---|
| Ruang Kelas | Jumlah ruang kelas |
| Perpustakaan | Jumlah perpustakaan |
| Toilet | Jumlah toilet |

Data fasilitas dijumlahkan berdasarkan kabupaten/kota sebelum dilakukan proses clustering.

## ⚙️ Methodology

Tahapan pengolahan data dalam proyek ini meliputi:

1. **Data Selection** – Memilih variabel yang diperlukan.
2. **Data Transformation** – Mengelompokkan dan menjumlahkan data berdasarkan kabupaten/kota.
3. **Data Standardization** – Menstandarkan variabel menggunakan StandardScaler.
4. **Determining Number of Clusters** – Menentukan jumlah cluster menggunakan Elbow Method dan Silhouette Score.
5. **K-Means Clustering** – Melakukan pengelompokan menggunakan algoritma K-Means dengan K = 5.
6. **Cluster Interpretation** – Menginterpretasikan karakteristik setiap cluster.
7. **Model Evaluation** – Mengevaluasi hasil clustering menggunakan Silhouette Score dan Davies-Bouldin Index.

## 📈 Clustering Results

Berdasarkan proses pengujian, jumlah cluster yang digunakan dalam hasil akhir penelitian adalah 5 cluster.

Hasil evaluasi menunjukkan nilai Silhouette Score sebesar 0.5547 pada K = 5.

Hasil pengelompokan digunakan untuk melihat perbedaan kondisi fasilitas pendidikan antarwilayah di Jawa Barat.

## 📉 Visualization

Beberapa visualisasi yang dihasilkan dalam proyek ini:

- Elbow Method
- Perbandingan Silhouette Score
- Rata-rata fasilitas pendidikan pada setiap cluster

## 🛠️ Tools & Libraries

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Openpyxl
- IPython

## 📁 Project Structure

```text
kmeans-klasterisasi-fasilitas-pendidikan-jawa-barat/
│
├── 01_data_selection.py
├── 02_transformation.py
├── 03_kmeans.py
├── 04_interpretasi.py
├── 05_visualisasi.py
├── 06_standarisasi.py
├── 07_klasterisasi.py
├── 08_evaluasi.py
├── 09_penentuan.py
├── 10_perbandingan.py
├── 11_matriks.py
├── 12_centeroid.py
├── 13_jarak.py
├── 14_keanggotaan.py
├── 15_dbi.py
│
├── grafik_elbow_method.png
├── grafik_rata_rata_klaster.png
├── grafik_silhouette_score.png
│
├── hasil_keanggotaan_klaster.xlsx
├── hasil_kmeans.csv
├── matriks_jarak_kmeans.xlsx
└── rekapitulasi_fasilitas_pendidikan.xlsx
```

## 👩‍💻 Author

**Suci Ayuningtiyas**

Information Systems Student

GitHub: [@suciayuningtiyas37-sys](https://github.com/suciayuningtiyas37-sys)
