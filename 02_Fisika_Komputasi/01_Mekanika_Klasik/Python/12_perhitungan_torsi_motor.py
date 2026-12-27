"""
Perhitungan Torsi Motor.

Torsi untuk mempercepat beban di ujung lengan atau lewat puli:
    tau = I alpha + tau_beban + tau_gesek
    P   = tau w ,   tau_motor = tau_beban / (N eta)
dengan N rasio reduksi roda gigi dan eta efisiensinya. Inersia rotor J_m yang dilihat
dari sisi beban menjadi N^2 J_m.
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

GRAVITASI_G = 9.80665


def torsi_lengan(m_beban, L, m_lengan=0.0, sudut=0.0, alpha=0.0):
    """
    Torsi (N m) di sendi untuk mengangkat lengan robot.

    Parameter:
        m_beban, m_lengan (kg) : massa di ujung dan massa lengan (batang homogen).
        L (m)                  : panjang lengan.
        sudut (derajat)        : sudut lengan terhadap horizontal.
        alpha (rad/s^2)        : percepatan sudut.
    """
    gravitasi = (m_beban + m_lengan / 2) * GRAVITASI_G * L * np.cos(np.radians(sudut))
    inersia = (m_beban + m_lengan / 3) * L**2
    return gravitasi + inersia * alpha


def torsi_pengangkat(m, r, a=0.0):
    """Torsi (N m) pada drum berjari-jari r (m) untuk mengangkat massa m (kg) dengan percepatan a."""
    return m * (GRAVITASI_G + a) * r


def kebutuhan_motor(torsi_beban, rpm_beban, rasio=1.0, efisiensi=1.0, faktor_aman=1.5):
    """
    Kebutuhan motor di belakang roda gigi.

    Kembalian:
        dict: torsi motor (N m), putaran motor (rpm), daya (W), sudah termasuk faktor aman.
    """
    if not 0 < efisiensi <= 1:
        raise ValueError("Efisiensi harus di antara 0 dan 1.")
    torsi = faktor_aman * torsi_beban / (rasio * efisiensi)
    rpm = rpm_beban * rasio
    return {"torsi": torsi, "rpm": rpm, "daya": torsi * rpm * 2 * np.pi / 60}


if __name__ == '__main__':
    print("=== PERHITUNGAN TORSI MOTOR ===")
    m, L = tanya("Massa beban (kg)", 0.5), tanya("Panjang lengan (m)", 0.3)
    tau = torsi_lengan(m, L, m_lengan=0.2, alpha=2.0)
    print(f"Torsi maksimum lengan robot = {tau:.3f} N m = {tau / GRAVITASI_G * 100:.1f} kgf cm")
    for N in (1, 20, 50, 100):
        k = kebutuhan_motor(tau, 20, N, 1.0 if N == 1 else 0.8)
        print(f"  Rasio {N:3d}:1 -> motor {k['torsi'] * 1000:7.1f} mN m pada {k['rpm']:5.0f} rpm, daya {k['daya']:.2f} W")
    tau = torsi_pengangkat(50, 0.1, 0.5)
    k = kebutuhan_motor(tau, 60, 25, 0.85)
    print(f"Derek 50 kg, drum 10 cm, 60 rpm: torsi drum {tau:.1f} N m, motor {k['torsi']:.2f} N m, daya {k['daya']:.0f} W")
