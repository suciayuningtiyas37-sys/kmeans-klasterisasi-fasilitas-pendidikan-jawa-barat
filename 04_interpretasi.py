import pandas as pd

# Baca hasil K-Means
data_hasil = pd.read_csv("hasil_kmeans.csv")

# Hitung jumlah wilayah dan rata-rata fasilitas tiap klaster
ringkasan_klaster = (
    data_hasil
    .groupby("Klaster")
    .agg(
        Jumlah_Wilayah=("Kabupaten", "count"),
        Rata_Ruang_Kelas=("Ruang Kelas", "mean"),
        Rata_Perpustakaan=("Perpustakaan", "mean"),
        Rata_Toilet=("Toilet", "mean")
    )
    .round(2)
)

print(ringkasan_klaster.to_string())