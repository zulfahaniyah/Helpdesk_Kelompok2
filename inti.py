"""Fungsi inti pengubah data tiket.
 
Fungsi di sini hanya mengubah data. Tidak ada pencatatan riwayat dan tidak ada
perekaman undo. Fitur biasa (F1, F4, F6) dan Undo sama-sama memakai fungsi ini,
sehingga Undo tidak perlu memanggil F1, F4, atau F6 secara langsung.
"""
 
 
def cari_indeks(daftar, kode):
    """Indeks tiket dengan kode itu (tanpa membedakan huruf besar/kecil), atau -1."""
    for i, t in enumerate(daftar):
        if t["id"].upper() == kode.upper():
            return i
    return -1
 
 
def tambah_inti(daftar, tiket):
    """Taruh tiket baru di akhir daftar."""
    daftar.append(tiket)
 
 
def ubah_status_inti(tiket, status):
    """Ganti status tiket."""
    tiket["status"] = status
 
 
def hapus_inti(daftar, tiket):
    """Keluarkan tiket dari daftar dan kembalikan indeks aslinya."""
    posisi = daftar.index(tiket)
    del daftar[posisi]
    return posisi
 
 
def sisip_inti(daftar, posisi, tiket):
    """Sisipkan tiket kembali di indeks semula."""
    daftar.insert(posisi, tiket)
 
 
def buang_inti(daftar, kode):
    """Keluarkan tiket berkode itu dari daftar dan kembalikan tiketnya (None jika tidak ada)."""
    i = cari_indeks(daftar, kode)
    if i == -1:
        return None
    return daftar.pop(i)
