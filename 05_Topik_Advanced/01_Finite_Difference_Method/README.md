# Modul 05.01: Metode Beda Hingga (FDM)

FDM mengganti turunan dengan selisih nilai di titik kisi. Modul ini melanjutkan Modul 01.07 dengan analisis kestabilan, dispersi, dan matriks renggang.

## Teori

**Konsistensi, kestabilan, konvergensi.** Menurut teorema kesetaraan Lax, untuk masalah linier yang terdefinisi baik, skema yang konsisten akan konvergen jika dan hanya jika skemanya stabil.

**Analisis von Neumann.** Masukkan ragam $u_j^n = G^ne^{ikj\Delta x}$ ke dalam skema. Skema stabil bila $|G| \le 1$ untuk semua $k$. Untuk skema theta pada persamaan panas, dengan $s = 4r\sin^2(k\Delta x/2)$:

$$G = \frac{1 - (1-\theta)s}{1 + \theta s}$$

Hasilnya, FTCS ($\theta = 0$) stabil hanya untuk $r \le \frac12$, sedangkan Crank-Nicolson dan BTCS selalu stabil.

**Dispersi numerik.** Skema leapfrog untuk gelombang memenuhi $\sin\frac{\omega\Delta t}{2} = S\sin\frac{k\Delta x}{2}$. Gelombang pendek merambat terlalu lambat, jadi gunakan paling sedikit 10 sampai 20 titik per panjang gelombang.

**Matriks renggang.** Persamaan Poisson 2D menghasilkan $A = I\otimes K + K\otimes I$ yang hampir semua isinya nol. Simpan dalam format CSR dan selesaikan dengan LU renggang atau conjugate gradient.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`fdm_laplace_2d.py`](Python/fdm_laplace_2d.py) | Python | FDM: persamaan Laplace dan Poisson 2D dengan matriks renggang |
| [`fdm_panas_1d.py`](Python/fdm_panas_1d.py) | Python | FDM: persamaan panas 1D dengan skema theta |
| [`fdm_wave_1d.py`](Python/fdm_wave_1d.py) | Python | FDM: persamaan gelombang 1D dan dispersi numerik |

## Menjalankan

```bash
cd "05_Topik_Advanced/01_Finite_Difference_Method"
python "Python/fdm_laplace_2d.py"
```

## Latihan

1. Turunkan faktor penguatan untuk skema upwind pada persamaan adveksi.
2. Naikkan $N$ pada `fdm_laplace_2d.py` dan bandingkan waktu metode langsung dengan CG.
