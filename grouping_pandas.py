import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Cabang': ['Jakarta', 'Jakarta', 'Jakarta', 'Surabaya', 'Surabaya', 'Bandung', ' '],
    'Kategori': ['Elektronik', 'Elektronik', 'Fashion', 'Elektronik', 'Fashion', 'Fashion', 'Fashion'],
    'Penjualan': [1200, 800, 300, 1500, 400, 700, 1000]
})

print(df)
print('==========================')

# Cleansing
df = df.replace(r'^\s*$', np.nan, regex=True)

# 1. Grouping berdasarkan Cabang
ringkasan = df.groupby('Cabang').agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    transaksi_unik=('Kategori', 'nunique')
).reset_index()

print("\n=== Ringkasan per Cabang ===")
print(ringkasan)

# 2. Grouping berdasarkan Cabang dan Kategori
grouped = df.groupby(['Cabang', 'Kategori']).agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean')
).reset_index()

print("\n=== Ringkasan per Cabang dan K