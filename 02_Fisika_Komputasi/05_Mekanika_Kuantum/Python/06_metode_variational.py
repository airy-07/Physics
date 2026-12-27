"""
Metode Variasional.

Untuk fungsi coba apa pun: <H> = <psi|H|psi>/<psi|psi> >= E_0. Jadi parameter fungsi
coba dipilih agar <H> minimum. Tiga contoh (satuan atom, hbar = m = 1):
1. Osilator anharmonik V = x^4 dengan psi = exp(-b x^2):  <H> = b/2 + 3/(16 b^2)
2. Atom hidrogen dengan psi = exp(-b r^2):  <H> = 3b/2 - 2 sqrt(2b/pi)
3. Atom helium dengan muatan efektif Z:  <H> = Z^2 - 27/8 Z
Metode Rayleigh-Ritz memperluasnya: psi = jumlah banyak fungsi basis.
"""
import numpy as np
import matplotlib.pyplot as plt

HARTREE = 27.211386245988


def minimum(f, a, b, n=200):
    """Minimum fungsi satu variabel dengan pencarian rasio emas."""
    g = (np.sqrt(5) - 1) / 2
    for _ in range(n):
        c, d = b - g * (b - a), a + g * (b - a)
        a, b = (a, d) if f(c) < f(d) else (c, b)
    return (a + b) / 2, f((a + b) / 2)


def rayleigh_ritz_kuartik(N):
    """Tingkat energi H = p^2/2 + x^4 dalam basis N fungsi osilator harmonik."""
    M = N + 8                                    # matriks x diperbesar agar x^4 tepat
    x = np.diag(np.sqrt(np.arange(1, M) / 2), 1)
    x = x + x.T
    p2 = np.diag(2 * np.arange(M) + 1.0) - x @ x  # p^2 = 2 H_osilator - x^2
    H = p2 / 2 + x @ x @ x @ x
    return np.linalg.eigvalsh(H[:N, :N])


if __name__ == '__main__':
    print("=== METODE VARIASIONAL ===")
    kuartik = lambda b: b / 2 + 3 / (16 * b**2)
    b, E = minimum(kuartik, 0.1, 5)
    print(f"Osilator x^4   : Gauss b = {b:.4f} memberi E = {E:.6f}")
    for N in (2, 5, 10, 30):
        print(f"   Rayleigh-Ritz {N:2d} basis: E0 = {rayleigh_ritz_kuartik(N)[0]:.6f}")
    b, E = minimum(lambda b: 1.5 * b - 2 * np.sqrt(2 * b / np.pi), 0.01, 3)
    print(f"Atom hidrogen  : E = {E * HARTREE:.3f} eV (eksak -13.606), galat {100 * (1 - E / -0.5):.1f} %")
    Z, E = minimum(lambda Z: Z**2 - 27 / 8 * Z, 1, 2)
    print(f"Atom helium    : Z efektif = {Z:.4f}, E = {E * HARTREE:.2f} eV (percobaan -79.01)")
    s = np.linspace(0.3, 3, 200)
    plt.plot(s, kuartik(s), label="<H>(b), fungsi coba Gauss")
    plt.axhline(rayleigh_ritz_kuartik(30)[0], color="k", ls="--", label="Energi dasar")
    plt.xlabel("b")
    plt.ylabel("Energi")
    plt.title("Osilator kuartik V = x⁴")
    plt.legend()
    plt.show()
