"""Fitur Undo (Tahap 3): Stack buatan sendiri.
 
Setiap aksi yang berhasil mengubah data (TAMBAH, UBAH_STATUS, HAPUS) direkam
sebagai satu dictionary lalu di-push ke stack. Undo mengambil entri paling atas
(LIFO) dan membalik aksinya. Stack hanya ada di memori dan hilang saat program
ditutup.
"""
 
 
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
