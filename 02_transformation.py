import pandas as pd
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
print("Jumlah wilayah dan kolom:", data_wilayah.shape)
print(data_wilayah.to_string(index=False))
variabel_kmeans = [
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
print("\n=== EVALUATION ===")
print("Jumlah wilayah:", len(data_wilayah))
print("Wilayah unik:", data_wilayah["Kabupaten"].nunique())
print("Jumlah nilai kosong:", data_wilayah.isnull().sum().sum())
print(
    "Ada nilai negatif:",
    (data_wilayah[variabel_kmeans] < 0).any().any()
)
print("\nData siap untuk K-Means:")
print(
    data_wilayah[["Kabupaten"] + variabel_kmeans]
    .head()
    .to_string(index=False)
)
tabel_rekap = data_wilayah[
    ["Kabupaten", "Ruang Kelas", "Perpustakaan", "Toilet"]
].copy()
print("TABEL REKAPITULASI FASILITAS PENDIDIKAN")
print(tabel_rekap.to_string(index=False))
tabel_rekap.to_excel(
    "rekapitulasi_fasilitas_pendidikan.xlsx",
    index=False
)