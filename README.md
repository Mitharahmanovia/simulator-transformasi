# Simulator Transformasi Geometri 2D

Proyek Akhir Aljabar Matriks, Teknologi Informasi, Politeknik Caltex Riau.

Nama: Mitha Rahma Novia
NIM: 255530115

## Fitur
- Pilih bangun (huruf F, segitiga, persegi) atau masukkan titik sendiri
- Rotasi, refleksi, skala, shear, dan matriks 2x2 kustom
- Gambar sebelum dan sesudah transformasi
- Determinan, OBE dan rank, SPL (mencari titik asal)
- Operasi dasar matriks, ruang vektor, nilai dan vektor eigen
- Tombol reset

## Algoritma yang ditulis manual (matriks.py)
Perkalian matriks, determinan 2x2, eliminasi Gauss, penyelesaian SPL,
transpose, penjumlahan, perkalian skalar, dan eigen 2x2.

## Cara menjalankan (Windows, Python 3.13, Command Prompt)

    py -3.13 -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

## Kasus uji (transformasi Kustom: a, b, c, d)

| Matriks | Hasil yang diharapkan |
|---|---|
| 2, 1, 1, 2 | det 3, rank 2, eigen 3 dan 1 |
| 1, 2, 2, 4 | det 0, rank 1, bangun menjadi garis |
| 0, -1, 1, 0 | det 1, tidak ada eigen real |

## Pustaka
Streamlit (tampilan web) dan Matplotlib (gambar).
