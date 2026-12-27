"""
Bintang Biner: dua bintang mengitari pusat massanya.

    m1 r1 = m2 r2 ,   T^2 = a^3/(m1 + m2)      (AU, tahun, massa Matahari)
Amplitudo kecepatan radial (inklinasi i, orbit eksentrik e):
    K1 = 2 pi a sin(i) m2 / [(m1 + m2) T sqrt(1 - e^2)]
Dari kecepatan radial diperoleh fungsi massa f = (m2 sin i)^3/(m1 + m2)^2 = T K1^3
(1 - e^2)^(3/2) / (2 pi G), cara utama menimbang bintang dan menemukan planet luar surya.
"""
import numpy as np
import matplotlib.pyplot as plt

G = 4 * np.pi**2            # AU^3/(massa Matahari tahun^2)
AU_THN_KE_KMS = 4.740470


def simulasi_biner(m1, m2, a, e, n=4000, orbit=1):
    """
    Simulasi velocity Verlet kerangka pusat massa, mulai dari periastron.

    Kembalian:
        tuple (t, r1, r2, v1, v2), masing-masing r dan v berukuran (N, 2).
    """
    M = m1 + m2
    T = np.sqrt(a**3 / M)
    N = n * orbit
    dt = T / n
    r, v = np.zeros((N + 1, 2)), np.zeros((N + 1, 2))        # koordinat relatif r = r1 - r2
    r[0] = a * (1 - e), 0
    v[0] = 0, np.sqrt(G * M / a * (1 + e) / (1 - e))
    acc = -G * M * r[0] / np.linalg.norm(r[0])**3
    for i in range(N):
        r[i + 1] = r[i] + v[i] * dt + acc * dt**2 / 2
        baru = -G * M * r[i + 1] / np.linalg.norm(r[i + 1])**3
        v[i + 1] = v[i] + (acc + baru) * dt / 2
        acc = baru
    return np.arange(N + 1) * dt, m2 / M * r, -m1 / M * r, m2 / M * v, -m1 / M * v


if __name__ == '__main__':
    print("=== BINTANG BINER ===")
    m1, m2, a, e = 1.08, 0.91, 23.3, 0.52     # kira-kira Alpha Centauri A dan B
    t, r1, r2, v1, v2 = simulasi_biner(m1, m2, a, e)
    print(f"Alpha Centauri: T = {t[-1]:.1f} tahun, jarak {np.linalg.norm(r1 - r2, axis=1).min():.1f} "
          f"sampai {np.linalg.norm(r1 - r2, axis=1).max():.1f} AU")
    print(f"Penutupan orbit = {np.linalg.norm(r1[-1] - r1[0]):.1e} AU, pusat massa bergeser "
          f"{np.max(np.abs(m1 * r1 + m2 * r2)):.1e}")
    K = np.ptp(v1[:, 1]) / 2
    f = t[-1] * K**3 * (1 - e**2)**1.5 / (2 * np.pi * G)
    print(f"Fungsi massa dari kecepatan radial = {f:.5f}, langsung = {m2**3 / (m1 + m2)**2:.5f} massa Matahari")
    _, _, _, vm, _ = simulasi_biner(1.0, 9.545e-4, 5.203, 0.0)
    print(f"Goyangan Matahari akibat Jupiter = {np.ptp(vm[:, 1]) / 2 * AU_THN_KE_KMS * 1000:.2f} m/s")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(*r1.T, label="A")
    ax[0].plot(*r2.T, label="B")
    ax[0].plot(0, 0, "k+")
    ax[0].set(xlabel="x (AU)", ylabel="y (AU)", aspect="equal")
    ax[1].plot(t, v1[:, 1] * AU_THN_KE_KMS, label="A")
    ax[1].plot(t, v2[:, 1] * AU_THN_KE_KMS, label="B")
    ax[1].set(xlabel="t (tahun)", ylabel="Kecepatan radial (km/s)")
    ax[1].legend()
    plt.show()
