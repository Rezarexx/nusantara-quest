# Sumber dataset kabupaten/kota v3.0 (514 kabupaten/kota, 38 provinsi)

Gabungan empat dataset kawasan: kabkota-sumatra, kabkota-jawa-bali-nt,
kabkota-kalimantan-sulawesi, kabkota-maluku-papua (masing-masing dengan
file -sumber.md sendiri berisi URL/publikasi per provinsi dan keraguan rinci).

- population: BPS proyeksi pertengahan 2025 hasil SP2020, Tabel 3.1.1
  Provinsi Dalam Angka 2026. Pengecualian: Jawa Timur edisi 2025 (seri
  proyeksi sama); Kepulauan Bangka Belitung buku Proyeksi Penduduk
  Kabupaten/Kota 2020–2035 kolom 2025. Bukan Dukcapil/SUPAS. Presisi
  mengikuti terbitan (jiwa eksak s.d. kelipatan 100).
- area_km2 + capital: Tabel 1.1.1 publikasi yang sama. Basis luas TIDAK
  seragam: Kepmendagri 300.2.2-2138/2025 untuk sebagian besar provinsi;
  100.1.1-6117/2022 untuk Aceh, DKI, Jawa Timur, NTB; luas daratan BPS
  untuk Maluku–Papua. Jangan dicampur dengan statistik-v17.json (basis
  2022); total luas provinsi dapat sedikit berbeda.
- code: kode Kemendagri Kepmendagri 300.2.2-2138/2025 jo. 2430/2025,
  sebagian lewat transkripsi daftar wilayah.
- province_code kode proyek: 91 Papua Barat, 92 Papua. code Kemendagri
  resmi kebalikannya (91 Papua, 92 Papua Barat) — cocokkan lewat
  province_name saat integrasi.
- DKI: 5 kota administrasi + 1 kabupaten administrasi (Kepulauan Seribu).
- Total 514 = 416 kabupaten + 98 kota; jumlah per provinsi cocok data
  aplikasi; 514 kode unik; tanpa field kosong.
- Keraguan utama: Padang Lawas Utara luas tercetak sama dengan Padang
  Lawas (diduga kekeliruan tabel BPS); Halmahera Tengah & Pegunungan
  Bintang seri provinsi vs kabupaten berbeda jauh (dipakai seri provinsi);
  Penajam Paser Utara/Kutai Kartanegara melonjak asumsi IKN; Kalsel dan
  Babel belum dicek baris-per-baris ke PDF edisi 2026; varian ibu kota
  dicatat di field note.
