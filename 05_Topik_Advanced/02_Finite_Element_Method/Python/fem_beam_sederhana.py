"""
FEM: Balok Euler-Bernoulli.

    (EI w'')'' = q(x)
Setiap simpul memiliki lendutan w dan kemiringan th. Matriks kekakuan elemen (panjang h):
    EI/h^3 [[12, 6h, -12, 6h], [6h, 4h^2, -6h, 2h^2], [-12, -6h, 12, -6h], [6h, 2h^2, -6h, 4h^2]]
Beban merata q memberi gaya simpul q h/2 dan momen q h^2/12. Matriks massa konsisten
memberi frekuensi alami lewat K v = w^2 M v.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh

TUMPUAN = {"jepit": (0, 1), "engsel": (0,), "bebas": ()}        # derajat bebas yang dikunci


def matriks_balok(EI, L, n, rhoA=1.0):
    """Matriks kekakuan dan massa global untuk n elemen."""
    h = L / n
    k = EI / h**3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h**2, -6 * h, 2 * h**2],
                              [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h**2, -6 * h, 4 * h**2]])
    m = rhoA * h / 420 * np.array([[156, 22 * h, 54, -13 * h], [22 * h, 4 * h**2, 13 * h, -3 * h**2],
                                   [54, 13 * h, 156, -22 * h], [-13 * h, -3 * h**2, -22 * h, 4 * h**2]])
    K, M = np.zeros((2 * n + 2, 2 * n + 2)), np.zeros((2 * n + 2, 2 * n + 2))
    for e in range(n):
        i = slice(2 * e, 2 * e + 4)
        K[i, i] += k
        M[i, i] += m
    return K, M


def derajat_bebas(n, kiri, kanan):
    """Indeks derajat bebas yang tidak dikunci oleh tumpuan."""
    kunci = [d for d in TUMPUAN[kiri]] + [2 * n + d for d in TUMPUAN[kanan]]
    return np.setdiff1d(np.arange(2 * n + 2), kunci)


def lendutan(EI, L, n, kiri="jepit", kanan="bebas", q=0.0, P=()):
    """
    Lendutan balok.

    Parameter:
        q (float) : beban merata ke bawah (N/m).
        P (iter)  : beban titik ke bawah [(simpul, gaya N), ...].
    Kembalian:
        tuple (x, w, th) dengan w positif ke bawah.
    """
    K, _ = matriks_balok(EI, L, n)
    h, F = L / n, np.zeros(2 * n + 2)
    for e in range(n):
        F[2 * e:2 * e + 4] += q * h / 2 * np.array([1, h / 6, 1, -h / 6])
    for simpul, gaya in P:
        F[2 * simpul] += gaya
    b = derajat_bebas(n, kiri, kanan)
    u = np.zeros(2 * n + 2)
    u[b] = np.linalg.solve(K[np.ix_(b, b)], F[b])
    return np.linspace(0, L, n + 1), u[::2], u[1::2]


def frekuensi_alami(EI, rhoA, L, n, kiri="jepit", kanan="bebas", banyak=3):
    """Frekuensi alami terendah (Hz) dan bentuk ragamnya."""
    K, M = matriks_balok(EI, L, n, rhoA)
    b = derajat_bebas(n, kiri, kanan)
    w2, V = eigh(K[np.ix_(b, b)], M[np.ix_(b, b)], subset_by_index=[0, banyak - 1])
    ragam = np.zeros((2 * n + 2, banyak))
    ragam[b] = V
    return np.sqrt(w2) / (2 * np.pi), ragam[::2]


if __name__ == '__main__':
    print("=== FEM: BALOK EULER-BERNOULLI ===")
    E, b, t, L, rho = 200e9, 0.05, 0.01, 1.0, 7850.0        # penggaris baja 1 m x 5 cm x 1 cm
    EI, rhoA = E * b * t**3 / 12, rho * b * t
    q, P = rhoA * 9.80665, 10.0
    n = 10
    _, w, _ = lendutan(EI, L, n, P=[(n, P)])
    print(f"Kantilever, beban ujung 10 N : {w[-1] * 1000:.4f} mm (teori PL^3/3EI  = {P * L**3 / (3 * EI) * 1000:.4f} mm)")
    x, w, _ = lendutan(EI, L, n, q=q)
    print(f"Kantilever, berat sendiri    : {w[-1] * 1000:.4f} mm (teori qL^4/8EI  = {q * L**4 / (8 * EI) * 1000:.4f} mm)")
    x, w2, _ = lendutan(EI, L, n, "engsel", "engsel", q=q)
    print(f"Dua engsel, berat sendiri    : {w2.max() * 1000:.4f} mm (teori 5qL^4/384EI = {5 * q * L**4 / (384 * EI) * 1000:.4f} mm)")
    f, ragam = frekuensi_alami(EI, rhoA, L, n)
    teori = np.array([1.8751041, 4.6940911, 7.8547574])**2 / (2 * np.pi * L**2) * np.sqrt(EI / rhoA)
    print(f"Frekuensi kantilever = {np.round(f, 3)} Hz (teori {np.round(teori, 3)})")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ax[0].plot(x, -w * 1000, "o-", label="Kantilever")
    ax[0].plot(x, -w2 * 1000, "o-", label="Dua engsel")
    ax[0].set(xlabel="x (m)", ylabel="Lendutan (mm)", title="Akibat berat sendiri")
    ax[0].legend()
    for i in range(3):
        ax[1].plot(x, ragam[:, i] / np.abs(ragam[:, i]).max(), "o-", label=f"{f[i]:.1f} Hz")
    ax[1].set(xlabel="x (m)", title="Ragam getar kantilever")
    ax[1].legend()
    plt.show()
