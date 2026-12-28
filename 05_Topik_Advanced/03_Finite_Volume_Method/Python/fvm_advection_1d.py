"""
FVM: adveksi 1D dengan pembatas fluks (flux limiter).

    u_t + a u_x = 0 ,   u_i^{n+1} = u_i^n - dt/dx (F_{i+1/2} - F_{i-1/2})
Skema linier orde dua selalu berosilasi di dekat lompatan (teorema Godunov). Skema TVD
memakai kemiringan yang dibatasi phi(r): minmod, superbee, atau van Leer.
"""
import numpy as np
import matplotlib.pyplot as plt

PEMBATAS = {
    "upwind": lambda r: 0 * r,
    "Lax-Wendroff": lambda r: 0 * r + 1,
    "minmod": lambda r: np.maximum(0, np.minimum(1, r)),
    "superbee": lambda r: np.maximum(0, np.maximum(np.minimum(2 * r, 1), np.minimum(r, 2))),
    "van Leer": lambda r: (r + np.abs(r)) / (1 + np.abs(r)),
}


def adveksi(u, S, langkah, pembatas):
    """
    Adveksi ke kanan pada batas periodik.

    Parameter:
        u (ndarray)    : rata-rata sel awal.
        S (float)      : bilangan Courant a dt/dx, 0 < S <= 1.
        pembatas (str) : kunci pada PEMBATAS.
    """
    if not 0 < S <= 1:
        raise ValueError("Bilangan Courant harus di antara 0 dan 1.")
    phi = PEMBATAS[pembatas]
    for _ in range(langkah):
        d = np.roll(u, -1) - u                                      # u_{i+1} - u_i
        aman = np.where(np.abs(d) < 1e-14, 1e-14, d)
        r = np.roll(d, 1) / aman
        F = u + (1 - S) / 2 * phi(r) * d                            # fluks di muka i+1/2 dibagi a
        u = u - S * (F - np.roll(F, 1))
    return u


def variasi_total(u):
    """Total variation; tidak boleh bertambah untuk skema TVD."""
    return np.sum(np.abs(np.diff(np.append(u, u[0]))))


if __name__ == '__main__':
    print("=== FVM: ADVEKSI 1D ===")
    N, S = 200, 0.8
    x = (np.arange(N) + 0.5) / N
    awal = np.where((x > 0.55) & (x < 0.8), 1.0, 0.0) + np.exp(-((x - 0.25) / 0.06)**2)
    print("Setelah 5 putaran (N = 200):   galat L1    min      max     variasi total")
    for nama in PEMBATAS:
        u = adveksi(awal.copy(), S, int(5 * N / S), nama)
        print(f"  {nama:13s}               {np.mean(np.abs(u - awal)):.4f}   {u.min():7.4f}  {u.max():.4f}   {variasi_total(u):.3f}")
        plt.plot(x, u, label=nama, lw=1)
    print(f"  Awal: variasi total = {variasi_total(awal):.3f}. Massa kekal: {abs(u.sum() - awal.sum()) / N:.1e}")
    g = []
    for n in (50, 100, 200, 400):
        s = (np.arange(n) + 0.5) / n
        mulus = np.sin(2 * np.pi * s)
        g.append(np.mean(np.abs(adveksi(mulus.copy(), S, int(n / S + 0.5), "van Leer") - mulus)))
    print(f"  Orde van Leer untuk data mulus = {np.log2(g[-2] / g[-1]):.2f}")
    plt.plot(x, awal, "k--", lw=1, label="Awal")
    plt.xlabel("x")
    plt.ylabel("u")
    plt.legend(fontsize=8)
    plt.show()
