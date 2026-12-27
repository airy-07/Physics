"""
Beda Pusat (Central Difference) untuk turunan pertama.

    f'(x) = [f(x+h) - f(x-h)] / (2h) - (h^2/6) f'''(xi)                 , O(h^2)
    f'(x) = [-f(x+2h) + 8f(x+h) - 8f(x-h) + f(x-2h)] / (12h)            , O(h^4)
Galat total = pemotongan (h^2) + pembulatan (eps/h), sehingga ada h optimum,
kira-kira eps^(1/3) ~ 6e-6 untuk rumus tiga titik presisi ganda.
"""
import numpy as np
import matplotlib.pyplot as plt


def beda_pusat(f, x, h=6e-6):
    """Turunan pertama f di x, galat O(h^2)."""
    return (f(x + h) - f(x - h)) / (2 * h)


def beda_pusat_5titik(f, x, h=1e-3):
    """Turunan pertama f di x, galat O(h^4)."""
    return (-f(x + 2 * h) + 8 * f(x + h) - 8 * f(x - h) + f(x - 2 * h)) / (12 * h)


def gradien(f, x, h=6e-6):
    """Gradien fungsi banyak variabel f(x) dengan x array 1D."""
    x = np.asarray(x, dtype=float)
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])


if __name__ == '__main__':
    print("=== BEDA PUSAT ===")
    eksak = np.cos(1.0)
    h = np.logspace(-13, 0, 80)
    maju = np.abs((np.sin(1 + h) - np.sin(1)) / h - eksak)
    pusat = np.abs(beda_pusat(np.sin, 1.0, h) - eksak)
    lima = np.abs(beda_pusat_5titik(np.sin, 1.0, h) - eksak)
    for nama, g in (("Beda maju", maju), ("Beda pusat", pusat), ("Lima titik", lima)):
        print(f"{nama:11s}: galat terkecil {g.min():.2e} pada h = {h[g.argmin()]:.1e}")
    V = lambda r: r[0]**2 * r[1] + np.sin(r[1])
    print("Gradien x^2 y + sin y di (1, 2):", gradien(V, [1, 2]), f" eksak: [4, {1 + np.cos(2):.8f}]")
    for nama, g in (("Beda maju O(h)", maju), ("Beda pusat O(h²)", pusat), ("Lima titik O(h⁴)", lima)):
        plt.loglog(h, g, label=nama)
    plt.xlabel("h")
    plt.ylabel("Galat mutlak")
    plt.title("Galat pemotongan dan pembulatan, f = sin x di x = 1")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
