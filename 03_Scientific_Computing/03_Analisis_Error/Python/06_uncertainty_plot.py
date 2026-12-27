"""
Menampilkan Ketidakpastian: batang galat, pita kepercayaan, dan penulisan hasil.

Hasil ditulis dengan galat 1-2 angka penting dan nilai dibulatkan ke tempat desimal yang
sama, misalnya 9,81 +/- 0,03. Selalu sebutkan arti batang galat: s, SE, atau selang 95 %.
"""
import numpy as np
import matplotlib.pyplot as plt


def format_hasil(nilai, galat, angka=2):
    """
    Menulis hasil 'nilai +/- galat' dengan pembulatan yang benar.

    >>> format_hasil(9.80665, 0.02871)
    '9.807 +/- 0.029'
    """
    if galat <= 0:
        raise ValueError("Galat harus positif.")
    desimal = angka - 1 - int(np.floor(np.log10(galat)))
    galat = round(galat, desimal)               # 0.0996 menjadi 0.10
    desimal = max(0, angka - 1 - int(np.floor(np.log10(galat) + 1e-12)))
    return f"{round(nilai, desimal):.{desimal}f} +/- {galat:.{desimal}f}"


def garis_dan_pita(x, y, sigma, u):
    """Garis kuadrat terkecil berbobot dan simpangan bakunya di titik u."""
    p, C = np.polyfit(x, y, 1, w=1 / sigma, cov="unscaled")
    return np.polyval(p, u), np.sqrt(C[0, 0] * u**2 + 2 * C[0, 1] * u + C[1, 1]), p, np.sqrt(np.diag(C))


if __name__ == '__main__':
    print("=== PLOT KETIDAKPASTIAN ===")
    for n, g in ((9.80665, 0.02871), (6.6743e-11, 1.5e-15), (1234.5, 56.7), (0.12345, 0.00996)):
        print(f"  {n} dan {g}  ->  {format_hasil(n, g) if g > 1e-6 else format_hasil(n * 1e11, g * 1e11) + ' (x 1e-11)'}")
    rng = np.random.default_rng(6)
    x = np.linspace(1, 10, 10)
    sigma = 0.3 + 0.1 * x
    y = 1.5 * x + 2 + rng.normal(0, sigma)
    u = np.linspace(0, 12, 100)
    f, s, p, sp = garis_dan_pita(x, y, sigma, u)
    print(f"Kemiringan = {format_hasil(p[0], sp[0])}, titik potong = {format_hasil(p[1], sp[1])} (sebenarnya 1.5 dan 2)")
    print(f"Pita paling sempit di x = {u[np.argmin(s)]:.1f}, melebar saat ekstrapolasi: s(12) = {s[-1]:.2f}")
    plt.errorbar(x, y, sigma, xerr=0.15, fmt="o", capsize=3, label="Data ± 1σ")
    plt.plot(u, f, label="Fit")
    plt.fill_between(u, f - s, f + s, alpha=0.4, label="±1σ")
    plt.fill_between(u, f - 2 * s, f + 2 * s, alpha=0.2, label="±2σ")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()
