"""
Pencocokan Kurva Nonlinier dengan algoritma Levenberg-Marquardt (LM).

Bila parameter p tidak muncul secara linier, misalnya y = A exp(-x/tau) + C,
persamaan normal harus diulang. LM menggabungkan Gauss-Newton dan gradient descent:
    (J^T J + lambda diag(J^T J)) dp = J^T r ,   r = y - f(x, p)
lambda diperkecil saat langkah berhasil dan diperbesar saat gagal.
"""
import numpy as np
import matplotlib.pyplot as plt


def jacobian(f, x, p):
    """Jacobian df/dp dengan beda pusat, ukuran len(x) x len(p)."""
    J = np.zeros((len(x), len(p)))
    for j in range(len(p)):
        h = 1e-6 * max(1.0, abs(p[j]))
        dp = np.zeros(len(p))
        dp[j] = h
        J[:, j] = (f(x, *(p + dp)) - f(x, *(p - dp))) / (2 * h)
    return J


def levenberg_marquardt(f, x, y, p0, tol=1e-10, maks_iter=200):
    """
    Mencocokkan f(x, p1, p2, ...) terhadap data (x, y).

    Parameter:
        f (callable) : model f(x, *p).
        p0 (list)    : tebakan awal parameter.
    Kembalian:
        tuple (p, galat_baku p).
    """
    x, y, p = np.asarray(x, dtype=float), np.asarray(y, dtype=float), np.array(p0, dtype=float)
    lam = 1e-3
    r = y - f(x, *p)
    S = r @ r
    for _ in range(maks_iter):
        J = jacobian(f, x, p)
        JTJ = J.T @ J
        while True:
            dp = np.linalg.solve(JTJ + lam * np.diag(np.diag(JTJ)), J.T @ r)
            r_baru = y - f(x, *(p + dp))
            S_baru = r_baru @ r_baru
            if S_baru <= S:
                lam = max(lam / 10, 1e-12)
                break
            lam *= 10
            if lam > 1e12:       # tidak ada langkah yang memperbaiki: sudah minimum
                S_baru, r_baru, dp = S, r, np.zeros_like(p)
                break
        p, r, S = p + dp, r_baru, S_baru
        if np.linalg.norm(dp) <= tol * (1 + np.linalg.norm(p)):
            break
    else:
        raise RuntimeError("Levenberg-Marquardt tidak konvergen.")
    J = jacobian(f, x, p)
    dof = len(x) - len(p)
    kov = np.linalg.inv(J.T @ J) * (S / dof if dof > 0 else np.nan)
    return p, np.sqrt(np.diag(kov))


if __name__ == '__main__':
    print("=== CURVE FITTING NONLINIER ===")
    model = lambda t, A, tau, C: A * np.exp(-t / tau) + C
    rng = np.random.default_rng(1)
    t = np.linspace(0, 10, 40)
    benar = (5.0, 2.0, 1.0)
    V = model(t, *benar) + rng.normal(0, 0.05, len(t))
    p, s = levenberg_marquardt(model, t, V, [1.0, 1.0, 0.0])
    print("Model pengosongan kapasitor V(t) = A exp(-t/tau) + C")
    for nama, v, e, b in zip(("A", "tau", "C"), p, s, benar):
        print(f"  {nama:4s} = {v:.4f} +/- {e:.4f}  (nilai asli {b})")
    plt.plot(t, V, "o", label="Data sintetis")
    plt.plot(t, model(t, *p), label="Hasil fitting")
    plt.xlabel("t (s)")
    plt.ylabel("V (volt)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
