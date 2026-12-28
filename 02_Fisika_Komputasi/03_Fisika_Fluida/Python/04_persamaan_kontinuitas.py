"""
Persamaan Kontinuitas: kekekalan massa fluida.

    tak termampatkan, satu dimensi : A1 v1 = A2 v2
    bentuk umum                    : d(rho)/dt + div(rho v) = 0
    tak termampatkan, 2D           : du/dx + dv/dy = 0
Medan kecepatan dari fungsi arus, u = dpsi/dy dan v = -dpsi/dx, selalu bebas
divergensi. Contoh: aliran potensial mengelilingi silinder.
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


def kecepatan_kedua(v1, D1, D2):
    """Kecepatan di pipa berdiameter D2 dari kecepatan v1 di pipa berdiameter D1."""
    return v1 * (D1 / D2)**2


def divergensi(u, v, dx, dy):
    """Divergensi medan 2D (sumbu 0 = x, sumbu 1 = y) di titik dalam, beda pusat."""
    return ((u[2:, 1:-1] - u[:-2, 1:-1]) / (2 * dx) + (v[1:-1, 2:] - v[1:-1, :-2]) / (2 * dy))


def aliran_silinder(X, Y, U=1.0, a=1.0):
    """Kecepatan (u, v) aliran potensial di luar silinder berjari-jari a."""
    r2 = X**2 + Y**2
    return U * (1 - a**2 * (X**2 - Y**2) / r2**2), -2 * U * a**2 * X * Y / r2**2


if __name__ == '__main__':
    print("=== PERSAMAAN KONTINUITAS ===")
    v1 = tanya("Kecepatan di selang 2 cm (m/s)", 1.5)
    for D2 in (0.02, 0.01, 0.005):
        print(f"  Ujung {1000 * D2:4.0f} mm: v = {kecepatan_kedua(v1, 0.02, D2):.2f} m/s")
    for n in (101, 201, 401):
        x = np.linspace(1.5, 3, n)
        X, Y = np.meshgrid(x, x, indexing="ij")
        d = divergensi(*aliran_silinder(X, Y), x[1] - x[0], x[1] - x[0])
        print(f"  Divergensi maksimum aliran silinder, kisi {n}: {np.max(np.abs(d)):.1e}")
    x = np.linspace(-3, 3, 300)
    X, Y = np.meshgrid(x, x)
    with np.errstate(divide="ignore", invalid="ignore"):
        u, v = aliran_silinder(X, Y)
    dalam = X**2 + Y**2 < 1
    u[dalam] = v[dalam] = np.nan
    plt.streamplot(X, Y, u, v, color=np.hypot(u, v), cmap="viridis", density=1.5)
    plt.colorbar(label="|v|/U")
    plt.gca().add_patch(plt.Circle((0, 0), 1, color="gray"))
    plt.gca().set_aspect("equal")
    plt.title("Aliran mengelilingi silinder")
    plt.show()
