def kali_matriks(A, B):
    baris = len(A)
    kolom = len(B[0])
    hasil = [[0] * kolom for _ in range(baris)]
    for i in range(baris):
        for j in range(kolom):
            for k in range(len(B)):
                hasil[i][j] += A[i][k] * B[k][j]
    return hasil

def determinan_2x2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]

def eliminasi_gauss(A):
    M = [baris[:] for baris in A]
    langkah = []
    pivot = 0
    for kolom in range(len(M[0])):
        p = None
        for r in range(pivot, len(M)):
            if abs(M[r][kolom]) > 1e-9:
                p = r
                break
        if p is None:
            continue
        if p != pivot:
            M[pivot], M[p] = M[p], M[pivot]
            langkah.append(f"Tukar R{pivot+1} dan R{p+1}")
        for r in range(pivot + 1, len(M)):
            f = M[r][kolom] / M[pivot][kolom]
            if f != 0:
                M[r] = [x - f * y for x, y in zip(M[r], M[pivot])]
                langkah.append(f"R{r+1} = R{r+1} - ({f:g}) R{pivot+1}")
        pivot += 1
    return M, pivot, langkah

def selesaikan_spl(A, b):
    gabung = [A[i] + [b[i]] for i in range(len(A))]
    M, rank_gabung, _ = eliminasi_gauss(gabung)
    _, rank_A, _ = eliminasi_gauss(A)
    n = len(A[0])
    if rank_A < rank_gabung:
        return "Tidak ada solusi", None
    if rank_A < n:
        return "Tak hingga banyak solusi", None
    x = [0] * n
    for i in range(n - 1, -1, -1):
        jumlah = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][n] - jumlah) / M[i][i]
    return "Solusi tunggal", x

def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]

def tambah(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def kali_skalar(k, A):
    return [[k * x for x in baris] for baris in A]

def eigen_2x2(A):
    a, b = A[0]
    c, d = A[1]
    tr = a + d
    det = determinan_2x2(A)
    D = tr**2 - 4 * det
    if D < -1e-9:
        return []
    akar = max(D, 0) ** 0.5
    if abs(b) < 1e-9 and abs(c) < 1e-9 and abs(a - d) < 1e-9:
        return [(a, [1, 0]), (a, [0, 1])]
    pasangan = []
    for lam in sorted({(tr + akar) / 2, (tr - akar) / 2}, reverse=True):
        if abs(b) > 1e-9:
            v = [b, lam - a]
        elif abs(c) > 1e-9:
            v = [lam - d, c]
        else:
            v = [1, 0] if abs(lam - a) < 1e-9 else [0, 1]
        pasangan.append((lam, v))
    return pasangan

def bentuk_rref(A):
    M, rank, langkah = eliminasi_gauss(A)        # mulai dari bentuk eselon (REF)
    for i in range(rank - 1, -1, -1):
        kolom = next(j for j in range(len(M[0])) if abs(M[i][j]) > 1e-9)
        p = M[i][kolom]
        if abs(p - 1) > 1e-9:                    # OBE 3: kalikan baris agar pivot = 1
            M[i] = [x / p for x in M[i]]
            langkah.append(f"R{i+1} = R{i+1} / ({p:g})")
        for r in range(i):                       # nolkan angka di atas pivot
            f = M[r][kolom]
            if abs(f) > 1e-9:
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
                langkah.append(f"R{r+1} = R{r+1} - ({f:g}) R{i+1}")
    return M, rank, langkah