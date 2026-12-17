"""Data FAQ, kategori tiket, dan daftar status."""

FAQ = {
    "Akademik": [
        ("Bagaimana cara mengisi KRS?",
         "Login ke portal akademik pada masa KRS, pilih mata kuliah sesuai "
         "kuota SKS, lalu klik Simpan dan ajukan persetujuan ke dosen wali.",
         ["krs", "kartu rencana studi", "isi krs", "ambil mata kuliah"]),
        ("Bagaimana cara mengajukan cuti akademik?",
         "Ajukan surat permohonan cuti ke bagian akademik sebelum masa KRS, "
         "dengan persetujuan dosen wali dan ketua prodi.",
         ["cuti", "cuti akademik", "berhenti sementara"]),
        ("Bagaimana cara melihat nilai dan KHS?",
         "Buka portal akademik > menu KHS > pilih semester. Jika nilai belum "
         "muncul, hubungi dosen pengampu atau bagian akademik.",
         ["nilai", "khs", "ipk", "ips", "transkrip"]),
    ],

"Keuangan": [
        ("Bagaimana cara membayar UKT?",
         "Pembayaran UKT dilakukan melalui Virtual Account bank mitra kampus "
         "sesuai tagihan di portal. Simpan bukti pembayaran.",
         ["ukt", "spp", "bayar kuliah", "virtual account", "tagihan"]),
        ("Bagaimana cara mengajukan keringanan atau cicilan UKT?",
         "Ajukan permohonan ke bagian keuangan beserta dokumen pendukung "
         "(surat keterangan penghasilan orang tua) sebelum jatuh tempo.",
         ["keringanan", "cicil", "cicilan", "angsur", "dispensasi"]),
    ],

 "Beasiswa": [
        ("Beasiswa apa saja yang tersedia?",
         "Tersedia beasiswa prestasi, KIP Kuliah, dan beasiswa mitra. Info "
         "pendaftaran diumumkan di portal kemahasiswaan.",
         ["beasiswa", "kip", "bantuan biaya", "prestasi"]),
    ],

"Perpustakaan & Fasilitas": [
        ("Bagaimana cara meminjam buku perpustakaan?",
         "Tunjukkan KTM di meja sirkulasi. Maksimal 3 buku untuk 7 hari dan "
         "bisa diperpanjang 1 kali lewat portal perpustakaan.",
         ["pinjam buku", "perpustakaan", "perpanjang buku", "denda"]),
        ("Bagaimana cara mengakses WiFi kampus?",
         "Sambungkan ke WiFi kampus lalu login memakai NIM dan kata sandi "
         "portal. Jika gagal, hubungi UPT TIK.",
         ["wifi", "internet", "hotspot", "jaringan"]),
    ],

 "Akun & Layanan Digital": [
        ("Saya lupa password portal mahasiswa",
         "Klik 'Lupa Kata Sandi' di halaman login portal, lalu ikuti tautan "
         "reset yang dikirim ke email kampus. Atau datang ke UPT TIK.",
         ["lupa password", "lupa sandi", "reset password", "login", "akun"]),
        ("Bagaimana cara mengurus KTM yang hilang?",
         "Buat surat kehilangan dari kepolisian, isi formulir di bagian "
         "kemahasiswaan, dan bayar biaya cetak ulang.",
         ["ktm", "kartu mahasiswa", "kartu hilang", "hilang"]),
    ],
}

KATEGORI_TIKET = ["Akademik", "Keuangan", "Beasiswa",
                  "Perpustakaan & Fasilitas", "Akun & Layanan Digital", "Lainnya"]
STATUS = ["Open", "Diproses", "Selesai"]
PRIORITAS = ["Rendah", "Sedang", "Tinggi"]       
