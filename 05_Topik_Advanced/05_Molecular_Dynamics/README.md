# Modul 05.05: Dinamika Molekul (MD)

MD menghitung gerak setiap atom dengan hukum Newton, lalu menurunkan sifat bahan dari rata-rata terhadap waktu.

## Teori

**Potensial Lennard-Jones** menggambarkan gas mulia seperti argon:

$$V(r) = 4\varepsilon\left[\left(\frac\sigma r\right)^{12} - \left(\frac\sigma r\right)^6\right]$$

Suku pertama adalah tolakan jarak dekat dan suku kedua adalah tarikan van der Waals. Minimumnya di $r = 2^{1/6}\sigma$ dengan kedalaman $\varepsilon$.

**Satuan tereduksi** memakai $\varepsilon = \sigma = m = 1$. Untuk argon, satu satuan suhu adalah sekitar 120 K dan satu satuan panjang sekitar 0,34 nm.

**Unsur simulasi:**

1. **Batas periodik** dan konvensi citra terdekat, agar sistem kecil mewakili bahan yang luas.
2. **Pemotongan potensial** di $r_c = 2{,}5\sigma$, digeser agar $V(r_c) = 0$.
3. **Velocity Verlet**, karena menjaga energi dalam jangka panjang.

**Besaran yang diukur:**

| Besaran | Rumus (2D) |
| :--- | :--- |
| Suhu | $T = \langle K\rangle/N$ |
| Tekanan | $P = \rho T + \frac{1}{2A}\sum_{i<j}\mathbf r_{ij}\cdot\mathbf F_{ij}$ |
| Difusi | $\langle\lvert\Delta\mathbf r\rvert^2\rangle = 4Dt$ |
| Struktur | fungsi distribusi radial $g(r)$ |

Puncak $g(r)$ tajam dan teratur untuk padatan, meluruh untuk cairan, dan hampir hanya satu untuk gas.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`lennard_jones.py`](Python/lennard_jones.py) | Python | Potensial Lennard-Jones |
| [`molecular_dynamics_2d.py`](Python/molecular_dynamics_2d.py) | Python | Dinamika Molekul 2D: cairan Lennard-Jones dengan batas periodik |

## Menjalankan

```bash
cd "05_Topik_Advanced/05_Molecular_Dynamics"
python "Python/lennard_jones.py"
```

## Latihan

1. Naikkan suhu padatan sedikit demi sedikit dan cari suhu lelehnya dari $D$.
2. Perbesar `dt` sampai energi tidak lagi kekal.
