"""
Jaringan Saraf dari Nol: mempelajari dinamika bandul dari data.

Jaringan memetakan (theta, w) ke percepatan sudut. Datanya diberi derau. Setelah dilatih,
percepatan hasil jaringan diintegralkan untuk meramal gerak dan dibandingkan dengan
persamaan sebenarnya, theta'' = -sin(theta) (satuan g/L = 1).
Perambatan balik (backpropagation) untuk lapisan z = W a + b, a' = tanh(z):
    d_l = (W_{l+1}^T d_{l+1}) (1 - a_l^2) ,  dL/dW_l = d_l a_{l-1}^T
"""
import numpy as np
import matplotlib.pyplot as plt


class JaringanSaraf:
    """Jaringan umpan maju dengan aktivasi tanh dan keluaran linier."""

    def __init__(self, ukuran, seed=0):
        rng = np.random.default_rng(seed)
        self.p = []
        for a, b in zip(ukuran[:-1], ukuran[1:]):
            self.p += [rng.normal(0, np.sqrt(1 / a), (a, b)), np.zeros(b)]

    def maju(self, x):
        """Daftar keluaran semua lapisan; yang terakhir adalah prediksi."""
        a = [x]
        for i in range(0, len(self.p), 2):
            z = a[-1] @ self.p[i] + self.p[i + 1]
            a.append(z if i == len(self.p) - 2 else np.tanh(z))
        return a

    def rugi_dan_gradien(self, x, y):
        """Rata-rata kuadrat galat dan gradiennya terhadap semua parameter."""
        a = self.maju(x)
        beda = a[-1] - y
        d, g = 2 * beda / beda.size, [None] * len(self.p)
        for i in range(len(self.p) - 2, -1, -2):
            g[i], g[i + 1] = a[i // 2].T @ d, d.sum(axis=0)
            if i:
                d = (d @ self.p[i].T) * (1 - a[i // 2]**2)
        return np.mean(beda**2), g

    def latih(self, x, y, epoch=400, tumpukan=64, laju=5e-3, seed=0):
        """Pelatihan Adam dengan laju belajar menurun. Mengembalikan riwayat rugi."""
        rng, riwayat, n = np.random.default_rng(seed), [], 0
        m, v = [np.zeros_like(p) for p in self.p], [np.zeros_like(p) for p in self.p]
        for e in range(epoch):
            urut, total = rng.permutation(len(x)), 0.0
            lr = laju * 0.5 * (1 + np.cos(np.pi * e / epoch)) + 1e-5
            for i in range(0, len(x), tumpukan):
                k = urut[i:i + tumpukan]
                rugi, g = self.rugi_dan_gradien(x[k], y[k])
                total += rugi * len(k)
                n += 1
                for q, (p, gr) in enumerate(zip(self.p, g)):
                    m[q] = 0.9 * m[q] + 0.1 * gr
                    v[q] = 0.999 * v[q] + 0.001 * gr**2
                    p -= lr * m[q] / (1 - 0.9**n) / (np.sqrt(v[q] / (1 - 0.999**n)) + 1e-8)
            riwayat.append(total / len(x))
        return riwayat


def cek_gradien(jaringan, x, y, h=1e-6):
    """Selisih relatif terbesar antara gradien perambatan balik dan beda hingga."""
    _, g = jaringan.rugi_dan_gradien(x, y)
    buruk = 0.0
    for p, gr in zip(jaringan.p, g):
        for i in list(np.ndindex(p.shape))[:5]:
            lama = p[i]
            p[i] = lama + h
            atas = jaringan.rugi_dan_gradien(x, y)[0]
            p[i] = lama - h
            bawah = jaringan.rugi_dan_gradien(x, y)[0]
            p[i] = lama
            buruk = max(buruk, abs((atas - bawah) / (2 * h) - gr[i]) / (abs(gr[i]) + 1e-6))
    return buruk


def simulasi(percepatan, u0, T, dt=0.02):
    """Integrasi RK4 untuk theta'' = percepatan(theta, w)."""
    f = lambda u: np.array([u[1], percepatan(u[0], u[1])])
    U = [np.array(u0, dtype=float)]
    for _ in range(int(round(T / dt))):
        u = U[-1]
        k1 = f(u)
        k2 = f(u + dt / 2 * k1)
        k3 = f(u + dt / 2 * k2)
        k4 = f(u + dt * k3)
        U.append(u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
    return np.arange(len(U)) * dt, np.array(U)


if __name__ == '__main__':
    print("=== JARINGAN SARAF: DINAMIKA BANDUL ===")
    rng = np.random.default_rng(0)
    x = rng.uniform(-2.5, 2.5, (2000, 2))
    y = -np.sin(x[:, :1]) + rng.normal(0, 0.05, (2000, 1))
    jaringan = JaringanSaraf([2, 24, 24, 1])
    print(f"Cek gradien: selisih relatif maksimum = {cek_gradien(jaringan, x[:20], y[:20]):.1e}")
    riwayat = jaringan.latih(x, y)
    uji = rng.uniform(-2.5, 2.5, (2000, 2))
    rms = np.sqrt(np.mean((jaringan.maju(uji)[-1][:, 0] + np.sin(uji[:, 0]))**2))
    print(f"Rugi akhir = {riwayat[-1]:.5f} (varians derau 0.00250), galat rms terhadap hukum sebenarnya = {rms:.4f}")
    t, benar = simulasi(lambda a, w: -np.sin(a), [2.0, 0.0], 20)
    _, ramal = simulasi(lambda a, w: jaringan.maju(np.array([[a, w]]))[-1][0, 0], [2.0, 0.0], 20)
    print(f"Galat ramalan sudut: {np.max(np.abs(benar - ramal)[t < 5, 0]):.3f} rad sampai t = 5, "
          f"{np.max(np.abs(benar - ramal)[:, 0]):.3f} rad sampai t = 20")
    luar = jaringan.maju(np.array([[5.0, 0.0]]))[-1][0, 0]
    print(f"Di luar data latih (theta = 5): jaringan {luar:.2f}, sebenarnya {-np.sin(5):.2f} -> jangan percaya ekstrapolasi")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ax[0].semilogy(riwayat)
    ax[0].axhline(0.0025, color="gray", ls=":")
    ax[0].set(xlabel="Epoch", ylabel="Rugi")
    ax[1].plot(t, benar[:, 0], label="Sebenarnya")
    ax[1].plot(t, ramal[:, 0], "--", label="Jaringan saraf")
    ax[1].set(xlabel="t", ylabel="θ (rad)")
    ax[1].legend()
    plt.show()
