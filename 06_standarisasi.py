import pandas as pd
from sklearn.preprocessing import StandardScaler
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
kolom_dipilih = [
    "Kabupaten",
    "Peserta Didik",
    "Rombel",
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
data_selection = data[kolom_dipilih].copy()
kolom_jumlah = [
    "Peserta Didik",
    "Rombel",
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
data_wilayah = (
    data_selection
    .groupby("Kabupaten", as_index=False)[kolom_jumlah]
    .sum()
)
variabel_kmeans = [
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(
    data_wilayah[variabel_kmeans]
)
data_standardisasi = pd.DataFrame(
    X_scaled,
    columns=variabel_kmeans
)
data_standardisasi.insert(
    0, "Kabupaten", data_wilayah["Kabupaten"]
)
print("Hasil Standardisasi Data:")
print(data_standardisasi.round(4).to_string(index=False))