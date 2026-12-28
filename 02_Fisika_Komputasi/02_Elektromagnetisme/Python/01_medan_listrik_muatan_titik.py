"""
Medan Listrik Muatan Titik (hukum Coulomb dan superposisi).

    E(r) = sum_i k q_i (r - r_i) / |r - r_i|^3 ,   k = 1/(4 pi eps0)
    F_12 = k q1 q2 / r^2
Garis medan digambar dengan streamplot: keluar dari muatan positif, masuk ke negatif.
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

K_COULOMB = 8.9875517923e9      # N m^2/C^2


def medan_listrik(muatan, X, Y):
    """
    Medan listrik di bidang xy.

    Parameter:
        muatan (list) : [(q dalam C, x, y dalam m), ...].
        X, Y          : koordinat titik pengamatan (m).
    Kembalian:
        tuple (Ex, Ey) dalam N/C.
    """
    Ex, Ey = np.zeros_like(np.asarray(X, float)), np.zeros_like(np.asarray(Y, float))
    for q, x0, y0 in muatan:
        dx, dy = X - x0, Y - y0
        r3 = (dx**2 + dy**2)**1.5
        Ex = Ex + K_COULOMB * q * dx / r3
        Ey = Ey + K_COULOMB * q * dy / r3
    return Ex, Ey


def gaya_coulomb(q1, q2, r):
    """Gaya (N) antara dua muatan; positif berarti tolak-menolak."""
    return K_COULOMB * q1 * q2 / r**2


if __name__ == '__main__':
    print("=== MEDAN LISTRIK MUATAN TITIK ===")
    q = tanya("Besar muatan (nC)", 1.0) * 1e-9
    r = tanya("Jarak kedua muatan (m)", 0.1)
    muatan = [(q, -r / 2, 0), (-q, r / 2, 0)]
    Ex, Ey = medan_listrik(muatan, 0.0, 0.0)
    print(f"Medan di tengah = ({Ex:.2f}, {Ey:.2f}) N/C, teori 8kq/r^2 = {8 * K_COULOMB * q / r**2:.2f} N/C")
    print(f"Gaya antarmuatan = {gaya_coulomb(q, -q, r):.3e} N (negatif = tarik-menarik)")
    X, Y = np.meshgrid(np.linspace(-1.5 * r, 1.5 * r, 200), np.linspace(-1.5 * r, 1.5 * r, 200))
    Ex, Ey = medan_listrik(muatan, X, Y)
    plt.streamplot(X, Y, Ex, Ey, color=np.log10(np.hypot(Ex, Ey)), cmap="viridis", density=1.4)
    plt.plot([-r / 2], [0], "ro", ms=10, label="+q")
    plt.plot([r / 2], [0], "bo", ms=10, label="-q")
    plt.gca().set_aspect("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.legend()
    plt.show()
