# Proyek 04.07: Simulasi Pendulum Ganda

Contoh sederhana sistem kacau: gerak yang sepenuhnya deterministik tetapi tidak dapat diramalkan dalam waktu lama.

![Animasi pendulum ganda](hasil/pendulum_ganda.gif)

![Kekacauan](hasil/kekacauan.png)

## Model

Persamaan gerak diturunkan dari Lagrangian $\mathcal L = K - U$ dengan sudut $\theta_1$ dan $\theta_2$, lalu diselesaikan dengan RK4.

Untuk sudut kecil dengan massa dan panjang yang sama, terdapat dua ragam normal:

$$\omega^2 = (2 \mp \sqrt2)\frac gL,\qquad \theta_2 = \pm\sqrt2\,\theta_1$$

Untuk simpangan besar, dua lintasan yang awalnya hampir sama berpisah sebagai $d(t) \approx d_0e^{\lambda t}$. Nilai $\lambda > 0$ disebut **eksponen Lyapunov** dan menjadi tanda kekacauan.

## Hasil

* Frekuensi ragam normal cocok dengan teori sampai empat angka.
* Selisih awal $10^{-6}$ rad menjadi beberapa radian dalam 20 detik.
* Eksponen Lyapunov hampir nol untuk simpangan 5 derajat dan sekitar 0,8 per detik untuk 120 derajat.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`animasi_pendulum.py`](animasi_pendulum.py) | Python | Animasi pendulum ganda |
| [`pendulum_ganda.py`](pendulum_ganda.py) | Python | Pendulum Ganda dan Kekacauan (Chaos) |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/07_Simulasi_Pendulum_Ganda"
python "animasi_pendulum.py"
```

## Pengembangan

1. Buat peta eksponen Lyapunov terhadap sudut awal.
2. Tambahkan gesekan dan amati hilangnya kekacauan.
