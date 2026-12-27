"""
Distribusi Planck: jumlah hunian foton dan penerapannya.

    <n> = 1/(exp(hf/kT) - 1)          (hunian rata-rata satu ragam)
    <E> = hf/(exp(hf/kT) - 1)         (menuju kT untuk hf << kT)
    u(f) = 8 pi h f^3/c^3 / (exp(hf/kT) - 1) ,  integral = 4 sigma T^4/c
    rapat jumlah foton n = 16 pi zeta(3) (kT/hc)^3
Rumus yang sama untuk getaran atom memberi kapasitas kalor Einstein.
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

H, C, KB = 6.62607015e-34, 299792458.0, 1.380649e-23
SIGMA, ZETA3 = 5.670374419e-8, 1.2020569031595942


def hunian(f, T):
    """Jumlah foton rata-rata dalam ragam berfrekuensi f (Hz) pada suhu T (K)."""
    return 1 / np.expm1(H * f / (KB * T))


def rapat_energi(f, T):
    """Rapat energi spektral (J/m^3/Hz)."""
    return 8 * np.pi * H * f**3 / C**3 * hunian(f, T)


def kapasitas_einstein(T, T_E):
    """Kapasitas kalor molar dibagi 3R menurut model Einstein; T_E = hf/k."""
    x = T_E / np.asarray(T, dtype=float)
    return x**2 * np.exp(-x) / (-np.expm1(-x))**2


if __name__ == '__main__':
    print("=== DISTRIBUSI PLANCK ===")
    T = tanya("Suhu (K), bawaan latar kosmik", 2.725)
    f = np.linspace(1e-4, 50, 500_001) * KB * T / H
    df = f[1] - f[0]
    u, n = rapat_energi(f, T), rapat_energi(f, T) / (H * f)
    print(f"Rapat energi  = {u.sum() * df:.5e} J/m^3 (4 sigma T^4/c = {4 * SIGMA * T**4 / C:.5e})")
    print(f"Rapat foton   = {n.sum() * df * 1e-6:.2f} per cm^3 (teori {16 * np.pi * ZETA3 * (KB * T / (H * C))**3 * 1e-6:.2f})")
    print(f"Puncak u(f)   = {f[np.argmax(u)] / 1e9:.2f} GHz (teori 2.8214 kT/h = {2.821439 * KB * T / H / 1e9:.2f})")
    print("Batas klasik <E>/kT: " + ", ".join(f"hf/kT={x}: {x / np.expm1(x):.4f}" for x in (0.01, 1, 10)))
    print("Kapasitas kalor Einstein C/3R (T_E = 1320 K, intan): " +
          ", ".join(f"{t} K: {kapasitas_einstein(t, 1320):.3f}" for t in (100, 300, 1000)))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(f[:200_000] / 1e9, u[:200_000])
    ax[0].set(xlabel="f (GHz)", ylabel="u(f) (J/m³/Hz)", title=f"T = {T} K")
    t = np.linspace(20, 2000, 300)
    ax[1].plot(t, kapasitas_einstein(t, 1320))
    ax[1].set(xlabel="T (K)", ylabel="C / 3R", title="Model Einstein")
    plt.show()
