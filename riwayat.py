"""Riwayat penanganan tiket (Tahap 2, langkah 1: Singly Linked List).
 
Setiap aksi yang berhasil (TAMBAH, UBAH_STATUS, HAPUS) dicatat sebagai satu
node baru di akhir linked list. Satu node menyimpan satu dictionary riwayat.
Data riwayat hanya ada di memori dan hilang saat program ditutup.
"""
 
class Node:
    """Satu simpul linked list: menyimpan satu catatan riwayat (dict)."""
 
    def __init__(self, data):
        self.data = data
        self.next = None
 
 
class RiwayatLinkedList:
    """Singly Linked List buatan sendiri (hanya punya head)."""
 
    def __init__(self):
        self.head = None
        self.jumlah = 0
 
    def kosong(self):
        return self.head is None
 
    def insert_akhir(self, data):
        """Tambah node di akhir. Harus berjalan dari head sampai ujung: O(n)."""
        baru = Node(data)
        if self.head is None:
            self.head = baru
        else:
            saat_ini = self.head
            while saat_ini.next is not None:
                saat_ini = saat_ini.next
            saat_ini.next = baru
        self.jumlah += 1
 
    def telusuri(self):
        """Traversal dari head ke ujung, menghasilkan data tiap node (lama ke baru)."""
        saat_ini = self.head
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.next
 
 
daftar_riwayat = RiwayatLinkedList()
