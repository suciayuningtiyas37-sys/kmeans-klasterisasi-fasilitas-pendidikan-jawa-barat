import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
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
variabel_kmeans = [
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
data_wilayah = (
    data_selection
    .groupby("Kabupaten", as_index=False)[variabel_kmeans]
    .sum()
)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(
    data_wilayah[variabel_kmeans]
)
model_final = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)
label_klaster = model_final.fit_predict(X_scaled)
nilai_silhouette = silhouette_score(
    X_scaled,
    label_klaster
)
print("Hasil Evaluasi Klasterisasi:")
print("Jumlah Klaster:", 5)
print("Silhouette Score:", round(nilai_silhouette, 4))
