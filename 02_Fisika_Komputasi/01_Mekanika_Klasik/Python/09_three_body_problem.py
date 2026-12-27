"""
Masalah Tiga Benda.

    r_i'' = sum_{j != i} G m_j (r_j - r_i) / |r_j - r_i|^3
Tidak ada solusi umum dalam bentuk tertutup, tetapi ada solusi khusus seperti orbit
angka delapan (Chenciner & Montgomery, 2000) dengan tiga massa sama. Satuan: G = m = 1.
"""
import numpy as np
import matplotlib.pyplot as plt


def percepatan(r, m, G=1.0):
    """Percepatan gravitasi semua benda; r berukuran (N, 2), m berukuran (N,)."""
    d = r[None, :, :] - r[:, None, :]           # d[i, j] = r_j - r_i
    jarak = np.linalg.norm(d, axis=2) + np.eye(len(m))
    return G * np.sum(m[None, :, None] * d / jarak[:, :, None]**3, axis=1)


def simulasi(r0, v0, m, T, n):
    """Simulasi RK4; mengembalikan (t, r, v), r dan v berukuran (n+1, N, 2)."""
    m = np.asarray(m, dtype=float)
    t, h = np.linspace(0, T, n + 1), T / n
    u = np.zeros((n + 1, 2) + np.shape(r0))
    u[0] = r0, v0
    f = lambda w: np.array([w[1], percepatan(w[0], m)])
    for i in range(n):
        k1 = f(u[i])
        k2 = f(u[i] + h / 2 * k1)
        k3 = f(u[i] + h / 2 * k2)
        k4 = f(u[i] + h * k3)
        u[i + 1] = u[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t, u[:, 0], u[:, 1]


def energi(r, v, m, G=1.0):
    """Energi total satu keadaan."""
    m = np.asarray(m, dtype=float)
    pot = sum(-G * m[i] * m[j] / np.linalg.norm(r[i] - r[j])
              for i in range(len(m)) for j in range(i + 1, len(m)))
    return np.sum(m[:, None] * v**2) / 2 + pot


POSISI_DELAPAN = np.array([[0.97000436, -0.24308753], [-0.97000436, 0.24308753], [0.0, 0.0]])
_V3 = np.array([-0.93240737, -0.86473146])
KECEPATAN_DELAPAN = np.array([-_V3 / 2, -_V3 / 2, _V3])
PERIODE_DELAPAN = 6.32591398

if __name__ == '__main__':
    print("=== MASALAH TIGA BENDA ===")
    m = np.ones(3)
    t, r, v = simulasi(POSISI_DELAPAN, KECEPATAN_DELAPAN, m, PERIODE_DELAPAN, 4000)
    print(f"Orbit angka delapan setelah satu periode: galat posisi = {np.max(np.abs(r[-1] - r[0])):.1e}")
    print(f"Perubahan energi = {abs(energi(r[-1], v[-1], m) - energi(r[0], v[0], m)):.1e}")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for i in range(3):
        ax[0].plot(r[:, i, 0], r[:, i, 1])
        ax[0].plot(*r[0, i], "o")
    ax[0].set(title="Orbit angka delapan", aspect="equal")
    # Matahari-Bumi-Jupiter (AU, tahun, massa Matahari; G = 4 pi^2 dimasukkan ke massa)
    GMs = 4 * np.pi**2 * np.array([1.0, 3.003e-6, 9.545e-4])
    r0 = np.array([[0, 0], [1.0, 0], [5.203, 0]])
    v0 = np.array([[0, 0], [0, 2 * np.pi], [0, 2 * np.pi / np.sqrt(5.203)]])
    v0[0] = -(GMs[1:, None] * v0[1:]).sum(axis=0) / GMs[0]
    t, r, v = simulasi(r0, v0, GMs, 12, 12_000)
    jarak = np.linalg.norm(r[:, 1] - r[:, 0], axis=1)
    print(f"Jarak Bumi-Matahari akibat Jupiter: {jarak.min():.5f} sampai {jarak.max():.5f} AU")
    ax[1].plot(t, jarak)
    ax[1].set(xlabel="t (tahun)", ylabel="Jarak Bumi-Matahari (AU)")
    plt.show()
