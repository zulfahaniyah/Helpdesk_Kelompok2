"""Antrean laporan masuk (Tahap 4): Queue buatan sendiri, tiga antrean per prioritas.
 
Laporan dari pengguna ditampung dulu di antrean, lalu staf mencatatnya menjadi
tiket. Prioritas Tinggi didahulukan, lalu Sedang, lalu Rendah. Di dalam satu
prioritas urutannya FIFO. Antrean hanya ada di memori dan hilang saat program
ditutup.
"""
 
from collections import deque
 
 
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
