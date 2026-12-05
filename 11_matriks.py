import pandas as pd
from sklearn.preprocessing import StandardScaler
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
variabel_kmeans = [
    "Ruang Kelas",
    "Perpustakaan",
    "Toilet"
]
data_wilayah = (
    data.groupby("Kabupaten", as_index=False)[variabel_kmeans]
    .sum()
)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(
    data_wilayah[variabel_kmeans]
)
matriks_data = pd.DataFrame(
    X_scaled,
    columns=variabel_kmeans,
    index=data_wilayah["Kabupaten"]
)
print("Matriks Data Hasil Standardisasi:")
print(matriks_data.round(4).to_string())