"""
Physics-Informed Neural Network (PINN) dengan NumPy.

Jaringan u(t) dilatih agar memenuhi persamaan diferensial, tanpa data solusi:
    u'' + 2 g u' + w^2 u = 0 ,   u(0) = 1 ,  u'(0) = 0
Syarat awal dipenuhi secara tepat dengan u(t) = 1 + t^2 N(t). Rugi = rata-rata kuadrat
sisa persamaan di titik-titik kolokasi. Turunan N terhadap t dihitung analitik untuk satu
lapisan tersembunyi N(t) = sum v tanh(w t + b), dan pelatihan memakai Levenberg-Marquardt
karena masalahnya berupa kuadrat terkecil berukuran kecil.
"""
import numpy as np
import matplotlib.pyplot as plt

GAMMA, OMEGA = 0.2, 2.0


def pisah(p):
    """Memecah vektor parameter menjadi (w, b, v)."""
    return np.split(p, 3)


def jaringan(t, p):
    """N, N', N'' dan bahan turunannya untuk satu lapisan tersembunyi."""
    w, b, v = pisah(p)
    s = np.tanh(np.outer(t, w) + b)
    d1 = 1 - s**2                                   # tanh'
    d2 = -2 * s * d1                                # tanh''
    d3 = -2 * d1 * (1 - 3 * s**2)                   # tanh'''
    return (s @ v, d1 @ (v * w), d2 @ (v * w**2)), (s, d1, d2, d3)


def solusi(t, p):
    """Solusi coba u(t) yang memenuhi syarat awal."""
    return 1 + t**2 * jaringan(t, p)[0][0]


def sisa_dan_jacobian(t, p):
    """
    Sisa persamaan diferensial dan turunannya terhadap parameter.

    Dengan u = 1 + t^2 N: u' = 2tN + t^2 N', u'' = 2N + 4tN' + t^2 N''.
    """
    (N, N1, N2), (s, d1, d2, d3) = jaringan(t, p)
    w, _, v = pisah(p)
    a0 = 2 + 4 * GAMMA * t + OMEGA**2 * t**2        # koefisien N, N', N'' dalam sisa
    a1 = 4 * t + 2 * GAMMA * t**2
    a2 = t**2
    r = a0 * N + a1 * N1 + a2 * N2 + OMEGA**2
    A0, A1, A2, T = a0[:, None], a1[:, None], a2[:, None], t[:, None]
    Jb = v * (A0 * d1 + A1 * w * d2 + A2 * w**2 * d3)
    Jw = T * Jb + v * (A1 * d1 + 2 * A2 * w * d2)
    Jv = A0 * s + A1 * w * d1 + A2 * w**2 * d2
    return r, np.hstack([Jw, Jb, Jv])


def latih(t, neuron=20, iterasi=400, seed=0):
    """Levenberg-Marquardt. Mengembalikan (parameter, riwayat rugi)."""
    rng = np.random.default_rng(seed)
    T = t[-1]
    w = rng.choice([-1, 1], neuron) * rng.uniform(1, 3, neuron)
    p = np.concatenate([w, -w * np.linspace(0, T, neuron), rng.normal(0, 0.1, neuron)])     # pusat tersebar
    lam, (r, J) = 1e-2, sisa_dan_jacobian(t, p)
    riwayat = [np.mean(r**2)]
    for _ in range(iterasi):
        H, g = J.T @ J, J.T @ r
        baru = p - np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-10), g)
        r2, J2 = sisa_dan_jacobian(t, baru)
        if np.sum(r2**2) < np.sum(r**2):
            p, r, J, lam = baru, r2, J2, max(lam / 3, 1e-12)
        else:
            lam *= 4
            if lam > 1e12:
                break
        riwayat.append(np.mean(r**2))
    return p, riwayat


def eksak(t):
    """Solusi eksak osilator teredam."""
    w = np.sqrt(OMEGA**2 - GAMMA**2)
    return np.exp(-GAMMA * t) * (np.cos(w * t) + GAMMA / w * np.sin(w * t))


if __name__ == '__main__':
    print("=== PINN: OSILATOR TEREDAM ===")
    t = np.linspace(0, 6, 120)
    p0 = np.random.default_rng(1).normal(size=60)
    _, J = sisa_dan_jacobian(t, p0)
    h = 1e-6
    numerik = np.column_stack([(sisa_dan_jacobian(t, p0 + h * e)[0] - sisa_dan_jacobian(t, p0 - h * e)[0]) / (2 * h) for e in np.eye(60)])
    print(f"Cek Jacobian terhadap beda hingga: {np.max(np.abs(J - numerik)) / np.max(np.abs(J)):.1e}")
    p, riwayat = latih(t)
    s = np.linspace(0, 6, 601)
    print(f"Rugi {riwayat[0]:.1e} -> {riwayat[-1]:.1e} dalam {len(riwayat) - 1} iterasi")
    print(f"Galat maksimum terhadap solusi eksak = {np.max(np.abs(solusi(s, p) - eksak(s))):.1e}")
    luar = np.array([7.0, 8.0])
    print(f"Di luar daerah latih t = 7, 8: galat {np.abs(solusi(luar, p) - eksak(luar)).round(2)}")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ax[0].semilogy(riwayat)
    ax[0].set(xlabel="Iterasi", ylabel="Rata-rata kuadrat sisa")
    s = np.linspace(0, 7.5, 400)
    ax[1].plot(s, eksak(s), label="Eksak")
    ax[1].plot(s, solusi(s, p), "--", label="PINN")
    ax[1].axvspan(6, 7.5, alpha=0.2, label="Di luar daerah latih")
    ax[1].set(xlabel="t", ylabel="u", ylim=(-1.5, 1.5))
    ax[1].legend()
    plt.show()
