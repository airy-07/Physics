"""
Gerak Parabola, tanpa dan dengan hambatan udara.

Tanpa hambatan: x = v0 cos(a) t ,  y = v0 sin(a) t - g t^2 / 2
    jangkauan R = v0^2 sin(2a) / g ,  tinggi maks H = v0^2 sin^2(a) / (2g)
Dengan hambatan kuadratik: dv/dt = -g j - b |v| v ,  b = rho C_d A / (2m).
Hambatan memperpendek jangkauan dan menurunkan sudut terbaik di bawah 45 derajat.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

GRAVITASI_G = 9.80665


def lintasan(v0, sudut, b=0.0, dt=1e-3):
    """
    Lintasan proyektil dari tanah sampai kembali ke tanah (RK4).

    Parameter:
        v0 (float)    : laju awal (m/s).
        sudut (float) : sudut elevasi (derajat).
        b (float)     : rho C_d A / (2 m) dalam 1/m; nol berarti tanpa hambatan.
    Kembalian:
        ndarray (N, 2) berisi titik (x, y); baris terakhir tepat di tanah.
    """
    f = lambda u: np.array([u[2], u[3], -b * np.hypot(u[2], u[3]) * u[2],
                            -GRAVITASI_G - b * np.hypot(u[2], u[3]) * u[3]])
    s = np.radians(sudut)
    u = np.array([0.0, 0.0, v0 * np.cos(s), v0 * np.sin(s)])
    titik = [u[:2]]
    while True:
        k1 = f(u)
        k2 = f(u + dt / 2 * k1)
        k3 = f(u + dt / 2 * k2)
        k4 = f(u + dt * k3)
        baru = u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if baru[1] < 0:
            titik.append(u[:2] + u[1] / (u[1] - baru[1]) * (baru[:2] - u[:2]))
            return np.array(titik)
        u = baru
        titik.append(u[:2])


if __name__ == '__main__':
    print("=== GERAK PARABOLA ===")
    v0, sudut = tanya("Laju awal (m/s)", 30.0), tanya("Sudut (derajat)", 45.0)
    b = 0.0053      # kira-kira bola bisbol
    p = lintasan(v0, sudut)
    s = np.radians(sudut)
    print(f"Jangkauan numerik {p[-1, 0]:.4f} m, teori {v0**2 * np.sin(2 * s) / GRAVITASI_G:.4f} m")
    print(f"Tinggi maks numerik {p[:, 1].max():.4f} m, teori {(v0 * np.sin(s))**2 / (2 * GRAVITASI_G):.4f} m")
    print(f"Dengan hambatan (b = {b}/m): jangkauan {lintasan(v0, sudut, b)[-1, 0]:.2f} m")
    calon = np.arange(30, 50, 1.0)
    R = [lintasan(v0, a, b, 5e-3)[-1, 0] for a in calon]
    print(f"Sudut terbaik dengan hambatan: {calon[np.argmax(R)]:.0f} derajat")
    for a in (30, 45, 60):
        q = lintasan(v0, a)
        garis, = plt.plot(q[:, 0], q[:, 1], "--", alpha=0.6)
        q = lintasan(v0, a, b)
        plt.plot(q[:, 0], q[:, 1], color=garis.get_color(), label=f"{a}° (garis putus: tanpa hambatan)")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
