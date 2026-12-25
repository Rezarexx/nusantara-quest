Nusantara Quest v1.2 — Ensiklopedia Interaktif 38 Provinsi Indonesia (Versi Website)
====================================================================================

Cara membuka:
1. Ekstrak file zip ini.
2. Klik dua kali file "index.html" untuk membukanya di browser (Chrome, Edge, Firefox, atau Safari).
3. Pastikan koneksi internet aktif agar peta vektor TopoJSON 38 provinsi, ikon, dan font dapat dimuat.

Cara menerbitkan sebagai website:
- Unggah file "index.html" ke hosting statis apa pun (mis. GitHub Pages, Netlify, Vercel, Cloudflare Pages).
- Tidak perlu server/database; progres, marka buku, dan riwayat tersimpan di browser pengunjung (localStorage).
- Tautan langsung ke provinsi: tambahkan ?prov=KODE di akhir alamat, contoh: index.html?prov=33 (Jawa Tengah).
- Tautan langsung ke halaman: ?view=explore / ?view=index / ?view=stats / ?view=saved.

Halaman:
- PETA: peta interaktif 38 provinsi (zoom, pan, pencarian, filter kepulauan & zona waktu, 4 mode warna).
- KODEKS: kartu ensiklopedia 38 provinsi (pencarian budaya/kuliner/ikon, filter, urutan).
- JELAJAH (baru v1.1): Provinsi Hari Ini, Fakta Nusantara, Bandingkan Dua Provinsi, Penjelajah Budaya
  (rumah adat / tari / kuliner / ikon / bahasa / alam khas / pahlawan-tokoh / sejarah dari 38 provinsi).
- DATA: statistik & grafik wilayah (Chart.js).
- TAS: marka buku, riwayat terakhir dilihat, dan reset progres.

Fitur lain:
- Panel detail provinsi: Ringkasan, Budaya (termasuk bahasa daerah, alam khas, pahlawan/tokoh, sejarah singkat v1.2), Statistik + tombol salin tautan provinsi.
- Sistem XP, Level, Pangkat Penjelajah, dan Misi Aktif (+250 XP).
- 4 tema visual: RPG Perkamen, Cyberpunk Arcade, Game Boy Klasik, Cozy Pastel.
- Efek suara 8-bit (SFX) & filter layar retro (CRT), kini juga tersedia di menu HP.
- Pintasan keyboard: tekan "/" untuk fokus ke pencarian, Esc untuk menutup panel.

Sumber data:
- Kode wilayah & jumlah kab/kota/kecamatan/desa: Kemendagri (via apiindonesia.id).
- Ibu kota & zona waktu: Indonesiabaik.id / Wikipedia Bahasa Indonesia.
- Peta: TopoJSON 38 provinsi (CC BY 4.0) — https://github.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces
- Konten bahasa/alam/tokoh/sejarah: ringkasan dari Kemendikbudristek, pemerintah daerah, dan Wikipedia Bahasa Indonesia.
  Label pahlawan nasional hanya untuk yang bergelar resmi; selebihnya tokoh terkait daerah.
- Data wilayah dapat berubah mengikuti pemekaran resmi.
