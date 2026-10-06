import numpy as np
import pandas as pd

# Pastikan file asli ada di satu folder yang sama dengan script ini
excel_path = "KIRIM EMAIL.xlsx"
df = pd.read_excel(excel_path)

# Membagi dataframe menjadi 4 bagian secara merata menggunakan numpy array_split tapi dikonversi kembali ke DataFrame
chunks = np.array_split(df, 3)

for i, chunk in enumerate(chunks, 1):
  # Ubah kembali numpy array ke pandas DataFrame
  df_chunk = pd.DataFrame(chunk, columns=df.columns)

  filename = f"KIRIM EMAIL .{i}.xlsx"
  df_chunk.to_excel(filename, index=False)
  print(f"Berhasil membuat: {filename} (Total {len(df_chunk)} data)")
