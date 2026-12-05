import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
variabel = ["Ruang Kelas", "Perpustakaan", "Toilet"]
data_wilayah = (
    data.groupby("Kabupaten", as_index=False)[variabel].sum()
)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data_wilayah[variabel])
model = KMeans(n_clusters=5, random_state=42, n_init=10)
model.fit(X_scaled)
jarak = model.transform(X_scaled)
kolom_jarak = [f"Jarak Klaster {i+1}" for i in range(5)]
matriks_jarak = pd.DataFrame(
    jarak,
    columns=kolom_jarak
)
matriks_jarak.insert(0, "Kabupaten", data_wilayah["Kabupaten"])
print("Matriks Jarak Euclidean:")
print(matriks_jarak.round(4).to_string(index=False))
matriks_jarak.round(4).to_excel(
    "matriks_jarak_kmeans.xlsx",
    index=False
)