from antrean import catat_laporan_berikutnya, laporkan_masalah, lihat_antrean
from chatbot import chatbot
from faq import tampilkan_faq
from riwayat import riwayat_per_tiket, riwayat_terbaru, tampilkan_riwayat
from staf import mode_staf
from tampilan import garis, tanya_kembali_menu
from tiket import buat_tiket, cek_status
from undo import lihat_aksi_terakhir, undo_terakhir


def main():
    menu = {
        "1": ("Pusat Bantuan (FAQ)", tampilkan_faq),
        "2": ("Chat dengan Bot", chatbot),
        "3": ("Buat Tiket Layanan", buat_tiket),
        "4": ("Cek Status Tiket", cek_status),
        "5": ("Mode Staf Kampus", mode_staf),
        "6": ("Tampilkan Riwayat", tampilkan_riwayat),
        "7": ("Riwayat per Tiket", riwayat_per_tiket),
        "8": ("Riwayat Terbaru", riwayat_terbaru),
        "9": ("Undo Aksi Terakhir", undo_terakhir),
        "10": ("Lihat Aksi Terakhir", lihat_aksi_terakhir),
        "11": ("Laporkan Masalah (Antrean)", laporkan_masalah),
        "12": ("Catat Laporan Berikutnya jadi Tiket", catat_laporan_berikutnya),
        "13": ("Lihat Antrean Laporan", lihat_antrean),
    }
    while True:
        garis("HELPDESK KAMPUS")
        for k, (nama, _) in menu.items():
            print(f"{k}. {nama}")
        print("0. Keluar")
        pilih = input("\nPilih menu: ").strip()
        if pilih == "0":
            print("Terima kasih sudah menghubungi Helpdesk Kampus!")
            break
        if pilih in menu:
            menu[pilih][1]()
            if not tanya_kembali_menu():
                print("Terima kasih sudah menghubungi Helpdesk Kampus!")
                break
        else:
            print("Pilihan tidak valid.")

        
if __name__ == "__main__":
    main()
