import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
kolom_dipilih = [
    "Kabupaten",
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
data_selection = data[kolom_dipilih].copy()
variabel_kmeans = ["Ruang Kelas", "Perpustakaan", "Toilet"]
data_wilayah = (
    data_selection
    .groupby("Kabupaten", as_index=False)[variabel_kmeans]
    .sum()
)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data_wilayah[variabel_kmeans])
model_final = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)
data_wilayah["Klaster"] = model_final.fit_predict(X_scaled) + 1
print("Jumlah anggota tiap klaster:")
print(data_wilayah["Klaster"].value_counts().sort_index())
print("\nKlaster setiap kabupaten/kota:")
print(data_wilayah.to_string(index=False))
data_wilayah.to_csv("hasil_kmeans.csv", index=False)
print("\nHasil K-Means disimpan ke hasil_kmeans.csv")