# Modul 01.06: Persamaan Diferensial Biasa (ODE)

Hukum Newton, peluruhan radioaktif, dan rangkaian listrik semuanya berupa persamaan diferensial biasa. Semua metode di sini menyelesaikan sistem orde satu

$$\frac{d\mathbf{y}}{dt} = \mathbf{f}(t, \mathbf{y}),\qquad \mathbf{y}(t_0) = \mathbf{y}_0$$

Persamaan orde dua diubah dulu menjadi dua persamaan orde satu. Contohnya $\ddot x = a(x, v)$ menjadi $\dot x = v$ dan $\dot v = a$.

## Teori

$$\text{Euler:}\quad y_{n+1} = y_n + h f(t_n, y_n)$$

$$\text{RK4:}\quad y_{n+1} = y_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$$

dengan $k_1 = f(t_n, y_n)$, $k_2 = f(t_n+\frac h2, y_n+\frac h2k_1)$, $k_3 = f(t_n+\frac h2, y_n+\frac h2k_2)$, dan $k_4 = f(t_n+h, y_n+hk_3)$.

| Metode | Orde | Evaluasi $f$ per langkah | Catatan |
| :--- | :---: | :---: | :--- |
| Euler | 1 | 1 | hanya untuk belajar |
| Heun | 2 | 2 | prediktor-korektor sederhana |
| Titik tengah dan keluarga RK2 | 2 | 2 | berbeda pada letak titik ujinya |
| RK4 | 4 | 4 | pilihan umum |
| RK45 Dormand-Prince | 5(4) | 6 | langkah menyesuaikan galat |
| Adams-Bashforth-Moulton | 4 | 2 | memakai nilai langkah sebelumnya, dimulai dengan RK4 |

**Kestabilan.** Untuk $y' = -\lambda y$, Euler hanya stabil bila $h < 2/\lambda$. Persamaan yang memiliki skala waktu sangat berbeda disebut kaku (*stiff*) dan sebaiknya diselesaikan dengan metode implisit.

**Langkah adaptif.** RK45 menghitung solusi orde 5 dan orde 4 dari kemiringan yang sama. Selisihnya menjadi taksiran galat, lalu langkah berikutnya diatur $h_{baru} = 0{,}9\thinspace h\thinspace (1/err)^{1/5}$.

**Metode simplektik.** Untuk simulasi mekanika jangka panjang, integrator Verlet dan leapfrog menjaga energi agar hanya berosilasi dan tidak menumpuk. Keduanya dipakai di [Modul 02.06](../../02_Fisika_Komputasi/06_Astrofisika_dan_Gravitasi/README.md) dan [Modul 05.05](../../05_Topik_Advanced/05_Molecular_Dynamics/README.md).

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_metode_euler.py`](Python/01_metode_euler.py) | Python | Metode Euler untuk masalah nilai awal y' = f(t, y), y(t0) = y0 |
| [`02_metode_heun.py`](Python/02_metode_heun.py) | Python | Metode Heun (Euler yang diperbaiki) untuk y' = f(t, y) |
| [`03_metode_midpoint.py`](Python/03_metode_midpoint.py) | Python | Metode Titik Tengah (Midpoint) untuk y' = f(t, y) |
| [`04_runge_kutta_2.py`](Python/04_runge_kutta_2.py) | Python | Keluarga Metode Runge-Kutta Orde 2 (RK2) |
| [`05_runge_kutta_4.py`](Python/05_runge_kutta_4.py) | Python | Metode Runge-Kutta Orde 4 (RK4) klasik untuk y' = f(t, y) |
| [`06_adaptive_rk45.py`](Python/06_adaptive_rk45.py) | Python | Runge-Kutta Adaptif RK45 (Dormand-Prince) |
| [`07_predictor_corrector.py`](Python/07_predictor_corrector.py) | Python | Metode Prediktor-Korektor Adams-Bashforth-Moulton orde 4 (multistep) |
| [`08_sistem_ode.py`](Python/08_sistem_ode.py) | Python | Sistem ODE dan ODE Orde Tinggi |
| [`01_metode_euler.m`](MATLAB/01_metode_euler.m) | MATLAB/Octave | Menyelesaikan y' = f(t, y) dengan Euler maju, galat O(h) |
| [`05_runge_kutta_4.m`](MATLAB/05_runge_kutta_4.m) | MATLAB/Octave | Menyelesaikan y' = f(t, y) dengan RK4, galat O(h^4) |
| [`01_metode_euler.xlsx`](Excel/01_metode_euler.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE"
python "Python/01_metode_euler.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Simulasikan osilator harmonik 100 periode dengan Euler dan RK4, lalu bandingkan energinya.
2. Tentukan batas $h$ untuk Euler pada peluruhan dengan waktu paruh 5 menit.
