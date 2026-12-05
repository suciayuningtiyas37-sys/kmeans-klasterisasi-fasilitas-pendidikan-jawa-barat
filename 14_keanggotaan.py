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
hasil = data_wilayah[["Kabupaten"]].copy()
hasil["Klaster"] = model.labels_ + 1
print("Hasil Penentuan Keanggotaan Klaster:")
print(hasil.to_string(index=False))
hasil.to_excel("hasil_keanggotaan_klaster.xlsx", index=False)