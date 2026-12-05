import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
kolom = ["Kabupaten", "Ruang Kelas", "Perpustakaan", "Toilet"]
data_selection = data[kolom].copy()
variabel = ["Ruang Kelas", "Perpustakaan", "Toilet"]
data_wilayah = (
    data_selection
    .groupby("Kabupaten", as_index=False)[variabel]
    .sum()
)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data_wilayah[variabel])
wcss = []
for k in range(1, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    model.fit(X_scaled)
    wcss.append(model.inertia_)
plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Jumlah Klaster (K)")
plt.ylabel("WCSS")
plt.xticks(range(1, 11))
plt.grid(True)
plt.tight_layout()
plt.savefig("grafik_elbow_method.png", dpi=300)
plt.show()