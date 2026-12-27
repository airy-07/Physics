"""
Membaca Data CSV.

Tiga cara:
- modul csv  : bawaan Python, cocok untuk berkas kecil
- np.loadtxt / np.genfromtxt : data angka saja
- pandas.read_csv : paling lengkap (nama kolom, tanggal, data hilang)
Selalu periksa data sebelum dianalisis: jumlah baris, tipe kolom, dan nilai yang hilang.
"""
import io
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FOLDER = Path(__file__).resolve().parents[1] / "Dataset_Contoh"


def baca_csv(nama, **opsi):
    """Membaca berkas CSV dari folder Dataset_Contoh menjadi DataFrame."""
    berkas = FOLDER / nama
    if not berkas.exists():
        raise FileNotFoundError(f"Tidak ditemukan: {berkas}")
    return pd.read_csv(berkas, **opsi)


def ringkas(df):
    """Mencetak ukuran, tipe kolom, dan jumlah data hilang."""
    print(f"  {len(df)} baris x {len(df.columns)} kolom")
    for k in df.columns:
        print(f"    {k:15s} {str(df[k].dtype):15s} hilang: {df[k].isna().sum()}")


if __name__ == '__main__':
    print("=== MEMBACA CSV ===")
    suhu = baca_csv("data_suhu_harian.csv", parse_dates=["tanggal"])
    ringkas(suhu)
    print(f"Suhu tertinggi {suhu.suhu_max.max()} C pada {suhu.loc[suhu.suhu_max.idxmax(), 'tanggal']:%d-%m-%Y}")
    o = np.genfromtxt(FOLDER / "data_osilator.csv", delimiter=",", names=True)
    E = (o["kecepatan"]**2 + o["posisi"]**2) / 2
    print(f"Osilator: energi dihitung ulang dari x dan v = {E.min():.4f} sampai {E.max():.4f} (kolom energi {o['energi'][0]})")
    cahaya = baca_csv("data_intensitas_cahaya.csv")
    print(f"Cahaya: PAR/lux = {(cahaya.par / cahaya.lux).round(4).tolist()}")
    # Data bermasalah: desimal koma, pemisah titik koma, dan data hilang
    kotor = pd.read_csv(io.StringIO("t;v\n0;1,5\n1;-\n2;2,5\n3;3,0\n"), sep=";", decimal=",", na_values="-")
    print("Data bermasalah setelah interpolasi:", kotor.v.interpolate().tolist())
    plt.fill_between(suhu.tanggal, suhu.suhu_min, suhu.suhu_max, alpha=0.3, label="Rentang harian")
    plt.plot(suhu.tanggal, suhu.suhu_rata_rata, "o-", label="Rata-rata")
    plt.ylabel("Suhu (°C)")
    plt.legend()
    plt.gcf().autofmt_xdate()
    plt.show()
