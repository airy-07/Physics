"""
Persamaan Laplace 2D: u_xx + u_yy = 0 (keadaan tunak panas, potensial listrik).

Pada kisi seragam, setiap titik adalah rata-rata empat tetangganya:
    u_ij = (u_(i+1)j + u_(i-1)j + u_i(j+1) + u_i(j-1)) / 4
Persamaan diselesaikan dengan SOR berpola papan catur (red-black) agar dapat
divektorkan. Omega optimum untuk kisi n x n titik: 2 / (1 + sin(pi/(n-1))).
"""
import numpy as np
import matplotlib.pyplot as plt


def laplace_sor(u, tol=1e-8, maks_iter=50_000, omega=None):
    """
    Menyelesaikan persamaan Laplace dengan nilai tepi tetap (dx = dy).

    Parameter:
        u (ndarray)   : tebakan awal; nilai pada tepi adalah syarat batas.
        omega (float) : faktor relaksasi; bila None dipakai perkiraan optimum.
    Kembalian:
        tuple (u, jumlah iterasi).
    """
    u = np.array(u, dtype=float)
    if omega is None:
        n = max(u.shape)
        omega = 2 / (1 + np.sin(np.pi / (n - 1)))
    i, j = np.indices((u.shape[0] - 2, u.shape[1] - 2))
    warna = [(i + j) % 2 == w for w in (0, 1)]
    dalam = u[1:-1, 1:-1]               # tampilan (view), perubahan masuk ke u
    for k in range(1, maks_iter + 1):
        maks = 0.0
        for w in warna:
            residu = (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2]) / 4 - dalam
            dalam[w] += omega * residu[w]
            maks = max(maks, np.max(np.abs(residu[w])))
        if maks < tol:
            return u, k
    raise RuntimeError("Laplace SOR tidak konvergen.")


if __name__ == '__main__':
    print("=== PERSAMAAN LAPLACE 2D ===")
    n = 61
    x = np.linspace(0, 1, n)
    X, Y = np.meshgrid(x, x, indexing="ij")
    u = np.zeros((n, n))
    u[:, -1] = np.sin(np.pi * x)        # tepi atas
    eksak = np.sin(np.pi * X) * np.sinh(np.pi * Y) / np.sinh(np.pi)
    for nama, w in (("Gauss-Seidel (omega = 1)", 1.0), ("SOR optimum", None)):
        hasil, k = laplace_sor(u, omega=w)
        print(f"  {nama:25s}: {k:5d} iterasi, galat maksimum = {np.max(np.abs(hasil - eksak)):.2e}")
    u = np.zeros((n, n))
    u[:, -1] = 100.0
    hasil, _ = laplace_sor(u)
    print(f"Pelat dengan satu tepi 100 C: suhu pusat = {hasil[n // 2, n // 2]:.3f} C (eksak 25)")
    plt.contourf(X, Y, hasil, 20, cmap="inferno")
    plt.colorbar(label="Suhu (°C)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.gca().set_aspect("equal")
    plt.show()
