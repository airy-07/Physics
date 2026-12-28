"""
Medan Dipol Listrik: rumus eksak dan pendekatan jarak jauh.

Dipol p = q d (dari muatan negatif ke positif). Untuk r >> d:
    di sumbu dipol       : E = 2 k p / r^3
    di garis tegak lurus : E = -k p / r^3
    umum                 : E = k [3 (p . r^) r^ - p] / r^3
Medan dipol turun sebagai 1/r^3, lebih cepat daripada muatan titik (1/r^2).
Torsi dalam medan luar: tau = p x E, energi U = -p . E.
"""
import numpy as np
import matplotlib.pyplot as plt

K_COULOMB = 8.9875517923e9


def medan_dua_muatan(q, d, r):
    """Medan eksak (N/C) muatan +q di (d/2, 0) dan -q di (-d/2, 0) pada titik r = (x, y)."""
    r = np.asarray(r, dtype=float)
    a, b = r - [d / 2, 0], r + [d / 2, 0]
    return K_COULOMB * q * (a / np.linalg.norm(a)**3 - b / np.linalg.norm(b)**3)


def medan_dipol(p, r):
    """Medan dipol titik (N/C) untuk momen p (C m) dan posisi r (m)."""
    p, r = np.asarray(p, dtype=float), np.asarray(r, dtype=float)
    jarak = np.linalg.norm(r)
    arah = r / jarak
    return K_COULOMB * (3 * (p @ arah) * arah - p) / jarak**3


if __name__ == '__main__':
    print("=== MEDAN DIPOL LISTRIK ===")
    q, d = 1e-9, 0.01
    print("  r/d   E eksak (N/C)   E pendekatan   galat relatif")
    jarak = np.array([2, 5, 10, 20, 50]) * d
    for r in jarak:
        e, a = medan_dua_muatan(q, d, (r, 0))[0], medan_dipol((q * d, 0), (r, 0))[0]
        print(f"{r / d:5.0f}   {e:12.4f}   {a:12.4f}   {abs(a / e - 1):.2e}")
    p_air = 6.17e-30
    print(f"\nMolekul air dalam medan 1e6 V/m: torsi maksimum = {p_air * 1e6:.2e} N m, "
          f"beda energi = {2 * p_air * 1e6 / 1.602e-19:.2e} eV")
    r = np.logspace(np.log10(1.5 * d), np.log10(100 * d), 100)
    plt.loglog(r / d, [medan_dua_muatan(q, d, (s, 0))[0] for s in r], label="Dua muatan (eksak)")
    plt.loglog(r / d, 2 * K_COULOMB * q * d / r**3, "--", label="Dipol, 1/r³")
    plt.loglog(r / d, K_COULOMB * q / r**2, ":", label="Muatan tunggal, 1/r²")
    plt.xlabel("r/d")
    plt.ylabel("E (N/C)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
