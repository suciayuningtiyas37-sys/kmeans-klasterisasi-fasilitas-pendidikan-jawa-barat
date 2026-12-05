import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
data = pd.read_excel(
    r"C:\Users\tiyas\Downloads\data-sekolah-jawa-barat.xlsx",
    sheet_name="Data Sekolah",
    header=3
)
variabel = ["Ruang Kelas", "Perpustakaan", "Toilet"]
data_wilayah = data.groupby("Kabupaten", as_index=False)[variabel].sum()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data_wilayah[variabel])
hasil_silhouette = []
for k in range(2, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    label = model.fit_predict(X_scaled)
    nilai = silhouette_score(X_scaled, label)
    hasil_silhouette.append({
        "Jumlah Klaster": k,
        "Silhouette Score": round(nilai, 4)
    })
tabel_silhouette = pd.DataFrame(hasil_silhouette)
print(tabel_silhouette)
plt.figure(figsize=(8, 5))
plt.plot(
    tabel_silhouette["Jumlah Klaster"],
    tabel_silhouette["Silhouette Score"],
    marker="o"
)
plt.title("Perbandingan Silhouette Score")
plt.xlabel("Jumlah Klaster (K)")
plt.ylabel("Silhouette Score")
plt.xticks(range(2, 11))
plt.grid(True)
plt.tight_layout()
plt.savefig("grafik_silhouette_score.png", dpi=300)
plt.show()
# Menampilkan tabel hasil Silhouette Score
print(tabel_silhouette.to_string(index=False))