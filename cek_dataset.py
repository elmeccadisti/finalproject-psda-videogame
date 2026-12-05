
import pandas as pd

# Membaca dataset
df = pd.read_csv("data/vgsales.csv")

# Menampilkan informasi dataset
print("Jumlah baris dan kolom:", df.shape)
print("\nNama kolom:")
print(df.columns.tolist())

print("\n5 data pertama:")
print(df.head())
