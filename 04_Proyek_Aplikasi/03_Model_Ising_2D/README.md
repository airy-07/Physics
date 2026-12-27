# Proyek 04.03: Model Ising 2D

Simulasi transisi fase magnet dengan dua algoritma Monte Carlo, dan penentuan suhu kritis serta pangkat kritisnya.

![Transisi fase](hasil/transisi_fase.png)

## Model

$$E = -J\sum_{\langle ij\rangle}s_is_j,\qquad \frac{k_BT_c}{J} = \frac{2}{\ln(1+\sqrt2)} \approx 2{,}2692$$

* **Metropolis** membalik satu spin setiap kali. Di dekat $T_c$, waktu korelasinya tumbuh kira-kira sebagai $L^{2{,}17}$.
* **Wolff** membalik satu gugus spin sekaligus dengan peluang ikatan $p = 1 - e^{-2J/k_BT}$. Pelambatan kritisnya hampir hilang.

**Kumulan Binder** $U = 1 - \frac{\langle M^4\rangle}{3\langle M^2\rangle^2}$ untuk berbagai $L$ berpotongan di $T_c$. **Penskalaan ukuran hingga** meramalkan $|M|L^{\beta/\nu}$ menjadi satu kurva terhadap $(T-T_c)L^{1/\nu}$, dengan $\beta = 1/8$, $\nu = 1$, dan $\gamma = 7/4$.

## Hasil

* Energi cocok dengan rumus eksak Onsager.
* Perpotongan Binder untuk kisi terbesar berselisih kurang dari 0,1 persen dari $T_c$ eksak.
* Pangkat kritis $\beta/\nu$ dan $\gamma/\nu$ sesuai teori dalam beberapa persen.

`analisis_magnetisasi.py` memerlukan sekitar satu menit.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`analisis_magnetisasi.py`](analisis_magnetisasi.py) | Python | Analisis transisi fase model Ising 2D |
| [`model_ising_2d.py`](model_ising_2d.py) | Python | Model Ising 2D dengan algoritma Metropolis dan Wolff (dipercepat Numba) |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/03_Model_Ising_2D"
python "analisis_magnetisasi.py"
```

## Pengembangan

1. Tambahkan medan magnet luar $-B\sum_is_i$.
2. Ganti kisi persegi dengan kisi segitiga. Suhu kritisnya $4/\ln3 \approx 3{,}641$.
