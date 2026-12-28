"""
Interpolasi Linier sepotong-sepotong.

Di antara dua titik data berurutan, nilai diperkirakan dengan garis lurus:
    y = y_i + (y_(i+1) - y_i) (x - x_i) / (x_(i+1) - x_i)
Galat maksimumnya h^2/8 * max|f''|, dengan h jarak antartitik. Sederhana dan tidak
berosilasi, tetapi turunan pertamanya melompat di titik data.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def interpolasi_linier(x_data, y_data, x):
    """
    Interpolasi linier di x (skalar atau array).

    Parameter:
        x_data (ndarray): titik data, harus naik ketat.
        y_data (ndarray): nilai data.
        x               : titik yang dicari, harus di dalam rentang data.
    Kembalian:
        ndarray atau float: nilai interpolasi.
    """
    x_data, y_data, x = (np.asarray(v, dtype=float) for v in (x_data, y_data, x))
    if np.any(np.diff(x_data) <= 0):
        raise ValueError("x_data harus naik ketat.")
    if np.any(x < x_data[0]) or np.any(x > x_data[-1]):
        raise ValueError("x di luar rentang data (ekstrapolasi tidak didukung).")
    i = np.clip(np.searchsorted(x_data, x, side="right") - 1, 0, len(x_data) - 2)
    t = (x - x_data[i]) / (x_data[i + 1] - x_data[i])
    return y_data[i] + t * (y_data[i + 1] - y_data[i])


if __name__ == '__main__':
    print("=== INTERPOLASI LINIER ===")
    print("Data: massa jenis air (kg/m^3) terhadap suhu (derajat C).")
    suhu = [0, 20, 40, 60, 80, 100]
    rho = [999.8, 998.2, 992.2, 983.2, 971.8, 958.4]
    T = tanya("Suhu yang dicari (0-100)", 25.0)
    print(f"Massa jenis pada {T} C = {interpolasi_linier(suhu, rho, T):.3f} kg/m^3 (tabel 25 C: 997,0)")

    print("\nGalat maksimum untuk sin(x) pada [0, pi] dan batas teori h^2/8:")
    xs = np.linspace(0, np.pi, 2001)
    for n in (5, 9, 17, 33):
        xd = np.linspace(0, np.pi, n)
        galat = np.max(np.abs(interpolasi_linier(xd, np.sin(xd), xs) - np.sin(xs)))
        print(f"  {n:3d} titik: {galat:.3e}  (batas {(xd[1] - xd[0])**2 / 8:.3e})")

    plt.plot(suhu, rho, "o", label="Data")
    halus = np.linspace(0, 100, 300)
    plt.plot(halus, interpolasi_linier(suhu, rho, halus), label="Interpolasi linier")
    plt.xlabel("Suhu (°C)")
    plt.ylabel("Massa jenis (kg/m³)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
