# Modul 02.08: Fisika Modern dan Relativitas

Modul ini membahas dua gagasan besar awal abad ke-20: relativitas khusus dan kuantisasi energi cahaya.

## Relativitas khusus

Kecepatan cahaya sama bagi semua pengamat inersia. Akibatnya muncul faktor Lorentz

$$\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}$$

| Besaran | Rumus |
| :--- | :--- |
| Dilatasi waktu | $\Delta t = \gamma\Delta t_0$ |
| Kontraksi panjang | $L = L_0/\gamma$ |
| Momentum | $p = \gamma mv$ |
| Energi | $E = \gamma mc^2$, $E^2 = (pc)^2 + (mc^2)^2$ |
| Jumlah kecepatan | $w = (u+v)/(1+uv/c^2)$ |

Jam satelit GPS melambat sekitar 7 mikrodetik per hari karena gerak dan bertambah cepat sekitar 46 mikrodetik per hari karena gravitasi yang lebih lemah. Tanpa koreksi, galat posisinya bertambah sekitar 11 km per hari.

## Kuantisasi cahaya

* **Efek fotolistrik:** $K_{maks} = hf - W$. Elektron hanya keluar bila $f > W/h$, seterang apa pun cahayanya.
* **Radiasi benda hitam (Planck):**

$$B(\lambda,T) = \frac{2hc^2}{\lambda^5}\frac{1}{e^{hc/\lambda k_BT} - 1}$$

Dari rumus ini diperoleh hukum Wien $\lambda_{maks}T = 2{,}898\times10^{-3}$ m K dan hukum Stefan-Boltzmann $M = \sigma T^4$. Rumus klasik Rayleigh-Jeans hanya benar untuk panjang gelombang besar.

* **Hunian foton rata-rata:** $\langle n\rangle = 1/(e^{hf/k_BT} - 1)$.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_dilatasi_waktu.py`](Python/01_dilatasi_waktu.py) | Python | Dilatasi Waktu |
| [`02_kontraksi_panjang.py`](Python/02_kontraksi_panjang.py) | Python | Kontraksi Panjang dan Transformasi Lorentz |
| [`03_energi_relativistik.py`](Python/03_energi_relativistik.py) | Python | Energi dan Momentum Relativistik |
| [`04_efek_fotolistrik.py`](Python/04_efek_fotolistrik.py) | Python | Efek Fotolistrik |
| [`05_radiasi_benda_hitam.py`](Python/05_radiasi_benda_hitam.py) | Python | Radiasi Benda Hitam: hukum Planck, Rayleigh-Jeans, Wien, dan Stefan-Boltzmann |
| [`06_distribusi_planck.py`](Python/06_distribusi_planck.py) | Python | Distribusi Planck: jumlah hunian foton dan penerapannya |
| [`05_radiasi_benda_hitam.m`](MATLAB/05_radiasi_benda_hitam.m) | MATLAB/Octave | Radiansi spektral Planck B(lambda, T) dalam W/(m^2 sr m) |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/08_Fisika_Modern_dan_Relativitas"
python "Python/01_dilatasi_waktu.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Berapa laju pesawat agar perjalanan 100 tahun cahaya terasa 10 tahun bagi awaknya?
2. Berapa suhu bintang yang puncak radiasinya di 400 nm?
