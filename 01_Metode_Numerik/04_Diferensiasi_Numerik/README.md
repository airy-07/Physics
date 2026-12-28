# Modul 01.04: Diferensiasi Numerik

Turunan dibutuhkan untuk menghitung kecepatan dari data posisi, medan dari potensial, atau gaya dari energi. Bila rumus fungsinya tidak diketahui atau terlalu rumit, turunannya didekati dengan selisih nilai.

## Teori

Uraian Taylor $f(x\pm h) = f(x) \pm h f'(x) + \frac{h^2}{2}f''(x) \pm \dots$ memberikan rumus:

$$\text{maju:}\quad f'(x) \approx \frac{f(x+h)-f(x)}{h} + O(h)$$

$$\text{mundur:}\quad f'(x) \approx \frac{f(x)-f(x-h)}{h} + O(h)$$

$$\text{pusat:}\quad f'(x) \approx \frac{f(x+h)-f(x-h)}{2h} + O(h^2)$$

$$f''(x) \approx \frac{f(x+h)-2f(x)+f(x-h)}{h^2} + O(h^2)$$

**Langkah terbaik.** Memperkecil $h$ mengurangi galat pemotongan tetapi memperbesar galat pembulatan, karena dua bilangan yang hampir sama dikurangkan. Galat total beda pusat kira-kira

$$E(h) \approx \frac{h^2}{6}|f'''| + \frac{\epsilon|f|}{h}$$

dengan $\epsilon \approx 2{,}2\times10^{-16}$. Nilai $h$ terbaik adalah sekitar $\epsilon^{1/3} \approx 6\times10^{-6}$ untuk beda pusat dan $\epsilon^{1/2} \approx 1{,}5\times10^{-8}$ untuk beda maju.

**Ekstrapolasi Richardson** menggabungkan dua hasil dengan langkah $h$ dan $h/2$ untuk menghapus suku galat terbesar:

$$D = \frac{4D(h/2) - D(h)}{3} + O(h^4)$$

## Hal yang perlu diperhatikan

* Diferensiasi memperbesar derau. Haluskan data pengukuran sebelum diturunkan.
* Gunakan beda maju atau mundur hanya di ujung data; di tempat lain pakai beda pusat.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_forward_difference.py`](Python/01_forward_difference.py) | Python | Beda Maju (Forward Difference) untuk turunan pertama |
| [`02_backward_difference.py`](Python/02_backward_difference.py) | Python | Beda Mundur (Backward Difference) untuk turunan pertama |
| [`03_central_difference.py`](Python/03_central_difference.py) | Python | Beda Pusat (Central Difference) untuk turunan pertama |
| [`04_second_derivative.py`](Python/04_second_derivative.py) | Python | Turunan Kedua dengan beda pusat |
| [`05_richardson_extrapolation.py`](Python/05_richardson_extrapolation.py) | Python | Ekstrapolasi Richardson |
| [`03_central_difference.m`](MATLAB/03_central_difference.m) | MATLAB/Octave | Turunan pertama f di x: (f(x+h) - f(x-h)) / (2h), galat O(h^2) |

## Menjalankan

```bash
cd "01_Metode_Numerik/04_Diferensiasi_Numerik"
python "Python/01_forward_difference.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Gambar galat turunan $\sin x$ di $x = 1$ terhadap $h$ pada skala log-log. Di mana titik minimumnya?
2. Hitung percepatan dari data posisi berderau, dengan dan tanpa penghalusan.
