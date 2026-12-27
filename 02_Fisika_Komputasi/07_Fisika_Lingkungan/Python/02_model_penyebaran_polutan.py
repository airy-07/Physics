"""
Penyebaran Polutan dari Cerobong: Model Kepulan Gauss (Gaussian Plume).

    C(x,y,z) = Q/(2 pi u sy sz) exp(-y^2/2sy^2) [exp(-(z-H)^2/2sz^2) + exp(-(z+H)^2/2sz^2)]
Q laju emisi, u kecepatan angin, H tinggi efektif cerobong. Suku kedua adalah pantulan
dari tanah. Lebar sy dan sz bergantung pada jarak x dan kelas stabilitas atmosfer
Pasquill A (sangat labil) sampai F (stabil); di sini dipakai rumus Briggs daerah terbuka.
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


def lebar_briggs(x, kelas):
    """Lebar kepulan (sigma_y, sigma_z) dalam meter pada jarak x (m), kelas 'A' sampai 'F'."""
    ay = {"A": 0.22, "B": 0.16, "C": 0.11, "D": 0.08, "E": 0.06, "F": 0.04}[kelas]
    sy = ay * x / np.sqrt(1 + 1e-4 * x)
    sz = {"A": 0.20 * x, "B": 0.12 * x, "C": 0.08 * x / np.sqrt(1 + 2e-4 * x),
          "D": 0.06 * x / np.sqrt(1 + 1.5e-3 * x), "E": 0.03 * x / (1 + 3e-4 * x),
          "F": 0.016 * x / (1 + 3e-4 * x)}[kelas]
    return sy, sz


def konsentrasi(x, y, z, Q, u, H, kelas="D"):
    """Konsentrasi (g/m^3) di (x, y, z) meter, x > 0 searah angin; Q (g/s), u (m/s), H (m)."""
    sy, sz = lebar_briggs(x, kelas)
    return (Q / (2 * np.pi * u * sy * sz) * np.exp(-y**2 / (2 * sy**2))
            * (np.exp(-(z - H)**2 / (2 * sz**2)) + np.exp(-(z + H)**2 / (2 * sz**2))))


if __name__ == '__main__':
    print("=== MODEL KEPULAN GAUSS ===")
    Q, u, H = tanya("Laju emisi (g/s)", 50.0), tanya("Kecepatan angin (m/s)", 4.0), tanya("Tinggi cerobong (m)", 50.0)
    x = np.linspace(50, 20_000, 40_000)
    print("Konsentrasi maksimum di permukaan tanah:")
    for kelas in "ABCDEF":
        C = konsentrasi(x, 0, 0, Q, u, H, kelas) * 1e6
        i = np.argmax(C)
        print(f"  Kelas {kelas}: {C[i]:7.1f} ug/m^3 pada jarak {x[i] / 1000:6.2f} km")
        plt.semilogx(x / 1000, C, label=f"Kelas {kelas}")
    y, z = np.meshgrid(np.linspace(-1500, 1500, 1501), np.linspace(0.5, 1499.5, 1500))
    fluks = np.sum(konsentrasi(3000.0, y, z, Q, u, H)) * 2 * 1 * u
    print(f"Kekekalan massa: fluks di x = 3 km = {fluks:.2f} g/s (emisi {Q} g/s)")
    plt.xlabel("Jarak (km)")
    plt.ylabel("C di tanah (µg/m³)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
