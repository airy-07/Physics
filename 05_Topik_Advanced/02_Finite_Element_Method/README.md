# Modul 05.02: Metode Elemen Hingga (FEM)

FEM membagi benda menjadi elemen kecil dan mendekati solusi di tiap elemen dengan polinomial. Metode ini cocok untuk bentuk yang rumit dan banyak dipakai dalam analisis struktur.

## Teori

Persamaan $-(ku')' = f$ dikalikan fungsi uji $v$ lalu diintegralkan sebagian. Hasilnya adalah **bentuk lemah**:

$$\int_0^Lk\,u'v'\,dx = \int_0^Lf\,v\,dx + \left[k\,u'v\right]_0^L$$

Dengan $u \approx \sum_ju_j\phi_j$ dan $v = \phi_i$ diperoleh SPL $K\mathbf u = \mathbf F$:

$$K_{ij} = \int k\,\phi_i'\phi_j'\,dx,\qquad F_i = \int f\phi_i\,dx$$

Matriks global dirakit dari matriks elemen kecil. Integralnya dihitung dengan kuadratur Gauss.

| Elemen | Fungsi bentuk | Galat $L^2$ |
| :--- | :--- | :---: |
| P1 | linier | $O(h^2)$ |
| P2 | kuadratik | $O(h^3)$ |

**Balok Euler-Bernoulli** $(EIw'')'' = q$ memerlukan kemiringan yang kontinu. Setiap simpul memiliki dua derajat bebas, lendutan $w$ dan kemiringan $\theta$. Frekuensi alaminya diperoleh dari $K\mathbf v = \omega^2M\mathbf v$.

## Syarat batas

* **Dirichlet** (nilai diketahui): barisnya dihapus dan sumbangannya dipindahkan ke ruas kanan.
* **Neumann** (fluks diketahui): cukup ditambahkan ke vektor beban. Fluks nol berlaku dengan sendirinya.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`fem_1d_poisson.py`](Python/fem_1d_poisson.py) | Python | FEM 1D: persamaan Poisson dengan elemen linier dan kuadratik |
| [`fem_beam_sederhana.py`](Python/fem_beam_sederhana.py) | Python | FEM: Balok Euler-Bernoulli |

## Menjalankan

```bash
cd "05_Topik_Advanced/02_Finite_Element_Method"
python "Python/fem_1d_poisson.py"
```

## Latihan

1. Hitung lendutan balok dengan kedua ujung dijepit dan bandingkan dengan $qL^4/(384EI)$.
2. Tambahkan elemen kubik P3 dan periksa ordenya.
