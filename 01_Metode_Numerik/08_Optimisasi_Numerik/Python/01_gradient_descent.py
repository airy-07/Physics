"""
Gradient Descent dengan pencarian garis Armijo.

    x_(k+1) = x_k - a_k grad f(x_k)
Panjang langkah a_k diperkecil separuh (backtracking) sampai memenuhi syarat Armijo
    f(x - a g) <= f(x) - c a ||g||^2 .
Arah -grad f selalu menurunkan f, tetapi pada lembah sempit lintasannya zig-zag dan
konvergensinya lambat (linier, tergantung bilangan kondisi Hessian).
"""
import numpy as np
import matplotlib.pyplot as plt


def gradien_numerik(f, x, h=6e-6):
    """Gradien f dengan beda pusat."""
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])


def gradient_descent(f, x0, grad=None, tol=1e-6, maks_iter=100_000, c=1e-4):
    """
    Meminimumkan f mulai dari x0.

    Parameter:
        f (callable)    : fungsi skalar dari vektor.
        x0 (list)       : titik awal.
        grad (callable) : gradien; bila None dihitung numerik.
        tol (float)     : berhenti bila ||grad f|| < tol.
    Kembalian:
        ndarray: lintasan semua titik (baris terakhir = minimum).
    """
    grad = grad or (lambda x: gradien_numerik(f, x))
    x, a = np.array(x0, dtype=float), 1.0
    lintasan = [x]
    for _ in range(maks_iter):
        g = grad(x)
        if np.linalg.norm(g) < tol:
            return np.array(lintasan)
        fx = f(x)
        a *= 2                          # coba langkah lebih panjang dari sebelumnya
        while f(x - a * g) > fx - c * a * (g @ g):
            a /= 2
            if a < 1e-16:
                return np.array(lintasan)
        x = x - a * g
        lintasan.append(x)
    raise RuntimeError("Gradient descent belum konvergen.")


if __name__ == '__main__':
    print("=== GRADIENT DESCENT ===")
    kuadrat = lambda x: (x[0] - 1)**2 + 10 * (x[1] + 2)**2
    L = gradient_descent(kuadrat, [5, 5], lambda x: np.array([2 * (x[0] - 1), 20 * (x[1] + 2)]))
    print(f"Fungsi kuadratik: minimum di {L[-1]}, {len(L) - 1} iterasi (eksak [1, -2])")
    rosen = lambda x: (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2
    d_rosen = lambda x: np.array([-2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0]**2), 200 * (x[1] - x[0]**2)])
    R = gradient_descent(rosen, [-1.2, 1.0], d_rosen, tol=1e-5)
    print(f"Fungsi Rosenbrock: minimum di {R[-1]}, {len(R) - 1} iterasi (eksak [1, 1])")
    X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 200), np.linspace(-0.5, 1.8, 200))
    plt.contour(X, Y, rosen([X, Y]), np.logspace(-1, 3, 15), cmap="viridis")
    plt.plot(R[:, 0], R[:, 1], "r.-", ms=3, lw=0.6, label="Lintasan")
    plt.plot(1, 1, "k*", ms=12, label="Minimum")
    plt.title("Gradient descent pada fungsi Rosenbrock")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()
