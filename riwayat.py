"""Riwayat penanganan tiket (Tahap 2: Doubly Linked List dengan tail).
 
Setiap aksi yang berhasil (TAMBAH, UBAH_STATUS, HAPUS, UNDO sejak Tahap 3, dan TAMBAH_ANTREAN sejak Tahap 4) dicatat sebagai satu
node baru di akhir linked list. Satu node menyimpan satu dictionary riwayat.
Data riwayat hanya ada di memori dan hilang saat program ditutup.
"""
 
from datetime import datetime
 
from tampilan import garis

 
 
class Node:

    """Satu simpul linked list: menyimpan satu catatan riwayat (dict)."""
 
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
 
 
class RiwayatLinkedList:
    """Doubly Linked List buatan sendiri (punya head dan tail)."""
 
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0

 
    def kosong(self):
        return self.head is None
 
    def insert_akhir(self, data):
        """Tambah node di akhir lewat pointer tail, tanpa menelusuri list: O(1)."""
        baru = Node(data)
        if self.head is None:
            self.head = baru
            self.tail = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
            self.tail = baru
        self.jumlah += 1

 
    def telusuri(self):
        """Traversal dari head ke ujung, menghasilkan data tiap node (lama ke baru)."""
        saat_ini = self.head
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.next
 
    def telusuri_mundur(self):
        """Traversal dari tail mundur lewat prev, menghasilkan data baru ke lama."""
        saat_ini = self.tail
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.prev

 
 
daftar_riwayat = RiwayatLinkedList()

# ---------------------------------------------------------------- R1
def catat_riwayat(aksi, kode, nama, nilai_lama, nilai_baru, aksi_dibatalkan="-"):
    """Catat satu riwayat di akhir linked list. aksi_dibatalkan hanya terisi untuk aksi UNDO."""

    riwayat = {
        "no_urut": daftar_riwayat.jumlah + 1,
        "aksi": aksi,
        "kode_tiket": kode,
        "nama_pelapor": nama,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,
    }
    daftar_riwayat.insert_akhir(riwayat)
    print("Riwayat tercatat.")

# ---------------------------------------------------------------- tampilan tabel
def cetak_header():
    print(f"{'No':<3} {'Waktu':<19} {'Aksi':<19} {'Kode':<15} "
          f"{'Nama Pelapor':<16} {'Nilai Lama':<24} Nilai Baru")
    print("-" * 125)
 
 
def cetak_baris(r):
    aksi = r["aksi"]
    if aksi == "UNDO":
        aksi = f"UNDO ({r['aksi_dibatalkan']})"
    print(f"{r['no_urut']:<3} {r['waktu']:<19} {aksi:<19} {r['kode_tiket']:<15} "
          f"{r['nama_pelapor'][:16]:<16} {r['nilai_lama'][:24]:<24} {r['nilai_baru']}")
 
 
# ---------------------------------------------------------------- R2
def tampilkan_riwayat():
    """Tampilkan seluruh riwayat dari yang paling lama ke paling baru."""
    garis("RIWAYAT PENANGANAN TIKET")
    if daftar_riwayat.kosong():
        print("Belum ada riwayat.")
        return
    cetak_header()
    tambah = antre = ubah = hapus = undo = total = 0
    for r in daftar_riwayat.telusuri():
        cetak_baris(r)
        total += 1
        if r["aksi"] == "TAMBAH":
            tambah += 1
        elif r["aksi"] == "TAMBAH_ANTREAN":
            antre += 1
        elif r["aksi"] == "UBAH_STATUS":
            ubah += 1
        elif r["aksi"] == "HAPUS":
            hapus += 1
        elif r["aksi"] == "UNDO":
            undo += 1
    print(f"\nRingkasan: TAMBAH {tambah} | TAMBAH_ANTREAN {antre} | UBAH_STATUS {ubah} | "
          f"HAPUS {hapus} | UNDO {undo} | Total {total}")

# ---------------------------------------------------------------- R3
def riwayat_per_tiket():
    """Tampilkan seluruh jejak penanganan satu tiket berdasarkan kode tiket."""
    garis("RIWAYAT PER TIKET")
    kode = input("Masukkan kode tiket: ").strip()
    if not kode:
        print("Kode tiket tidak boleh kosong.")
        return
    cocok = 0
    for r in daftar_riwayat.telusuri():
        if r["kode_tiket"].upper() == kode.upper():
            if cocok == 0:
                cetak_header()
            cetak_baris(r)
            cocok += 1
    if cocok == 0:
        print(f"Tidak ada riwayat untuk tiket dengan kode '{kode}'.")
    else:
        print(f"\nMenampilkan {cocok} riwayat untuk tiket {kode}.")
# ---------------------------------------------------------------- R4
def riwayat_terbaru():
    """Tampilkan N riwayat terakhir, dari yang paling baru ke yang lebih lama."""
    garis("RIWAYAT TERBARU")
    if daftar_riwayat.kosong():
        print("Belum ada riwayat.")
        return
    teks = input("Jumlah riwayat yang ingin ditampilkan (N): ").strip()
    if not teks.isdecimal() or int(teks) < 1:
        print("N harus berupa angka bulat lebih dari 0.")
        return
    n = int(teks)
    cetak_header()
    ditampilkan = 0
    for r in daftar_riwayat.telusuri_mundur():   # mulai dari tail, mundur lewat prev
        cetak_baris(r)
        ditampilkan += 1
        if ditampilkan == n:                      # berhenti setelah N catatan
            break
    print(f"\nMenampilkan {ditampilkan} riwayat terbaru.")
