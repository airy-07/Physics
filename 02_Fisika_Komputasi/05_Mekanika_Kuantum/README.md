# Modul 02.05: Mekanika Kuantum

Modul ini menyelesaikan persamaan Schrodinger satu dimensi, dengan rumus eksak dan dengan metode numerik.

## Teori

$$-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + V(x)\psi = E\psi,\qquad i\hbar\frac{\partial\psi}{\partial t} = \hat H\psi$$

| Sistem | Energi |
| :--- | :--- |
| Kotak selebar $L$ | $E_n = n^2\pi^2\hbar^2/(2mL^2)$, $n = 1, 2, \dots$ |
| Osilator harmonik | $E_n = \hbar\omega(n + \frac12)$, $n = 0, 1, \dots$ |
| Sumur berhingga | akar persamaan $z\tan z = \sqrt{z_0^2 - z^2}$ (genap) dan $-z\cot z = \sqrt{z_0^2 - z^2}$ (ganjil) |

**Terobosan (tunneling).** Partikel dengan $E < V_0$ tetap berpeluang menembus penghalang selebar $a$, kira-kira sebanding dengan $e^{-2\kappa a}$ dengan $\kappa = \sqrt{2m(V_0-E)}/\hbar$. Mikroskop STM memanfaatkan kepekaan eksponensial ini.

**Beda hingga.** Turunan kedua diganti selisih, sehingga $\hat H$ menjadi matriks tridiagonal. Nilai eigennya adalah tingkat energi. Cara ini berlaku untuk bentuk potensial apa pun.

**Metode variasional.** Untuk fungsi coba apa pun berlaku $\langle\hat H\rangle \ge E_0$. Parameter fungsi coba dipilih agar $\langle\hat H\rangle$ minimum.

**Split-operator.** Evolusi waktu dibagi menjadi bagian potensial di ruang posisi dan bagian kinetik di ruang momentum memakai FFT. Norma kekal sampai ketelitian mesin.

## Memeriksa hasil

* $\int|\psi|^2dx = 1$ dan $\Delta x\Delta p \ge \hbar/2$.
* Fungsi gelombang ke-$n$ memiliki $n-1$ simpul bila dihitung mulai dari $n = 1$.
* Hasil tidak boleh berubah bila kisi diperhalus atau daerahnya diperlebar.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_partikel_dalam_kotak_1d.py`](Python/01_partikel_dalam_kotak_1d.py) | Python | Partikel dalam Kotak 1D (sumur potensial tak hingga) |
| [`02_osilator_harmonik_kuantum.py`](Python/02_osilator_harmonik_kuantum.py) | Python | Osilator Harmonik Kuantum (satuan hbar = m = w = 1) |
| [`03_tunneling_effect.py`](Python/03_tunneling_effect.py) | Python | Efek Terobosan (Tunneling) pada penghalang persegi setinggi V0 dan selebar a |
| [`04_schrodinger_finite_difference.py`](Python/04_schrodinger_finite_difference.py) | Python | Persamaan Schrodinger 1D tak bergantung waktu dengan beda hingga (hbar = m = 1) |
| [`05_potensial_sumur_hingga.py`](Python/05_potensial_sumur_hingga.py) | Python | Sumur Potensial Berhingga (kedalaman V0, lebar 2a) |
| [`06_metode_variational.py`](Python/06_metode_variational.py) | Python | Metode Variasional |
| [`07_wave_packet_evolution.py`](Python/07_wave_packet_evolution.py) | Python | Evolusi Paket Gelombang dengan metode split-operator Fourier (hbar = m = 1) |
| [`04_schrodinger_finite_difference.m`](MATLAB/04_schrodinger_finite_difference.m) | MATLAB/Octave | -1/2 psi'' + V psi = E psi (hbar = m = 1) |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/05_Mekanika_Kuantum"
python "Python/01_partikel_dalam_kotak_1d.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Ubah kedalaman sumur berhingga sampai hanya tersisa satu keadaan terikat.
2. Bandingkan peluang terobosan paket gelombang dengan hasil gelombang bidang.
