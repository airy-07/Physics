"""
Menemukan Persamaan dari Data (regresi renggang, metode SINDy).

Turunan data x' dicocokkan dengan kombinasi fungsi calon: x' = Theta(x) Xi, dengan
Theta = [1, x, y, z, x^2, xy, ...]. Kuadrat terkecil berambang berurutan menghapus koefisien
kecil, sehingga hanya suku penting yang tersisa. Contoh: sistem Lorenz
    x' = 10 (y - x) ,   y' = x (28 - z) - y ,   z' = x y - 8/3 z
Acuan: Brunton, Proctor, dan Kutz, PNAS 113, 3932 (2016).
"""
from itertools import combinations_with_replacement

import numpy as np
import matplotlib.pyplot as plt


def lorenz(u):
    """Ruas kanan sistem Lorenz; u berukuran (..., 3)."""
    x, y, z = np.moveaxis(np.asarray(u), -1, 0)
    return np.stack([10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z], axis=-1)


def simulasi(f, u0, T, dt):
    """Integrasi RK4. Kembalian (t, U)."""
    U = [np.array(u0, dtype=float)]
    for _ in range(int(round(T / dt))):
        u = U[-1]
        k1 = f(u)
        k2 = f(u + dt / 2 * k1)
        k3 = f(u + dt / 2 * k2)
        k4 = f(u + dt * k3)
        U.append(u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
    return np.arange(len(U)) * dt, np.array(U)


def pustaka(U, derajat=2, nama=("x", "y", "z")):
    """Matriks fungsi calon polinomial dan nama tiap kolom."""
    U = np.atleast_2d(U)
    kolom, label = [np.ones(len(U))], ["1"]
    for d in range(1, derajat + 1):
        for k in combinations_with_replacement(range(U.shape[1]), d):
            kolom.append(np.prod(U[:, k], axis=1))
            label.append("".join(nama[i] for i in k))
    return np.column_stack(kolom), label


def regresi_renggang(Theta, dU, ambang=0.1, putaran=10):
    """Kuadrat terkecil berambang berurutan (STLSQ). Kembalian koefisien (fungsi, peubah)."""
    Xi = np.linalg.lstsq(Theta, dU, rcond=None)[0]
    for _ in range(putaran):
        Xi[np.abs(Xi) < ambang] = 0
        for j in range(dU.shape[1]):
            pakai = Xi[:, j] != 0
            if pakai.any():
                Xi[pakai, j] = np.linalg.lstsq(Theta[:, pakai], dU[:, j], rcond=None)[0]
    return Xi


def tulis_persamaan(Xi, label, nama=("x", "y", "z")):
    """Persamaan hasil regresi dalam bentuk teks."""
    return [f"{n}' = " + " ".join(f"{c:+.3f} {l}" for c, l in zip(Xi[:, j], label) if c) for j, n in enumerate(nama)]


if __name__ == '__main__':
    print("=== MENEMUKAN PERSAMAAN LORENZ DARI DATA ===")
    dt = 0.002
    t, U = simulasi(lorenz, [-8, 7, 27], 40, dt)
    data = U + np.random.default_rng(0).normal(0, 0.01, U.shape)
    # Turunan dari data: polinomial derajat 3 pada jendela 31 titik (Savitzky-Golay)
    from scipy.signal import savgol_filter
    halus = savgol_filter(data, 31, 3, axis=0)[20:-20]
    turunan = savgol_filter(data, 31, 3, deriv=1, delta=dt, axis=0)[20:-20]
    Theta, label = pustaka(halus)
    Xi = regresi_renggang(Theta, turunan)
    for baris in tulis_persamaan(Xi, label):
        print("  " + baris)
    benar = regresi_renggang(Theta, lorenz(halus))
    print(f"  Galat koefisien maksimum = {np.max(np.abs(Xi - benar)):.4f}; {np.count_nonzero(Xi)} dari {Xi.size} koefisien bukan nol")
    model = lambda u: (pustaka(u)[0] @ Xi)[0]
    s, A = simulasi(model, [-8, 7, 27], 10, 0.005)
    _, B = simulasi(lorenz, [-8, 7, 27], 10, 0.005)
    pisah = np.linalg.norm(A - B, axis=1) > 5
    print(f"  Ramalan model tetap dekat sampai t = {s[np.argmax(pisah)] if pisah.any() else s[-1]:.1f}; setelah itu kekacauan memisahkan keduanya")
    ax = plt.figure(figsize=(10, 4)).add_subplot(121, projection="3d")
    ax.plot(*A.T, lw=0.6)
    ax.set_title("Model hasil regresi")
    ax = plt.gcf().add_subplot(122)
    ax.plot(s, B[:, 0], label="Lorenz")
    ax.plot(s, A[:, 0], "--", label="Model")
    ax.set(xlabel="t", ylabel="x")
    ax.legend()
    plt.show()
