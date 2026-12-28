"""
Evolusi Paket Gelombang dengan metode split-operator Fourier (hbar = m = 1).

    psi(t + dt) = e^(-iV dt/2) F^-1 [ e^(-i k^2 dt/2) F [ e^(-iV dt/2) psi ] ]
Galatnya O(dt^2) per satuan waktu dan norma (peluang total) kekal. Paket Gauss bebas
melebar menurut sigma(t) = sigma0 sqrt(1 + (t / (2 sigma0^2))^2).
"""
import numpy as np
import matplotlib.pyplot as plt


def paket_gauss(x, x0, k0, sigma):
    """Paket Gauss ternormalisasi, pusat x0, momentum k0, simpangan baku posisi sigma."""
    return (2 * np.pi * sigma**2)**-0.25 * np.exp(-(x - x0)**2 / (4 * sigma**2) + 1j * k0 * x)


def evolusi(psi, V, dx, dt, langkah):
    """
    Memajukan psi sebanyak `langkah` langkah waktu (batas periodik).

    Parameter:
        psi, V (ndarray) : fungsi gelombang dan potensial pada kisi seragam.
    """
    k = 2 * np.pi * np.fft.fftfreq(len(psi), dx)
    eV, eT = np.exp(-0.5j * V * dt), np.exp(-0.5j * k**2 * dt)
    for _ in range(langkah):
        psi = eV * np.fft.ifft(eT * np.fft.fft(eV * psi))
    return psi


if __name__ == '__main__':
    print("=== EVOLUSI PAKET GELOMBANG ===")
    N, L = 4096, 400.0
    x = (np.arange(N) - N // 2) * L / N
    dx, dt = L / N, 0.01
    psi = evolusi(paket_gauss(x, -20, 1.0, 2.0), np.zeros(N), dx, dt, 2000)
    p = np.abs(psi)**2
    rata = np.sum(x * p) * dx
    print(f"Paket bebas t = 20: <x> = {rata:.5f} (teori 0), sigma = {np.sqrt(np.sum((x - rata)**2 * p) * dx):.5f} "
          f"(teori {2 * np.sqrt(1 + (20 / 8)**2):.5f}), norma = {p.sum() * dx:.12f}")
    V = np.where(np.abs(x) < 1.0, 0.6, 0.0)
    awal = paket_gauss(x, -40, 1.0, 8.0)
    akhir = evolusi(awal, V, dx, dt, 8000)
    T = np.sum(np.abs(akhir[x > 1])**2) * dx
    # Teori: rata-rata peluang terobosan menurut sebaran momentum paket
    k = np.linspace(0.6, 1.4, 4001)
    lebar = np.sum(V > 0) * dx                   # lebar penghalang pada kisi
    s = np.sin(lebar * np.sqrt(k**2 - 1.2 + 0j))**2
    Tk = 1 / (1 + (0.36 * s / (k**2 / 2 * 4 * (k**2 / 2 - 0.6))).real)
    w = np.exp(-2 * 64 * (k - 1)**2)
    print(f"Menabrak penghalang: peluang tembus = {T:.4f}, teori = {np.sum(w * Tk) / np.sum(w):.4f}")
    plt.plot(x, np.abs(awal)**2, label="Awal")
    plt.plot(x, np.abs(akhir)**2, label="Setelah menabrak")
    plt.fill_between(x, 0.05 * V / 0.6, color="gray", alpha=0.4, label="Penghalang")
    plt.xlim(-120, 120)
    plt.xlabel("x")
    plt.ylabel("|ψ|²")
    plt.legend()
    plt.show()
