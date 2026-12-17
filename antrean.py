"""Antrean laporan masuk (Tahap 4): Queue buatan sendiri, tiga antrean per prioritas.
 
Laporan dari pengguna ditampung dulu di antrean, lalu staf mencatatnya menjadi
tiket. Prioritas Tinggi didahulukan, lalu Sedang, lalu Rendah. Di dalam satu
prioritas urutannya FIFO. Antrean hanya ada di memori dan hilang saat program
ditutup.
"""
 
from collections import deque
 
from data_faq import KATEGORI_TIKET, PRIORITAS
from tampilan import garis
from tiket import cari_kategori, cari_prioritas

 
 
# ---------------------------------------------------------------- Q1
class Queue:
    """Queue buatan sendiri (FIFO). Elemen paling kiri di deque adalah front."""
 
    def __init__(self):
        self._data = deque()
 
    def enqueue(self, item):
        """Masukkan elemen di belakang antrean: O(1)."""
        self._data.append(item)
 
    def dequeue(self):
        """Keluarkan elemen terdepan: O(1). Antrean kosong: kembalikan None."""
        if not self._data:
            return None
        return self._data.popleft()
 
    def front(self):
        """Lihat elemen terdepan tanpa mengeluarkannya. Antrean kosong: None."""
        if not self._data:
            return None
        return self._data[0]
 
    def is_empty(self):
        return len(self._data) == 0
 
    def size(self):
        return len(self._data)
 
    def to_list(self):
        """Salinan isi antrean dari depan ke belakang. Hanya untuk tampilan."""
        return list(self._data)
 
 
URUTAN_PRIORITAS = ("Tinggi", "Sedang", "Rendah")
 
antrean_laporan = {p: Queue() for p in URUTAN_PRIORITAS}
 
 
def prioritas_berikutnya():
    """Prioritas antrean yang dilayani berikutnya (Tinggi, lalu Sedang, lalu Rendah).
 
    Mengembalikan None jika ketiga antrean kosong. Dipakai bersama oleh Q3 dan Q5.
    """
    for p in URUTAN_PRIORITAS:
        if not antrean_laporan[p].is_empty():
            return p
    return None

# ---------------------------------------------------------------- Q2
nomor_laporan_terakhir = 0
 
 
def laporkan_masalah():
    """Terima laporan pengguna dan masukkan ke antrean sesuai prioritasnya."""
    global nomor_laporan_terakhir
    garis("LAPORKAN MASALAH")
    nama = input("Nama pelapor          : ").strip()
    if not nama:
        print("Nama pelapor tidak boleh kosong.")
        return
    for i, k in enumerate(KATEGORI_TIKET, 1):
        print(f"{i}. {k}")
    jenis = cari_kategori(input("Jenis masalah (angka/nama): "))
    if jenis is None:
        print("Jenis masalah tidak valid. Pilih angka atau nama dari daftar di atas.")
        return
    deskripsi = input("Deskripsi masalah     : ").strip()
    if not deskripsi:
        print("Deskripsi tidak boleh kosong.")
        return
    prioritas = cari_prioritas(input(f"Prioritas ({', '.join(PRIORITAS)}): "))
    if prioritas is None:
        print("Prioritas hanya boleh diisi Rendah, Sedang, atau Tinggi.")
        return
 
    nomor_laporan_terakhir += 1                    # naik hanya jika laporan berhasil masuk
    antrean_laporan[prioritas].enqueue({
        "no_laporan": nomor_laporan_terakhir,
        "nama_pelapor": nama,
        "jenis_masalah": jenis,
        "deskripsi": deskripsi,
        "prioritas": prioritas,
    })
    posisi = antrean_laporan[prioritas].size()
    print(f"Laporan dari {nama} masuk antrean (no. laporan {nomor_laporan_terakhir}, "
          f"prioritas {prioritas}, posisi {posisi} di antrean {prioritas}).")
