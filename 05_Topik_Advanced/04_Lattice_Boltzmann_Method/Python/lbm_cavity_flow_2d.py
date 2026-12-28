"""
LBM: aliran rongga berpenutup geser (lid-driven cavity) dengan D2Q9-BGK.

    f_i(x + c_i, t + 1) = f_i(x, t) - [f_i - f_i^eq]/tau
    f_i^eq = w_i rho [1 + 3 c_i.u + 9/2 (c_i.u)^2 - 3/2 u^2]
    viskositas nu = (tau - 1/2)/3 ,   Re = U N/nu   (satuan kisi)
Dinding memakai pantulan balik (bounce-back) setengah jalan; tutup bergerak menambah
momentum 6 w_i rho c_i.u. Hasil dibandingkan dengan Ghia, Ghia, dan Shin (1982), Re = 100.
"""
import numpy as np
import matplotlib.pyplot as plt

# Arah: diam, timur, utara, barat, selatan, lalu diagonal
CX = np.array([0, 1, 0, -1, 0, 1, -1, -1, 1])
CY = np.array([0, 0, 1, 0, -1, 1, 1, -1, -1])
W = np.array([4 / 9] + [1 / 9] * 4 + [1 / 36] * 4)
LAWAN = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])
# Kecepatan u di garis tengah tegak untuk Re = 100 (Ghia dkk., 1982, Tabel I)
GHIA_Y = np.array([0.0547, 0.1719, 0.2813, 0.4531, 0.5000, 0.6172, 0.7344, 0.8516, 0.9531])
GHIA_U = np.array([-0.03717, -0.10150, -0.15662, -0.21090, -0.20581, -0.13641, 0.00332, 0.23151, 0.68717])


def kesetimbangan(rho, ux, uy):
    """Distribusi kesetimbangan (9, ny, nx)."""
    cu = CX[:, None, None] * ux + CY[:, None, None] * uy
    return W[:, None, None] * rho * (1 + 3 * cu + 4.5 * cu**2 - 1.5 * (ux**2 + uy**2))


def rongga(N=64, Re=100.0, U=0.1, maks=20_000, tol=3e-5):
    """
    Menjalankan LBM sampai energi kinetik berubah kurang dari `tol` (relatif) dalam 500 langkah.

    Parameter:
        N (int)   : banyaknya sel tiap sisi.
        U (float) : laju tutup dalam satuan kisi, sebaiknya <= 0,1 agar aliran tak termampatkan.
    Kembalian:
        tuple (ux/U, uy/U, rho, langkah, tau).
    """
    tau = 3 * U * N / Re + 0.5
    rho, ux, uy = np.ones((N, N)), np.zeros((N, N)), np.zeros((N, N))
    f, energi_lama = kesetimbangan(rho, ux, uy), 0.0
    for n in range(1, maks + 1):
        pasca = f - (f - kesetimbangan(rho, ux, uy)) / tau
        for i in range(9):
            f[i] = np.roll(pasca[i], (CY[i], CX[i]), axis=(0, 1))
        # Bounce-back: distribusi yang masuk dari dinding diganti distribusi lawan di sel yang sama
        for i in range(1, 9):
            j = LAWAN[i]
            if CX[i] == 1:
                f[i][:, 0] = pasca[j][:, 0]
            if CX[i] == -1:
                f[i][:, -1] = pasca[j][:, -1]
            if CY[i] == 1:
                f[i][0] = pasca[j][0]
        for i in range(1, 9):
            if CY[i] == -1:                                 # tutup atas bergerak ke kanan
                f[i][-1] = pasca[LAWAN[i]][-1] + 6 * W[i] * rho[-1] * CX[i] * U
        rho = f.sum(axis=0)
        ux = np.tensordot(CX, f, 1) / rho
        uy = np.tensordot(CY, f, 1) / rho
        if n % 500 == 0:
            energi = np.sum(ux**2 + uy**2)
            if abs(energi - energi_lama) < tol * energi:
                break
            energi_lama = energi
    return ux / U, uy / U, rho, n, tau


if __name__ == '__main__':
    print("=== LBM: ALIRAN RONGGA, Re = 100 ===")
    N = 64
    u, v, rho, langkah, tau = rongga(N)
    print(f"Tunak setelah {langkah} langkah, tau = {tau:.3f}, massa per sel = {rho.mean():.10f}")
    s = (np.arange(N) + 0.5) / N
    tengah = (u[:, N // 2 - 1] + u[:, N // 2]) / 2
    hasil = np.interp(GHIA_Y, s, tengah)
    print("    y       u LBM     u Ghia")
    for y, a, b in zip(GHIA_Y, hasil, GHIA_U):
        print(f"  {y:.4f}   {a:8.4f}   {b:8.4f}")
    print(f"Selisih rms = {np.sqrt(np.mean((hasil - GHIA_U)**2)):.4f}")
    # Fungsi arus dari integral u terhadap y; pusat pusaran di nilai ekstremnya
    psi = (np.cumsum(u, axis=0) - u / 2) / N
    iy, ix = np.unravel_index(np.argmax(np.abs(psi)), psi.shape)
    print(f"Pusat pusaran = ({s[ix]:.3f}, {s[iy]:.3f}), Ghia: (0.617, 0.734); psi = {psi[iy, ix]:.4f}, Ghia: -0.1034")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.5), layout="constrained")
    p = ax[0].imshow(np.hypot(u, v), origin="lower", extent=[0, 1, 0, 1], cmap="viridis")
    ax[0].streamplot(s, s, u, v, color="w", linewidth=0.6)
    fig.colorbar(p, ax=ax[0], label="|u|/U")
    ax[1].plot(tengah, s, label="LBM")
    ax[1].plot(GHIA_U, GHIA_Y, "o", label="Ghia dkk. (1982)")
    ax[1].set(xlabel="u/U di x = 0,5", ylabel="y")
    ax[1].legend()
    plt.show()
