import pandas as pd
import matplotlib.pyplot as plt

# Baca hasil K-Means
data_hasil = pd.read_csv("hasil_kmeans.csv")

# Hitung rata-rata fasilitas tiap klaster
rata_rata = data_hasil.groupby("Klaster")[
    ["Ruang Kelas", "Perpustakaan", "Toilet"]
].mean()

# Buat tiga grafik batang
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

for ax, kolom in zip(axes, rata_rata.columns):
    rata_rata[kolom].plot(kind="bar", ax=ax, color="steelblue")
    ax.set_title(kolom)
    ax.set_xlabel("Klaster")
    ax.set_ylabel("Rata-rata jumlah")
    ax.tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.savefig("grafik_rata_rata_klaster.png", dpi=300)
plt.show()