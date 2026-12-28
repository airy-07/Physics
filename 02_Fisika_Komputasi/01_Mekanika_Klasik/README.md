# Modul 02.01: Mekanika Klasik

Mekanika klasik adalah tempat terbaik untuk mulai membuat simulasi, karena hasilnya mudah dibandingkan dengan rumus dan hukum kekekalan.

## Teori

Semua simulasi di sini berawal dari hukum II Newton, $m\ddot{\mathbf r} = \mathbf F$.

* **Gerak parabola:** $x = v_0\cos\theta\thinspace t$ dan $y = v_0\sin\theta\thinspace t - \frac12gt^2$. Dengan hambatan udara $\mathbf F = -\frac12\rho C_dA|\mathbf v|\mathbf v$, solusinya hanya dapat dicari secara numerik.
* **Osilator harmonik:** $m\ddot x + b\dot x + kx = F_0\cos\omega t$. Tanpa redaman, $\omega_0 = \sqrt{k/m}$. Dengan gaya luar, amplitudonya mencapai puncak di dekat $\omega_0$ (resonansi).
* **Bandul:** $\ddot\theta = -\frac gL\sin\theta$. Pendekatan sudut kecil memberi $T_0 = 2\pi\sqrt{L/g}$. Untuk amplitudo $\theta_0$, periode sebenarnya lebih panjang: $T \approx T_0(1 + \theta_0^2/16)$.
* **Pendulum ganda:** persamaannya diturunkan dari Lagrangian $\mathcal L = K - U$. Geraknya kacau bila energinya besar.
* **Gerak planet dan tiga benda:** gaya gravitasi $F = GMm/r^2$. Dua benda memiliki solusi elips, sedangkan tiga benda umumnya hanya dapat diselesaikan secara numerik.
* **Energi potensial:** $F = -dU/dx$. Titik setimbang memenuhi $U' = 0$, stabil bila $U'' > 0$. Frekuensi ayunan kecilnya $\omega = \sqrt{U''/m}$.
* **Analisis gaya:** benda di bidang miring mulai meluncur bila $\tan\theta > \mu_s$. Gaya batang pada rangka diperoleh dari SPL kesetimbangan setiap simpul.
* **Torsi motor:** $\tau = I\alpha + \tau_{beban}$ dan $P = \tau\omega$. Roda gigi memperbesar torsi dan memperkecil putaran dengan rasio yang sama.

## Memeriksa simulasi

1. Energi total harus tetap bila tidak ada gesekan.
2. Momentum total harus tetap bila tidak ada gaya luar.
3. Untuk parameter yang memiliki rumus, bandingkan hasilnya.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_gerak_lurus.py`](Python/01_gerak_lurus.py) | Python | Gerak Lurus Beraturan (GLB) dan Berubah Beraturan (GLBB) |
| [`02_gerak_jatuh_bebas.py`](Python/02_gerak_jatuh_bebas.py) | Python | Gerak Jatuh Bebas, tanpa dan dengan hambatan udara |
| [`03_gerak_parabola.py`](Python/03_gerak_parabola.py) | Python | Gerak Parabola, tanpa dan dengan hambatan udara |
| [`04_osilator_harmonik.py`](Python/04_osilator_harmonik.py) | Python | Osilator Harmonik Sederhana: m x'' = -k x |
| [`05_osilator_teredam.py`](Python/05_osilator_teredam.py) | Python | Osilator Teredam dan Terpaksa: m x'' + c x' + k x = F0 cos(w t) |
| [`06_pendulum_sederhana.py`](Python/06_pendulum_sederhana.py) | Python | Pendulum Sederhana tanpa pendekatan sudut kecil |
| [`07_pendulum_ganda.py`](Python/07_pendulum_ganda.py) | Python | Pendulum Ganda: contoh gerak kacau (chaos) |
| [`08_gerak_planet.py`](Python/08_gerak_planet.py) | Python | Gerak Planet mengelilingi Matahari dan Tiga Hukum Kepler |
| [`09_three_body_problem.py`](Python/09_three_body_problem.py) | Python | Masalah Tiga Benda |
| [`10_energi_potensial.py`](Python/10_energi_potensial.py) | Python | Energi Potensial, Gaya, dan Kestabilan Titik Setimbang |
| [`11_analisis_gaya_mekanik.py`](Python/11_analisis_gaya_mekanik.py) | Python | Analisis Gaya: bidang miring dan rangka batang (truss) |
| [`12_perhitungan_torsi_motor.py`](Python/12_perhitungan_torsi_motor.py) | Python | Perhitungan Torsi Motor |
| [`04_osilator_harmonik.m`](MATLAB/04_osilator_harmonik.m) | MATLAB/Octave | Simulasi m*x'' = -k*x dengan metode velocity Verlet |
| [`06_pendulum_sederhana.m`](MATLAB/06_pendulum_sederhana.m) | MATLAB/Octave | Periode eksak pendulum: T = 4 sqrt(L/g) K(sin(theta0/2)) |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/01_Mekanika_Klasik"
python "Python/01_gerak_lurus.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Carilah sudut tembak yang memberi jangkauan terjauh bila ada hambatan udara. Lebih besar atau lebih kecil dari 45 derajat?
2. Ubah redaman osilator sampai tercapai redaman kritis.
