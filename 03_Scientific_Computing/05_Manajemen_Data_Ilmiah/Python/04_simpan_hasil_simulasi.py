"""
Menyimpan Hasil Simulasi agar dapat diulang.

- .npz  : array NumPy, terkompresi, tanpa kehilangan ketelitian
- .csv  : mudah dibuka di mana saja, cocok untuk tabel kecil
- .json : parameter, versi program, dan waktu pembuatan (metadata)
Simpan selalu parameternya bersama hasilnya. Tanpa parameter, hasil tidak bisa diulang.
"""
import json
import platform
import tempfile
from datetime import datetime
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


def simulasi(x0=1.0, v0=0.0, w=2.0, dt=0.01, n=1000):
    """Osilator harmonik dengan velocity Verlet. Kembalian dict array t, x, v."""
    x, v = np.empty(n + 1), np.empty(n + 1)
    x[0], v[0] = x0, v0
    for i in range(n):
        a = -w**2 * x[i]
        x[i + 1] = x[i] + v[i] * dt + a * dt**2 / 2
        v[i + 1] = v[i] + (a - w**2 * x[i + 1]) * dt / 2
    return {"t": np.arange(n + 1) * dt, "x": x, "v": v}


def simpan(folder, nama, hasil, parameter):
    """
    Menyimpan hasil ke folder/nama.npz, .csv, dan .json.

    Parameter:
        hasil (dict)     : nama kolom -> array dengan panjang sama.
        parameter (dict) : parameter simulasi.
    Kembalian:
        path dasar tanpa ekstensi.
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    dasar = folder / nama
    np.savez_compressed(f"{dasar}.npz", **hasil)
    np.savetxt(f"{dasar}.csv", np.column_stack(list(hasil.values())), delimiter=",",
               header=",".join(hasil), comments="", fmt="%.10g")
    meta = {"parameter": parameter, "dibuat": datetime.now().isoformat(timespec="seconds"),
            "python": platform.python_version(), "numpy": np.__version__}
    Path(f"{dasar}.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return dasar


def muat(dasar):
    """Memuat kembali hasil dan metadata yang disimpan oleh simpan()."""
    with np.load(f"{dasar}.npz") as z:
        hasil = {k: z[k] for k in z.files}
    return hasil, json.loads(Path(f"{dasar}.json").read_text(encoding="utf-8"))


if __name__ == '__main__':
    print("=== MENYIMPAN HASIL SIMULASI ===")
    parameter = {"x0": 1.0, "v0": 0.0, "w": 2.0, "dt": 0.01, "n": 1000}
    hasil = simulasi(**parameter)
    with tempfile.TemporaryDirectory() as folder:       # ganti dengan folder hasilmu
        dasar = simpan(folder, "osilator", hasil, parameter)
        for f in sorted(Path(folder).iterdir()):
            print(f"  {f.name:15s} {f.stat().st_size / 1024:.1f} KB")
        ulang, meta = muat(dasar)
    print("  npz identik dengan hasil asli:", all(np.array_equal(hasil[k], ulang[k]) for k in hasil))
    lagi = simulasi(**meta["parameter"])
    print("  Simulasi ulang dari metadata identik:", np.array_equal(lagi["x"], hasil["x"]))
    plt.plot(ulang["t"], ulang["x"], label="x")
    plt.plot(ulang["t"], ulang["v"], label="v")
    plt.xlabel("t (s)")
    plt.legend()
    plt.show()
