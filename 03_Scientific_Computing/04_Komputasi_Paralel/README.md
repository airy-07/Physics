# Modul 03.04: Komputasi Paralel dan Percepatan Kode

Simulasi yang lambat dapat dipercepat dengan memakai kode terkompilasi, banyak inti prosesor, atau GPU.

## Urutan yang disarankan

1. **Ukur dulu** dengan `06_benchmark_runtime.py`. Biasanya sebagian kecil kode menghabiskan sebagian besar waktu.
2. **Perbaiki algoritmanya.** Mengubah $O(N^2)$ menjadi $O(N\log N)$ lebih berarti daripada menambah prosesor.
3. **Vektorkan dengan NumPy.** Biasanya puluhan kali lebih cepat daripada perulangan Python.
4. **Pakai Numba** bila perulangannya sulit divektorkan.
5. **Pakai banyak proses** untuk pekerjaan yang saling bebas.
6. **Pakai GPU** untuk array yang sangat besar.

## Teori

**Hukum Amdahl.** Bila hanya bagian $f$ dari program yang dapat diparalelkan, percepatan dengan $p$ prosesor adalah

$$S(p) = \frac{1}{(1-f) + f/p} \le \frac{1}{1-f}$$

Program yang 90 persen paralel tidak akan pernah lebih cepat dari 10 kali, berapa pun prosesornya.

**Bilangan acak paralel.** Setiap proses harus memiliki aliran acak sendiri. Gunakan `np.random.SeedSequence(seed).spawn(n)`. Benih yang sama di semua proses menghasilkan data kembar.

## Catatan

* `05_gpu_cupy.py` memerlukan GPU NVIDIA dan CuPy. Tanpa keduanya, skrip tetap berjalan di CPU dengan NumPy.
* Waktu yang tercetak bergantung pada komputermu.
* Pada MATLAB, `parfor` memerlukan Parallel Computing Toolbox. Di Octave, `parfor` berjalan sebagai `for` biasa.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_multiprocessing_dasar.py`](Python/01_multiprocessing_dasar.py) | Python | Dasar Multiprocessing |
| [`02_parallel_monte_carlo.py`](Python/02_parallel_monte_carlo.py) | Python | Monte Carlo Paralel |
| [`03_numba_acceleration.py`](Python/03_numba_acceleration.py) | Python | Percepatan dengan Numba |
| [`04_vectorization_numpy.py`](Python/04_vectorization_numpy.py) | Python | Vektorisasi NumPy |
| [`05_gpu_cupy.py`](Python/05_gpu_cupy.py) | Python | Komputasi GPU dengan CuPy |
| [`06_benchmark_runtime.py`](Python/06_benchmark_runtime.py) | Python | Mengukur Kecepatan Program (Benchmark) |
| [`01_parallel_loop.m`](MATLAB/01_parallel_loop.m) | MATLAB/Octave | Contoh parfor: menaksir pi dengan beberapa tugas mandiri |

## Menjalankan

```bash
cd "03_Scientific_Computing/04_Komputasi_Paralel"
python "Python/01_multiprocessing_dasar.py"
```

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Ukur percepatan `01_multiprocessing_dasar.py` di komputermu dan taksir nilai $f$.
2. Vektorkan perhitungan gaya antar-partikel dan bandingkan dengan versi Numba.
