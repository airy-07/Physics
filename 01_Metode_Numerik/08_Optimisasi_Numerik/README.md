# Modul 01.08: Optimisasi Numerik

Optimisasi mencari $\mathbf{x}$ yang membuat $f(\mathbf{x})$ minimum. Untuk mencari maksimum, minimumkan $-f$. Contoh dalam fisika: keadaan dasar berenergi minimum, lintasan tercepat, dan pencocokan parameter model.

## Teori

Di titik minimum, gradien bernilai nol dan matriks Hesse $H$ definit positif. Metode berbasis gradien memperbarui

$$\mathbf{x}_{k+1} = \mathbf{x}_k + \alpha_k\mathbf{p}_k$$

* **Penurunan gradien:** $\mathbf{p} = -\nabla f$. Sederhana, tetapi berkelok-kelok di lembah sempit. Panjang langkah $\alpha$ dipilih dengan syarat Armijo agar $f$ selalu turun cukup banyak.
* **Newton:** $\mathbf{p} = -H^{-1}\nabla f$. Konvergen kuadratik di dekat minimum, tetapi memerlukan turunan kedua.
* **Conjugate gradient:** $\mathbf{p}_{k} = -\nabla f_k + \beta_k\mathbf{p}_{k-1}$. Hemat memori karena tidak menyimpan matriks.

Metode berikut tidak memerlukan turunan dan dapat keluar dari minimum lokal:

* **Simulated annealing:** langkah yang memperburuk tetap diterima dengan peluang $e^{-\Delta f/T}$, dan $T$ diturunkan perlahan.
* **Algoritma genetika:** populasi solusi diseleksi, disilangkan, dan dimutasi.

Untuk satu variabel, **pencarian rasio emas** mempersempit selang yang memuat minimum dengan faktor 0,618 setiap langkah. Metode ini juga tidak memerlukan turunan, tetapi hanya mencari satu minimum di dalam selang.

| Fungsi | Pilihan |
| :--- | :--- |
| Mulus, turunan kedua murah | Newton |
| Mulus, peubah sangat banyak | Conjugate gradient |
| Satu variabel, tanpa turunan | Rasio emas |
| Banyak minimum lokal | Annealing, genetika |

Metode acak tidak menjamin minimum global. Jalankan beberapa kali dengan benih berbeda dan bandingkan hasilnya.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_gradient_descent.py`](Python/01_gradient_descent.py) | Python | Gradient Descent dengan pencarian garis Armijo |
| [`02_newton_optimization.py`](Python/02_newton_optimization.py) | Python | Metode Newton untuk Optimisasi |
| [`03_conjugate_gradient_optimization.py`](Python/03_conjugate_gradient_optimization.py) | Python | Conjugate Gradient Nonlinier (Polak-Ribiere+) |
| [`04_golden_section_search.py`](Python/04_golden_section_search.py) | Python | Pencarian Rasio Emas (Golden Section Search) untuk minimum fungsi satu variabel |
| [`05_simulated_annealing.py`](Python/05_simulated_annealing.py) | Python | Simulated Annealing (Pendinginan Tersimulasi) untuk optimisasi global |
| [`06_genetic_algorithm.py`](Python/06_genetic_algorithm.py) | Python | Algoritma Genetika (kode bilangan real) |
| [`01_gradient_descent.m`](MATLAB/01_gradient_descent.m) | MATLAB/Octave | Meminimumkan f dengan langkah Armijo (backtracking) |

## Menjalankan

```bash
cd "01_Metode_Numerik/08_Optimisasi_Numerik"
python "Python/01_gradient_descent.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Minimumkan fungsi Rosenbrock $f = (1-x)^2 + 100(y-x^2)^2$ dengan ketiga metode gradien dan bandingkan jumlah iterasinya.
2. Mengapa langkah Newton murni bisa menuju maksimum?
