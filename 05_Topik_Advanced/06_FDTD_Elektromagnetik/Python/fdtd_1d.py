"""
FDTD 1D: perambatan pulsa elektromagnetik (algoritma Yee).

    E_x dan H_y disimpan berselang-seling setengah sel dan setengah langkah waktu:
    H^{n+1/2} = H^{n-1/2} + S (E_{k} - E_{k+1})
    E^{n+1}   = E^n + (S/eps_r) (H_{k-1/2} - H_{k+1/2})        (E dinormalkan)
S = c dt/dx = 1/2. Pantulan di permukaan dielektrik: r = (1 - n)/(1 + n), t = 2/(1 + n).
Lapisan setebal seperempat panjang gelombang dengan n = sqrt(n1 n2) meniadakan pantulan.
"""
import numpy as np
import matplotlib.pyplot as plt


def fdtd_1d(eps_r, langkah, sumber, posisi_sumber=5, catat=()):
    """
    Menjalankan FDTD 1D dengan sumber satu arah dan batas serap.

    Parameter:
        eps_r (ndarray)   : permitivitas relatif tiap titik.
        sumber (callable) : medan masuk E(n) pada langkah n.
        catat (iter)      : titik kisi yang direkam terhadap waktu.
    Kembalian:
        tuple (E akhir, rekaman (langkah, len(catat))).
    """
    S, N = 0.5, len(eps_r)
    E, H = np.zeros(N), np.zeros(N - 1)
    kiri, kanan = [0.0, 0.0], [0.0] * int(round(2 * np.sqrt(eps_r[-1])))
    rekam = np.empty((langkah, len(catat)))
    p = posisi_sumber
    for n in range(langkah):
        H += S * (E[:-1] - E[1:])
        H[p - 1] += S * sumber(n)                   # medan total / medan hambur: hanya ke kanan
        E[1:-1] += S / eps_r[1:-1] * (H[:-1] - H[1:])
        E[p] += S / eps_r[p] * sumber(n + 1.5)      # H masuk di (p - 1/2) pada waktu n + 1/2
        # Batas serap: pada S = 1/2 gelombang menempuh satu sel dalam 2 n langkah
        kiri.append(E[1])
        E[0] = kiri.pop(0)
        kanan.append(E[-2])
        E[-1] = kanan.pop(0)
        rekam[n] = E[list(catat)]
    return E, rekam


def koefisien_pantul(eps_r, permukaan, sumber, langkah, titik=50):
    """Spektrum |R(f)|^2 dari perbandingan medan pantul terhadap medan masuk (f per langkah)."""
    _, total = fdtd_1d(eps_r, langkah, sumber, catat=(titik,))
    _, masuk = fdtd_1d(np.ones_like(eps_r), langkah, sumber, catat=(titik,))
    pantul, masuk = np.fft.rfft(total[:, 0] - masuk[:, 0]), np.fft.rfft(masuk[:, 0])
    return np.fft.rfftfreq(langkah), np.abs(pantul / masuk)**2


if __name__ == '__main__':
    print("=== FDTD 1D ===")
    pulsa = lambda n: np.exp(-((n - 100) / 30)**2)
    N, batas = 600, 300
    eps = np.ones(N)
    eps[batas:] = 4.0                               # kaca dengan n = 2
    eps[batas] = 2.5                                # rata-rata di permukaan
    E, rekam = fdtd_1d(eps, 1000, pulsa)
    r, t = E[:batas][np.argmax(np.abs(E[:batas]))], E[batas:].max()
    print(f"Udara ke n = 2: r = {r:.4f} (teori {-1 / 3:.4f}), t = {t:.4f} (teori {2 / 3:.4f})")
    E_kosong, _ = fdtd_1d(np.ones(N), 2500, pulsa)
    print(f"Sisa medan setelah pulsa keluar lewat batas serap = {np.max(np.abs(E_kosong)):.1e}")
    # Lapisan antipantul: n = sqrt(2), tebal seperempat panjang gelombang di dalam bahan
    d = 20
    lapis = eps.copy()
    lapis[batas - d:batas] = 2.0
    lapis[batas - d], lapis[batas] = 1.5, 3.0
    pendek = lambda n: np.exp(-((n - 40) / 10)**2)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ax[0].plot(E)
    ax[0].axvspan(batas, N, alpha=0.2)
    ax[0].set(xlabel="Titik kisi", ylabel="E", title="Pulsa pantul dan terus")
    f0 = 0.5 / (4 * d * np.sqrt(2))                 # f per langkah: S/(panjang gelombang vakum)
    for nama, e in (("Tanpa lapisan", eps), ("Lapisan λ/4", lapis)):
        f, R = koefisien_pantul(e, batas, pendek, 4096)
        i = np.argmin(np.abs(f - f0))
        print(f"  {nama:13s}: R pada frekuensi rancangan = {R[i]:.5f}" + (" (teori 0.11111)" if e is eps else " (teori 0)"))
        ax[1].plot(f[1:120] / f0, R[1:120], label=nama)
    ax[1].set(xlabel="f / f₀", ylabel="R", title="Lapisan antipantul")
    ax[1].legend()
    plt.show()
