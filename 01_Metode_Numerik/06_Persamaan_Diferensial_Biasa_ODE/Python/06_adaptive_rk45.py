"""
Runge-Kutta Adaptif RK45 (Dormand-Prince).

Dari tujuh kemiringan k_i yang sama dihitung dua solusi, orde 5 dan orde 4.
Selisihnya menjadi taksiran galat, lalu ukuran langkah disesuaikan:
    h_baru = 0.9 h (1 / err)^(1/5)
Langkah diterima bila err <= 1. Langkah kecil dipakai di bagian yang berubah cepat
dan langkah besar di bagian yang tenang. Pasangan ini juga dipakai SciPy (RK45)
dan MATLAB (ode45).
"""
import numpy as np
import matplotlib.pyplot as plt

C = [0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1, 1]
A = [[],
     [1 / 5],
     [3 / 40, 9 / 40],
     [44 / 45, -56 / 15, 32 / 9],
     [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729],
     [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656],
     [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84]]
B5 = np.array([35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84, 0])
B4 = np.array([5179 / 57600, 0, 7571 / 16695, 393 / 640, -92097 / 339200, 187 / 2100, 1 / 40])


def rk45(f, t0, y0, t_akhir, rtol=1e-6, atol=1e-9, h0=1e-3, maks_langkah=1_000_000):
    """
    Menyelesaikan y' = f(t, y) dengan langkah adaptif.

    Parameter:
        rtol, atol (float) : toleransi relatif dan mutlak per langkah.
        h0 (float)         : tebakan langkah awal.
    Kembalian:
        tuple (t, y, jumlah langkah yang ditolak).
    """
    t, y = float(t0), np.atleast_1d(np.array(y0, dtype=float))
    h, ditolak = min(h0, t_akhir - t0), 0
    ts, ys = [t], [y]
    for _ in range(maks_langkah):
        if t >= t_akhir:
            return np.array(ts), np.array(ys), ditolak
        h = min(h, t_akhir - t)
        if t + h == t:
            raise RuntimeError("Langkah terlalu kecil; persamaan mungkin kaku atau singular.")
        k = []
        for c, a in zip(C, A):
            k.append(np.atleast_1d(f(t + c * h, y + h * sum((ai * ki for ai, ki in zip(a, k)), 0 * y))))
        k = np.array(k)
        y5 = y + h * (B5 @ k)
        skala = atol + rtol * np.maximum(np.abs(y), np.abs(y5))
        err = np.sqrt(np.mean((h * ((B5 - B4) @ k) / skala)**2))
        if err <= 1:
            t, y = (t_akhir if h == t_akhir - t else t + h), y5
            ts.append(t)
            ys.append(y)
        else:
            ditolak += 1
        h *= min(5.0, max(0.2, 0.9 * (1 / err)**0.2 if err > 0 else 5.0))
    raise RuntimeError("Jumlah langkah maksimum terlampaui.")


if __name__ == '__main__':
    print("=== RK45 ADAPTIF (DORMAND-PRINCE) ===")
    for rtol in (1e-4, 1e-7, 1e-10):
        t, y, tolak = rk45(lambda t, y: -y, 0, 1.0, 5, rtol=rtol, atol=rtol * 1e-3)
        print(f"y' = -y, rtol = {rtol:.0e}: {len(t) - 1:4d} langkah ({tolak} ditolak), "
              f"galat akhir = {abs(y[-1, 0] - np.exp(-5)):.1e}")
    mu = 5.0
    t, y, tolak = rk45(lambda t, y: np.array([y[1], mu * (1 - y[0]**2) * y[1] - y[0]]), 0, [2.0, 0.0], 30)
    h = np.diff(t)
    print(f"\nOsilator Van der Pol (mu = 5): {len(h)} langkah, h antara {h.min():.1e} dan {h.max():.1e}")
    fig, ax = plt.subplots(2, 1, sharex=True)
    ax[0].plot(t, y[:, 0], ".-", ms=3)
    ax[0].set_ylabel("x")
    ax[0].set_title("Osilator Van der Pol")
    ax[1].semilogy(t[:-1], h)
    ax[1].set_ylabel("Ukuran langkah h")
    ax[1].set_xlabel("t")
    plt.show()
