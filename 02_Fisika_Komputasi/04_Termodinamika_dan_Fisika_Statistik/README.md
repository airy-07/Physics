# Modul 02.04: Termodinamika dan Fisika Statistik

Fisika statistik menjelaskan sifat makroskopik, seperti suhu, tekanan, dan magnetisasi, dari perilaku sangat banyak partikel. Bilangan acak menjadi alat utamanya.

## Teori

* **Gas ideal:** $PV = nRT$. Usaha proses isotermal $W = nRT\ln(V_2/V_1)$, dan proses adiabatik memenuhi $PV^\gamma$ tetap.
* **Maxwell-Boltzmann:** $f(v) = 4\pi\left(\frac{m}{2\pi k_BT}\right)^{3/2}v^2e^{-mv^2/2k_BT}$, dengan $v_{rms} = \sqrt{3k_BT/m}$.
* **Langkah acak:** $\langle x^2\rangle = N$ untuk langkah satuan. Hubungan ini setara dengan difusi, $\langle x^2\rangle = 2Dt$. Langkah yang tidak boleh berpotongan menyebar lebih jauh; di dua dimensi $\langle R^2\rangle \sim N^{3/2}$.
* **Distribusi Boltzmann:** peluang keadaan berenergi $E$ sebanding dengan $e^{-E/k_BT}$.

**Algoritma Metropolis** membangkitkan keadaan menurut distribusi Boltzmann. Perubahan yang diusulkan diterima dengan peluang

$$P = \min\left(1, e^{-\Delta E/k_BT}\right)$$

**Model Ising** $E = -J\sum_{\langle ij\rangle}s_is_j$ dengan $s_i = \pm1$ adalah model magnet paling sederhana. Di satu dimensi tidak ada transisi fase. Di dua dimensi terdapat suhu kritis eksak

$$\frac{k_BT_c}{J} = \frac{2}{\ln(1+\sqrt2)} \approx 2{,}269$$

Kapasitas kalor dan suseptibilitas diperoleh dari fluktuasi: $C = \mathrm{var}(E)/(k_BT^2)$ dan $\chi = \mathrm{var}(M)/(k_BT)$.

## Hal yang perlu diperhatikan

* Buang data awal sampai sistem setimbang.
* Sampel yang berurutan saling berkorelasi, terutama di dekat $T_c$. Galat sebenarnya lebih besar daripada $s/\sqrt N$.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_hukum_gas_ideal.py`](Python/01_hukum_gas_ideal.py) | Python | Hukum Gas Ideal dan proses termodinamika |
| [`02_distribusi_maxwell_boltzmann.py`](Python/02_distribusi_maxwell_boltzmann.py) | Python | Distribusi Laju Maxwell-Boltzmann |
| [`03_random_walk_1d.py`](Python/03_random_walk_1d.py) | Python | Random Walk 1D (Langkah Acak) |
| [`04_random_walk_2d.py`](Python/04_random_walk_2d.py) | Python | Random Walk 2D dan Self-Avoiding Walk |
| [`05_monte_carlo_pi.py`](Python/05_monte_carlo_pi.py) | Python | Menaksir Pi dengan Monte Carlo |
| [`06_model_ising_1d.py`](Python/06_model_ising_1d.py) | Python | Model Ising 1D dan solusi eksaknya |
| [`07_model_ising_2d.py`](Python/07_model_ising_2d.py) | Python | Model Ising 2D dengan Monte Carlo Metropolis |
| [`08_simulated_annealing_fisika.py`](Python/08_simulated_annealing_fisika.py) | Python | Simulated Annealing: mencari keadaan dasar sistem fisika |
| [`05_monte_carlo_pi.m`](MATLAB/05_monte_carlo_pi.m) | MATLAB/Octave | Menaksir pi dari peluang titik acak jatuh di seperempat lingkaran |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/04_Termodinamika_dan_Fisika_Statistik"
python "Python/01_hukum_gas_ideal.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Jalankan model Ising 2D untuk $L = 16$ dan $L = 64$. Bagaimana bentuk kurva $|M|$ berubah?
2. Berapa titik acak yang dibutuhkan untuk memperoleh $\pi$ dengan galat 0,001?
