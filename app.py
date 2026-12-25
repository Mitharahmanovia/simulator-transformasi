import math
import streamlit as st
import matplotlib.pyplot as plt
from matriks import (kali_matriks, determinan_2x2, eliminasi_gauss,
                     selesaikan_spl, transpose, tambah, kali_skalar, eigen_2x2,
                     bentuk_rref)


def reset():
    # ganti nomor key agar semua input kembali ke nilai awal
    st.session_state["r"] = st.session_state.get("r", 0) + 1


def gambar_panah(daftar_panah, batas):
    fig, ax = plt.subplots(figsize=(4, 4))
    for v, warna, label in daftar_panah:
        ax.quiver(0, 0, v[0], v[1], angles="xy", scale_units="xy",
                  scale=1, color=warna, label=label)
    ax.set_xlim(-batas, batas)
    ax.set_ylim(-batas, batas)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)


r = st.session_state.get("r", 0)

st.title("Simulator Transformasi Geometri 2D")
st.button("Reset", on_click=reset)

st.header("Fitur Utama: Transformasi Geometri")

# ---------- Pilih bangun (matriks 2 x n: baris 1 = x, baris 2 = y) ----------
nama = st.selectbox("Pilih bangun", ["Huruf F", "Segitiga", "Persegi", "Titik sendiri"],
                    key=f"bangun{r}")
daftar = {"Huruf F": "0 0; 0 5; 3 5; 3 4; 1 4; 1 3; 2 3; 2 2; 1 2; 1 0",
          "Segitiga": "0 0; 4 0; 2 3",
          "Persegi": "0 0; 3 0; 3 3; 0 3"}
if nama == "Titik sendiri":
    teks = st.text_input("Titik (x y; x y; ...)", "0 0; 4 0; 1 2", key=f"teks{r}")
else:
    teks = daftar[nama]
try:
    titik = [[float(n) for n in p.split()] for p in teks.split(";")]
    assert all(len(p) == 2 for p in titik)
except (ValueError, AssertionError):
    st.error("Format salah. Contoh: 0 0; 4 0; 2 3")
    st.stop()
titik.append(titik[0])      # tutup bangun
bentuk = [[p[0] for p in titik], [p[1] for p in titik]]

# ---------- Pilih transformasi ----------
jenis = st.selectbox("Pilih transformasi",
                     ["Rotasi", "Refleksi", "Skala", "Shear", "Kustom"], key=f"jenis{r}")

if jenis == "Rotasi":
    t = math.radians(st.slider("Sudut (derajat)", -180, 180, 90, key=f"sudut{r}"))
    A = [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]
elif jenis == "Refleksi":
    sumbu = st.radio("Cermin terhadap", ["Sumbu X", "Sumbu Y", "Garis y = x"],
                     key=f"sumbu{r}")
    pilihan = {"Sumbu X": [[1, 0], [0, -1]],
               "Sumbu Y": [[-1, 0], [0, 1]],
               "Garis y = x": [[0, 1], [1, 0]]}
    A = pilihan[sumbu]
elif jenis == "Skala":
    sx = st.slider("Skala x", -3.0, 3.0, 2.0, 0.5, key=f"sx{r}")
    sy = st.slider("Skala y", -3.0, 3.0, 1.0, 0.5, key=f"sy{r}")
    A = [[sx, 0], [0, sy]]
elif jenis == "Shear":
    faktor = st.slider("Faktor shear", -3.0, 3.0, 1.0, 0.5, key=f"shear{r}")
    A = [[1, faktor], [0, 1]]
else:
    a = st.number_input("a", value=2.0, key=f"a{r}")
    b = st.number_input("b", value=1.0, key=f"b{r}")
    c = st.number_input("c", value=1.0, key=f"c{r}")
    d = st.number_input("d", value=2.0, key=f"d{r}")
    A = [[a, b], [c, d]]

A = [[round(v, 6) for v in baris] for baris in A]
st.write("Matriks transformasi A")
st.table(A)

