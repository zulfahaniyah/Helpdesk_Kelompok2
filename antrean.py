"""Antrean laporan masuk (Tahap 4): Queue buatan sendiri, tiga antrean per prioritas.
 
Laporan dari pengguna ditampung dulu di antrean, lalu staf mencatatnya menjadi
tiket. Prioritas Tinggi didahulukan, lalu Sedang, lalu Rendah. Di dalam satu
prioritas urutannya FIFO. Antrean hanya ada di memori dan hilang saat program
ditutup.
"""
 
from collections import deque
from datetime import datetime
 
from data_faq import KATEGORI_TIKET, PRIORITAS, STATUS
from inti import cari_indeks, tambah_inti
from riwayat import catat_riwayat
from storage import buat_id, muat_tiket, simpan_tiket
from tampilan import garis
from tiket import cari_kategori, cari_prioritas
from undo import kosongkan_undo

 
 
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

# ---------------------------------------------------------------- Q3 + Q4
def catat_laporan_berikutnya():
    """Catat laporan berikutnya menjadi tiket, urut prioritas lalu FIFO."""
    garis("CATAT LAPORAN BERIKUTNYA")
    prioritas = prioritas_berikutnya()
    if prioritas is None:
        print("Tidak ada laporan dalam antrean.")
        return
    antrean = antrean_laporan[prioritas]
    laporan = antrean.front()                      # hanya dilihat, belum dikeluarkan
    nama = laporan["nama_pelapor"]
    print(f"No. laporan   : {laporan['no_laporan']}")
    print(f"Nama pelapor  : {nama}")
    print(f"Jenis masalah : {laporan['jenis_masalah']}")
    print(f"Prioritas     : {laporan['prioritas']}")
    print(f"Deskripsi     : {laporan['deskripsi']}")
 
    while True:
        pilihan = input("\nCatat sebagai tiket? (y = catat, t = laporan dibatalkan, "
                        "n = kembali): ").strip().lower()
        if pilihan in ("y", "t", "n"):
            break
        print("Pilihan hanya y, t, atau n.")
 
    if pilihan == "n":
        print(f"Proses dibatalkan. Laporan dari {nama} tetap menjadi yang berikutnya.")
        return
    if pilihan == "t":
        antrean.dequeue()                          # hanya mengeluarkan laporan terdepan
        print(f"Laporan dari {nama} dikeluarkan dari antrean (dibatalkan).")
        return
 
    # pilihan y: validasi kode DULU, dequeue() baru setelah kode lolos
    daftar = muat_tiket()
    print(f"Contoh format kode: {buat_id()}")
    while True:
        kode = input("Kode tiket baru (ketik 'batal' untuk kembali): ").strip()
        if kode.lower() == "batal":
            print(f"Proses dibatalkan. Laporan dari {nama} tetap menjadi yang berikutnya.")
            return
        if not kode:
            print("Kode tiket tidak boleh kosong.")
        elif cari_indeks(daftar, kode) != -1:
            print(f"Kode tiket {kode} sudah dipakai. Masukkan kode lain.")
        else:
            break
 
    antrean.dequeue()                              # semua validasi lolos
    tiket = {
        "id": kode,
        "nama": nama,
        "nim": "-",
        "prodi": "-",
        "email": "-",
        "kategori": laporan["jenis_masalah"],
        "prioritas": laporan["prioritas"],
        "deskripsi": laporan["deskripsi"],
        "status": STATUS[0],
        "dibuat": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "balasan": [],
    }
    tambah_inti(daftar, tiket)                     # fungsi inti: tanpa undo dan tanpa riwayat TAMBAH
    simpan_tiket(daftar)
    print(f"Laporan dari {nama} dicatat sebagai tiket {kode} berstatus {STATUS[0]}.")
    catat_riwayat("TAMBAH_ANTREAN", kode, nama, "-",
                  f"{tiket['kategori']}; {tiket['prioritas']}")
    kosongkan_undo()                               # pencatatan adalah titik final
# ---------------------------------------------------------------- Q5
def lihat_antrean():
    """Tampilkan seluruh antrean per prioritas (Tinggi ke Rendah), tanpa mengubahnya."""
    garis("ANTREAN LAPORAN")
    berikutnya = prioritas_berikutnya()
    if berikutnya is None:
        print("Belum ada laporan dalam antrean.")
        return
    for p in URUTAN_PRIORITAS:
        antrean = antrean_laporan[p]
        if antrean.is_empty():
            continue
        print(f"\nAntrean prioritas {p} ({antrean.size()} laporan)")
        print(f"{'Posisi':<7} {'No. Laporan':<12} {'Nama Pelapor':<20} Jenis Masalah")
        print("-" * 64)
        for posisi, l in enumerate(antrean.to_list(), 1):
            print(f"{posisi:<7} {l['no_laporan']:<12} {l['nama_pelapor'][:20]:<20} {l['jenis_masalah']}")
    depan = antrean_laporan[berikutnya].front()
    print(f"\nBerikutnya: no. laporan {depan['no_laporan']} dari {depan['nama_pelapor']} "
          f"(prioritas {berikutnya}).")
