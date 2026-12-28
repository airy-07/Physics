# Modul 02.02: Elektromagnetisme

Modul ini menghitung medan listrik dan magnet dari muatan dan arus, potensial di ruang yang dibatasi penghantar, serta gelombang elektromagnetik.

## Teori

$$\mathbf E(\mathbf r) = \frac{1}{4\pi\varepsilon_0}\sum_i q_i\frac{\mathbf r - \mathbf r_i}{|\mathbf r - \mathbf r_i|^3},\qquad \mathbf E = -\nabla V$$

$$\mathbf B(\mathbf r) = \frac{\mu_0}{4\pi}\int\frac{I\,d\boldsymbol\ell\times(\mathbf r - \mathbf r')}{|\mathbf r - \mathbf r'|^3}\qquad\text{(Biot-Savart)}$$

$$\oint\mathbf E\cdot d\mathbf A = \frac{Q_{dalam}}{\varepsilon_0}\qquad\text{(hukum Gauss)}$$

**Dipol.** Dua muatan berlawanan berjarak $d$ memiliki momen $p = qd$. Jauh dari dipol, medannya turun sebagai $1/r^3$, lebih cepat daripada satu muatan. Di sumbunya $E \approx 2p/(4\pi\varepsilon_0r^3)$.

**Kawat lurus panjang:** $B = \mu_0I/(2\pi r)$. Dua kawat sejajar dengan arus searah saling tarik.

Potensial di dalam ruang tertutup memenuhi persamaan Poisson $\nabla^2V = -\rho/\varepsilon_0$, atau persamaan Laplace bila tidak ada muatan. Kapasitor keping sejajar ideal memiliki $C = \varepsilon_0A/d$; kapasitor nyata sedikit lebih besar karena medan tepi.

**Gelombang elektromagnetik** di vakum memiliki $\mathbf E \perp \mathbf B$, $E = cB$, dan $c = 1/\sqrt{\mu_0\varepsilon_0}$. Intensitas rata-ratanya $I = \frac12c\varepsilon_0E_0^2$. Simulasi gelombang di dalam bahan ada di [Modul 05.06](../../05_Topik_Advanced/06_FDTD_Elektromagnetik/README.md).

## Hal yang perlu diperhatikan

* Rumus Coulomb menjadi tak hingga tepat di posisi muatan. Hindari titik kisi yang berimpit dengan muatan.
* Garis medan selalu tegak lurus garis ekipotensial. Sifat ini berguna untuk memeriksa gambar.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_medan_listrik_muatan_titik.py`](Python/01_medan_listrik_muatan_titik.py) | Python | Medan Listrik Muatan Titik (hukum Coulomb dan superposisi) |
| [`02_potensial_listrik.py`](Python/02_potensial_listrik.py) | Python | Potensial Listrik muatan titik dan hubungannya dengan medan |
| [`03_medan_dipol_listrik.py`](Python/03_medan_dipol_listrik.py) | Python | Medan Dipol Listrik: rumus eksak dan pendekatan jarak jauh |
| [`04_hukum_gauss.py`](Python/04_hukum_gauss.py) | Python | Hukum Gauss: fluks listrik menembus permukaan tertutup |
| [`05_kapasitor_pelat_sejajar.py`](Python/05_kapasitor_pelat_sejajar.py) | Python | Kapasitor Pelat Sejajar dan efek tepi |
| [`06_medan_magnet_kawat_lurus.py`](Python/06_medan_magnet_kawat_lurus.py) | Python | Medan Magnet Kawat Lurus Berarus |
| [`07_hukum_biot_savart.py`](Python/07_hukum_biot_savart.py) | Python | Hukum Biot-Savart untuk kawat berbentuk sembarang |
| [`08_persamaan_poisson_listrik.py`](Python/08_persamaan_poisson_listrik.py) | Python | Persamaan Poisson Elektrostatika: V_xx + V_yy = -rho/eps0 |
| [`09_gelombang_elektromagnetik.py`](Python/09_gelombang_elektromagnetik.py) | Python | Gelombang Elektromagnetik Bidang |
| [`01_medan_listrik_muatan_titik.m`](MATLAB/01_medan_listrik_muatan_titik.m) | MATLAB/Octave | Superposisi medan E = k q r / |r|^3 di bidang xy |
| [`08_persamaan_poisson_listrik.m`](MATLAB/08_persamaan_poisson_listrik.m) | MATLAB/Octave | Laplacian(V) = -rho/eps0, V = 0 di tepi |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/02_Elektromagnetisme"
python "Python/01_medan_listrik_muatan_titik.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Gambar medan kuadrupol, yaitu empat muatan bergantian di sudut persegi.
2. Hitung medan di pusat dua kumparan Helmholtz dan periksa keseragamannya.
