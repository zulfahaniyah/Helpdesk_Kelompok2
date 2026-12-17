"""Fitur Undo (Tahap 3): Stack buatan sendiri.
 
Setiap aksi yang berhasil mengubah data (TAMBAH, UBAH_STATUS, HAPUS) direkam
sebagai satu dictionary lalu di-push ke stack. Undo mengambil entri paling atas
(LIFO) dan membalik aksinya. Stack hanya ada di memori dan hilang saat program
ditutup.
"""
 
from inti import buang_inti, cari_indeks, sisip_inti, ubah_status_inti
from riwayat import catat_riwayat
from storage import muat_tiket, simpan_tiket
from tampilan import garis

 
 
# ---------------------------------------------------------------- U1
class Stack:
    """Stack buatan sendiri (LIFO). Elemen terakhir di list adalah top."""
 
    def __init__(self):
        self._isi = []
 
    def push(self, item):
        self._isi.append(item)
 
    def pop(self):
        """Ambil dan keluarkan elemen teratas. Stack kosong: kembalikan None."""
        if not self._isi:
            return None
        return self._isi.pop()
 
    def peek(self):
        """Lihat elemen teratas tanpa mengeluarkannya. Stack kosong: None."""
        if not self._isi:
            return None
        return self._isi[-1]
 
    def is_empty(self):
        return len(self._isi) == 0
 
    def size(self):
        return len(self._isi)
 
 
stack_undo = Stack()

# ---------------------------------------------------------------- U2
def rekam_undo(aksi, kode, data_pulih, posisi=None):
    """Rekam satu aksi yang berhasil. Satu-satunya tempat push ke stack_undo."""
    entri = {"aksi": aksi, "kode_tiket": kode, "data_pulih": data_pulih}
    if posisi is not None:
        entri["posisi"] = posisi
    stack_undo.push(entri)
# ---------------------------------------------------------------- U3 + U4
def undo_terakhir():
    """Batalkan aksi teratas di stack, lalu catat UNDO di riwayat."""
    garis("UNDO AKSI TERAKHIR")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    entri = stack_undo.pop()
    aksi, kode = entri["aksi"], entri["kode_tiket"]
    daftar = muat_tiket()
 
    if aksi == "HAPUS":
        tiket = entri["data_pulih"]
        sisip_inti(daftar, entri["posisi"], tiket)
        simpan_tiket(daftar)
        print(f"Undo berhasil: tiket {kode} dari {tiket['nama']} dikembalikan ke sistem.")
        catat_riwayat("UNDO", kode, tiket["nama"], "-", tiket["kategori"], "HAPUS")
        return
 
    indeks = cari_indeks(daftar, kode)
    if indeks == -1:
        print(f"Undo gagal: tiket {kode} tidak ditemukan di data.")
        return
    tiket = daftar[indeks]
 
    if aksi == "TAMBAH":
        buang_inti(daftar, kode)
        simpan_tiket(daftar)
        print(f"Undo berhasil: pencatatan tiket {kode} dari {tiket['nama']} dibatalkan.")
        catat_riwayat("UNDO", kode, tiket["nama"], tiket["kategori"], "-", "TAMBAH")
    elif aksi == "UBAH_STATUS":
        sekarang = tiket["status"]
        lama = entri["data_pulih"]
        ubah_status_inti(tiket, lama)
        simpan_tiket(daftar)
        print(f"Undo berhasil: status tiket {kode} dikembalikan dari {sekarang} menjadi {lama}.")
        catat_riwayat("UNDO", kode, tiket["nama"], sekarang, lama, "UBAH_STATUS")
        # ---------------------------------------------------------------- Q4
def kosongkan_undo():
    """Kosongkan stack undo dengan pop berulang (dipanggil setelah laporan dicatat jadi tiket)."""
    while not stack_undo.is_empty():
        stack_undo.pop()
 
 
# ---------------------------------------------------------------- U5
def lihat_aksi_terakhir():
    """Tampilkan jumlah aksi yang bisa dibatalkan dan aksi teratas (tanpa membatalkan)."""
    garis("LIHAT AKSI TERAKHIR")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    entri = stack_undo.peek()
    aksi, kode = entri["aksi"], entri["kode_tiket"]
    if aksi == "UBAH_STATUS":
        rincian = f" (status lama: {entri['data_pulih']})"
    elif aksi == "HAPUS":
        rincian = f" (posisi semula: urutan ke-{entri['posisi'] + 1})"
    else:
        rincian = ""
    print(f"Aksi terakhir: {aksi} tiket {kode}{rincian}")

