import pandas as pd
from IPython.display import display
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
print("Jumlah baris dan kolom setelah seleksi:", data_selection.shape)
print(data_selection.columns.tolist())
display(data_selection.head())