# ---------- Transformasi linier: hasil = A x bentuk ----------
hasil = kali_matriks(A, bentuk)
batas = max(abs(v) for data in (bentuk, hasil) for baris in data for v in baris) + 1
fig, sumbu_gambar = plt.subplots(1, 2, figsize=(10, 5))
for ax, data, judul in zip(sumbu_gambar, [bentuk, hasil], ["Sebelum", "Sesudah"]):
    ax.plot(data[0], data[1], marker="o")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-batas, batas)
    ax.set_ylim(-batas, batas)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_title(judul)
st.pyplot(fig)
plt.close(fig)

# ---------- Determinan ----------
st.subheader("Determinan")
det = determinan_2x2(A)
st.write(f"det(A) = {det:g}, faktor luas = {abs(det):g}")
if abs(det) < 1e-9:
    st.warning("Singular: bangun kolaps menjadi garis atau titik")
elif det < 0:
    st.info("Orientasi terbalik (tercermin)")

# ---------- Eigen ----------
st.subheader("Nilai dan Vektor Eigen")
pasangan = eigen_2x2(A)
if not pasangan:
    st.info("Tidak ada eigen real")
for lam, v in pasangan:
    Av = kali_matriks(A, [[v[0]], [v[1]]])
    st.write(f"λ = {lam:g}, v = ({v[0]:g}, {v[1]:g})")
    st.write(f"A·v = ({Av[0][0]:g}, {Av[1][0]:g})")
    st.write(f"λ·v = ({lam*v[0]:g}, {lam*v[1]:g})")
    m = max(abs(v[0]), abs(v[1]), abs(Av[0][0]), abs(Av[1][0])) + 1
    gambar_panah([([Av[0][0], Av[1][0]], "red", "A·v"), (v, "blue", "v")], m)

# ---------- Modul eksplorasi ----------
st.header("Modul Eksplorasi")
st.caption("Materi pendamping. Tidak dipakai untuk menggambar transformasi.")

# ---------- OBE ----------
st.subheader("OBE dan Rank")
eselon, rank, langkah = bentuk_rref(A)
st.write("Langkah OBE sampai eselon baris tereduksi (RREF):")
st.write(langkah)
st.table(eselon)
st.write("Rank:", rank)

# ---------- SPL ----------
st.subheader("SPL: cari titik asal dari A·x = b")
b1 = st.number_input("b1 (x hasil)", value=4.0, key=f"b1_{r}")
b2 = st.number_input("b2 (y hasil)", value=5.0, key=f"b2_{r}")
status, x = selesaikan_spl(A, [b1, b2])
st.write(status)
if x:
    st.write(f"x = ({x[0]:g}, {x[1]:g})")

# ---------- Operasi dasar ----------
st.subheader("Operasi Dasar")
skalar = st.number_input("Skalar k", value=2.0, key=f"skalar{r}")
st.write("Transpose A")
st.table(transpose(A))
st.write("A + I")
st.table(tambah(A, [[1, 0], [0, 1]]))
st.write("k × A")
st.table(kali_skalar(skalar, A))

# ---------- Ruang vektor ----------
st.subheader("Ruang Vektor")
e_hasil = transpose(A)          # A·e1 dan A·e2 = kolom-kolom A
st.write(f"A·e1 = ({e_hasil[0][0]:g}, {e_hasil[0][1]:g})")
st.write(f"A·e2 = ({e_hasil[1][0]:g}, {e_hasil[1][1]:g})")
st.write("Bebas linier" if rank == 2 else "Bergantung linier")
st.write("Span:", ["titik", "garis", "seluruh bidang R²"][rank])
c1 = st.slider("Koefisien c1", -3.0, 3.0, 1.0, 0.5, key=f"c1_{r}")
c2 = st.slider("Koefisien c2", -3.0, 3.0, 2.0, 0.5, key=f"c2_{r}")
komb = tambah(kali_skalar(c1, [e_hasil[0]]), kali_skalar(c2, [e_hasil[1]]))
st.write(f"c1·(A·e1) + c2·(A·e2) = ({komb[0][0]:g}, {komb[0][1]:g})")

st.write("Vektor basis sebelum dan sesudah")
batas_basis = max(abs(n) for baris in A for n in baris) + 1
gambar_panah([([1, 0], "blue", "e1"), ([0, 1], "green", "e2"),
              (e_hasil[0], "red", "A·e1"), (e_hasil[1], "orange", "A·e2")], batas_basis)