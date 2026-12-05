import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import davies_bouldin_score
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
hasil_dbi = []
for k in range(2, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    label = model.fit_predict(X_scaled)
    dbi = davies_bouldin_score(X_scaled, label)
    hasil_dbi.append({
        "Jumlah Klaster": k,
        "Davies-Bouldin Index": round(dbi, 4)
    })
tabel_dbi = pd.DataFrame(hasil_dbi)
print("Hasil Evaluasi Davies-Bouldin Index:")
print(tabel_dbi.to_string(index=False))
terbaik = tabel_dbi.loc[
    tabel_dbi["Davies-Bouldin Index"].idxmin()
]
print("\nJumlah klaster dengan DBI terendah:")
print(terbaik)