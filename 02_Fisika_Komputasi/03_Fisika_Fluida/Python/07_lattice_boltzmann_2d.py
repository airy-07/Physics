"""
Lattice Boltzmann 2D (D2Q9) untuk aliran antara dua pelat.

Fungsi sebaran f_i sepanjang sembilan arah bertumbukan (BGK) lalu berpindah:
    f_i(x + c_i, t + 1) = f_i - (f_i - f_i_eq)/tau + suku gaya
    f_eq = w_i rho [1 + 3 c.u + 9/2 (c.u)^2 - 3/2 u^2] ,  viskositas nu = (tau - 1/2)/3
Dinding diam memakai bounce-back setengah jalan. Hasil dibandingkan dengan parabola
Poiseuille: u(y) = g y (H - y) / (2 nu).
"""
import numpy as np
import matplotlib.pyplot as plt

CX = np.array([0, 1, 0, -1, 0, 1, -1, -1, 1])
CY = np.array([0, 0, 1, 0, -1, 1, 1, -1, -1])
W = np.array([4 / 9] + [1 / 9] * 4 + [1 / 36] * 4)
LAWAN = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])


def setimbang(rho, ux, uy):
    """Sebaran setimbang f_eq berukuran (9, nx, ny)."""
    cu = CX[:, None, None] * ux + CY[:, None, None] * uy
    return W[:, None, None] * rho * (1 + 3 * cu + 4.5 * cu**2 - 1.5 * (ux**2 + uy**2))


def aliran_kanal(ny=21, nx=4, tau=0.9, u_maks=0.05, langkah=6000):
    """
    Aliran antara pelat y = 0 dan y = H = ny yang didorong gaya seragam.

    Kembalian:
        tuple (y, ux simulasi, ux teori, rapat rata-rata akhir).
    """
    nu = (tau - 0.5) / 3
    g = 8 * nu * u_maks / ny**2
    f = setimbang(np.ones((nx, ny)), np.zeros((nx, ny)), np.zeros((nx, ny)))
    for _ in range(langkah):
        rho = f.sum(axis=0)
        ux = (np.tensordot(CX, f, 1) + g / 2) / rho
        uy = np.tensordot(CY, f, 1) / rho
        cu = CX[:, None, None] * ux + CY[:, None, None] * uy
        gaya = (1 - 0.5 / tau) * W[:, None, None] * (3 * (CX[:, None, None] - ux) + 9 * cu * CX[:, None, None]) * g
        f_t = f - (f - setimbang(rho, ux, uy)) / tau + gaya        # tumbukan + gaya (Guo)
        for i in range(9):
            f[i] = np.roll(f_t[i], (CX[i], CY[i]), axis=(0, 1))    # perpindahan
        for i in range(9):                                         # pantulan di dinding
            if CY[i] == 1:
                f[i, :, 0] = f_t[LAWAN[i], :, 0]
            elif CY[i] == -1:
                f[i, :, -1] = f_t[LAWAN[i], :, -1]
    y = np.arange(ny) + 0.5
    return y, ux[0], g * y * (ny - y) / (2 * nu), rho.mean()


if __name__ == '__main__':
    print("=== LATTICE BOLTZMANN 2D (ALIRAN KANAL) ===")
    y, u, teori, rho = aliran_kanal()
    print(f"Kecepatan maksimum: simulasi {u.max():.6f}, teori {teori.max():.6f} (satuan kisi)")
    print(f"Galat relatif maksimum = {np.max(np.abs(u - teori)) / teori.max():.2e}")
    print(f"Rapat massa rata-rata = {rho:.12f} (harus 1)")
    plt.plot(u, y, "o", label="Lattice Boltzmann")
    plt.plot(teori, y, "k-", label="Poiseuille")
    plt.xlabel("u (satuan kisi)")
    plt.ylabel("y (satuan kisi)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
