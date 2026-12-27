# Modul 05.04: Metode Lattice Boltzmann (LBM)

LBM mensimulasikan fluida lewat populasi partikel yang bergerak dan bertumbukan pada kisi, bukan dengan menyelesaikan persamaan Navier-Stokes secara langsung. Metode ini mudah diparalelkan dan mudah menangani dinding yang rumit.

## Teori

Pada model **D2Q9**, setiap titik memiliki sembilan populasi $f_i$ dengan kecepatan $\mathbf c_i$:

$$f_i(\mathbf x+\mathbf c_i, t+1) = f_i(\mathbf x,t) - \frac{1}{\tau}\left[f_i - f_i^{eq}\right]$$

$$f_i^{eq} = w_i\rho\left[1 + 3\mathbf c_i\cdot\mathbf u + \tfrac92(\mathbf c_i\cdot\mathbf u)^2 - \tfrac32u^2\right]$$

dengan $w_0 = \frac49$, $w_{1-4} = \frac19$, dan $w_{5-8} = \frac1{36}$. Rapat massa dan momentum diperoleh dari jumlahnya, $\rho = \sum f_i$ dan $\rho\mathbf u = \sum f_i\mathbf c_i$.

Uraian Chapman-Enskog menunjukkan bahwa model ini memenuhi Navier-Stokes untuk kecepatan kecil, dengan viskositas

$$\nu = \frac{1}{3}\left(\tau - \frac12\right)$$

**Syarat:** $\tau > \frac12$, dan laju maksimum sebaiknya paling besar 0,1 dalam satuan kisi agar aliran mendekati tak termampatkan.

**Dinding:** pada *bounce-back*, populasi yang menabrak dinding dipantulkan ke arah asalnya. Letak dinding efektif berada di tengah antara dua titik kisi.

## Hasil

Kecepatan di garis tengah rongga pada $Re = 100$ dibandingkan dengan data acuan Ghia, Ghia, dan Shin (1982). Selisih rms-nya sekitar 0,3 persen dari laju tutup.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`lbm_cavity_flow_2d.py`](Python/lbm_cavity_flow_2d.py) | Python | LBM: aliran rongga berpenutup geser (lid-driven cavity) dengan D2Q9-BGK |

## Menjalankan

```bash
cd "05_Topik_Advanced/04_Lattice_Boltzmann_Method"
python "Python/lbm_cavity_flow_2d.py"
```

## Latihan

1. Jalankan $Re = 400$ dengan $N = 128$. Bagaimana letak pusaran berubah?
2. Tambahkan silinder di dalam saluran dan cari pusaran Karman.
