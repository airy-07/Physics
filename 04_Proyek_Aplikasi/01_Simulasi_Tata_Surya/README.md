# Proyek 04.01: Simulasi Tata Surya

Simulasi Matahari dan delapan planet selama 12 tahun dengan gravitasi timbal balik.

![Orbit planet](hasil/orbit.png)

## Model

$$\ddot{\mathbf r}_i = \sum_{j\ne i}\frac{Gm_j(\mathbf r_j - \mathbf r_i)}{|\mathbf r_j - \mathbf r_i|^3}$$

* Keadaan awal dihitung dari elemen orbit rata-rata J2000.
* Integrator velocity Verlet dipakai karena bersifat simplektik.
* Satuan: AU, tahun, dan massa Matahari, sehingga $G = 4\pi^2$.

## Hasil

* Periode planet dalam dan Jupiter sesuai dengan hukum III Kepler $T = a^{3/2}$. Selisih kecil pada Jupiter muncul karena massanya sendiri dan tarikan planet lain.
* Energi total berubah kurang dari $10^{-7}$ bagian.
* Matahari bergerak mengitari pusat massa sejauh lebih dari satu jari-jarinya, terutama akibat Jupiter dan Saturnus.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`simulasi_tata_surya.py`](simulasi_tata_surya.py) | Python | Simulasi Tata Surya (Matahari dan 8 planet, gravitasi timbal balik) |
| [`visualisasi_orbit.py`](visualisasi_orbit.py) | Python | Visualisasi orbit hasil simulasi tata surya |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/01_Simulasi_Tata_Surya"
python "simulasi_tata_surya.py"
```

## Pengembangan

1. Tambahkan komet Halley ($a = 17{,}83$ AU, $e = 0{,}967$).
2. Besarkan massa Jupiter 100 kali. Apa yang terjadi pada orbit Mars?
