"""
Membaca dan Menulis Excel dengan pandas dan openpyxl.

- pd.read_excel(berkas, sheet_name=...) membaca satu lembar; sheet_name=None semua lembar
- pd.ExcelWriter menulis beberapa lembar sekaligus
- openpyxl menulis rumus hidup, misalnya "=AVERAGE(B2:B6)"
Catatan: rumus baru bernilai setelah berkas dibuka dan disimpan di Excel atau LibreOffice.
"""
import tempfile
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from openpyxl import load_workbook

FOLDER = Path(__file__).resolve().parents[1] / "Dataset_Contoh"


def csv_ke_excel(tujuan, nama_csv):
    """Menggabungkan beberapa CSV menjadi satu berkas Excel, satu lembar per CSV."""
    with pd.ExcelWriter(tujuan, engine="openpyxl") as penulis:
        for nama in nama_csv:
            pd.read_csv(FOLDER / nama).to_excel(penulis, sheet_name=Path(nama).stem[:31], index=False)


def tambah_rata_rata(berkas, lembar):
    """Menambah baris rumus rata-rata di bawah kolom angka."""
    buku = load_workbook(berkas)
    ws = buku[lembar]
    akhir = ws.max_row
    ws.cell(akhir + 1, 1, "Rata-rata")
    for kolom in ws.iter_cols(min_col=2, min_row=2, max_row=2):
        huruf = kolom[0].column_letter
        ws[f"{huruf}{akhir + 1}"] = f"=AVERAGE({huruf}2:{huruf}{akhir})"
    buku.save(berkas)


if __name__ == '__main__':
    print("=== MEMBACA EXCEL ===")
    with tempfile.TemporaryDirectory() as folder:       # ganti dengan path sendiri untuk menyimpan
        berkas = Path(folder) / "data_gabungan.xlsx"
        csv_ke_excel(berkas, ["data_suhu_harian.csv", "data_osilator.csv", "data_intensitas_cahaya.csv"])
        tambah_rata_rata(berkas, "data_suhu_harian")
        semua = pd.read_excel(berkas, sheet_name=None)
        for nama, df in semua.items():
            print(f"  Lembar {nama}: {len(df)} baris, kolom {list(df.columns)}")
        rumus = load_workbook(berkas)["data_suhu_harian"]["B7"].value
    print(f"  Rumus di sel B7: {rumus}")
    suhu = semua["data_suhu_harian"].iloc[:-1]          # tanpa baris rumus
    print(f"  Rata-rata suhu minimum dihitung pandas: {suhu.suhu_min.astype(float).mean():.2f} C")
    suhu.plot(x="tanggal", y=["suhu_min", "suhu_max"], kind="bar", ylabel="Suhu (°C)", rot=30)
    plt.tight_layout()
    plt.show()
