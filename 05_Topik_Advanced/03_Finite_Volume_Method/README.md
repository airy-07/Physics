# Modul 05.03: Metode Volume Hingga (FVM)

FVM menghitung neraca besaran di setiap sel. Fluks yang keluar dari satu sel tepat sama dengan fluks yang masuk ke sel tetangganya, sehingga massa, momentum, dan energi kekal sampai galat pembulatan. Metode ini menjadi dasar kebanyakan perangkat lunak aliran fluida.

## Teori

Hukum kekekalan $u_t + \nabla\cdot\mathbf F = S$ diintegralkan pada satu sel:

$$\frac{d\bar u_i}{dt} = -\frac{F_{i+1/2} - F_{i-1/2}}{\Delta x} + \bar S_i$$

**Adveksi.** Skema upwind orde satu aman tetapi mengaburkan. **Teorema Godunov** menyatakan bahwa skema linier yang tidak menimbulkan osilasi baru paling tinggi berorde satu. Jalan keluarnya adalah skema nonlinier dengan pembatas fluks $\phi(r)$:

| Pembatas | $\phi(r)$ | Sifat |
| :--- | :--- | :--- |
| minmod | $\max(0,\min(1,r))$ | paling hati-hati |
| van Leer | $(r+\lvert r\rvert)/(1+\lvert r\rvert)$ | seimbang |
| superbee | $\max(0,\min(2r,1),\min(r,2))$ | tajam, cenderung mengotakkan gelombang mulus |

**Difusi pada bahan berlapis.** Daya hantar di antara dua sel memakai rata-rata harmonik $k = \frac{2k_1k_2}{k_1+k_2}$, seperti dua hambatan panas yang disusun seri.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`fvm_advection_1d.py`](Python/fvm_advection_1d.py) | Python | FVM: adveksi 1D dengan pembatas fluks (flux limiter) |
| [`fvm_diffusion_1d.py`](Python/fvm_diffusion_1d.py) | Python | FVM: difusi 1D dengan bahan berlapis |

## Menjalankan

```bash
cd "05_Topik_Advanced/03_Finite_Volume_Method"
python "Python/fvm_advection_1d.py"
```

## Latihan

1. Bandingkan tebal lapisan yang mengabur untuk upwind dan van Leer setelah 10 putaran.
2. Terapkan pembatas pada persamaan Burgers dan amati gelombang kejut.
