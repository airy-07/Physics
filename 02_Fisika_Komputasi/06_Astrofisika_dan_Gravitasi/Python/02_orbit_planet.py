"""
Orbit Planet dari syarat awal, elemen orbit, dan presesi perihelion Merkurius.

    energi  : eps = v^2/2 - GM/r ,  a = -GM/(2 eps)
    e       = sqrt(1 + 2 eps h^2/GM^2) ,  h = |r x v|
Relativitas umum menambah suku percepatan -3 GM h^2/(c^2 r^4), sehingga perihelion
bergeser 6 pi GM / [c^2 a (1 - e^2)] rad setiap orbit. Satuan: AU dan tahun.
"""
import numpy as np
import matplotlib.pyplot as plt

GM = 4 * np.pi**2
C_AU = 63241.077            # kecepatan cahaya (AU/tahun)
DETIK_BUSUR = 180 * 3600 / np.pi


def elemen_orbit(r, v):
    """Sumbu semi-mayor (AU), eksentrisitas, dan periode (tahun) dari posisi dan kecepatan."""
    eps = np.dot(v, v) / 2 - GM / np.linalg.norm(r)
    if eps >= 0:
        raise ValueError("Orbit tidak terikat (parabola atau hiperbola).")
    h = r[0] * v[1] - r[1] * v[0]
    a = -GM / (2 * eps)
    return a, np.sqrt(max(0.0, 1 + 2 * eps * h**2 / GM**2)), a**1.5


def orbit(r0, v0, T, n, faktor_gr=0.0):
    """
    Orbit RK4; faktor_gr mengalikan koreksi relativitas umum (0 = Newton, 1 = nyata).

    Kembalian:
        ndarray (n + 1, 4) berisi (x, y, vx, vy).
    """
    h2 = (r0[0] * v0[1] - r0[1] * v0[0])**2
    beta = faktor_gr * 3 * h2 / C_AU**2

    def f(u):
        r2 = u[0]**2 + u[1]**2
        k = -GM / r2**1.5 * (1 + beta / r2)
        return np.array([u[2], u[3], k * u[0], k * u[1]])

    u, dt = np.zeros((n + 1, 4)), T / n
    u[0] = *r0, *v0
    for i in range(n):
        k1 = f(u[i])
        k2 = f(u[i] + dt / 2 * k1)
        k3 = f(u[i] + dt / 2 * k2)
        k4 = f(u[i] + dt * k3)
        u[i + 1] = u[i] + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return u


def sudut_perihelion(u):
    """Arah perihelion (rad) tiap langkah dari vektor eksentrisitas (Laplace-Runge-Lenz)."""
    x, y, vx, vy = u.T
    h, r = x * vy - y * vx, np.hypot(x, y)
    return np.unwrap(np.arctan2(-vx * h / GM - y / r, vy * h / GM - x / r))


if __name__ == '__main__':
    print("=== ORBIT PLANET ===")
    for faktor in (0.8, 1.0, 1.2):
        a, e, T = elemen_orbit([1, 0], [0, faktor * 2 * np.pi])
        print(f"  v = {faktor:.1f} x laju melingkar di 1 AU: a = {a:.3f} AU, e = {e:.3f}, T = {T:.3f} tahun")
    a, e = 0.387098, 0.205630
    awal = [a * (1 - e), 0], [0, np.sqrt(GM / a * (1 + e) / (1 - e))]
    T, faktor = a**1.5, 1000.0          # efek diperbesar 1000 kali agar terukur dalam simulasi singkat
    n_orbit = 5
    geser = {f: sudut_perihelion(orbit(*awal, n_orbit * T, n_orbit * 4000, f)) for f in (0.0, faktor)}
    # bandingkan pada aphelion yang sama, yaitu akhir simulasi
    per_orbit = (geser[faktor][-1] - geser[0.0][-1]) / n_orbit / faktor
    abad = per_orbit * 100 / T * DETIK_BUSUR
    teori = 6 * np.pi * GM / (C_AU**2 * a * (1 - e**2)) * 100 / T * DETIK_BUSUR
    print(f"  Presesi Merkurius: simulasi {abad:.2f}, teori {teori:.2f} detik busur per abad")
    u = orbit(*awal, 6 * T, 24_000, 5e4)
    plt.plot(u[:, 0], u[:, 1], lw=0.8)
    plt.plot(0, 0, "y*", ms=15, markeredgecolor="k")
    plt.gca().set_aspect("equal")
    plt.title("Presesi perihelion (diperbesar 50.000 kali)")
    plt.xlabel("x (AU)")
    plt.ylabel("y (AU)")
    plt.show()
