#!/usr/bin/env python3
"""Integrasikan konten v1.2 (bahasa, alam, pahlawan/tokoh, sejarah) ke index.html."""
import json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "index.html"
s = P.read_text(encoding="utf-8")
if "language:" in s and "CULTURE_LABELS = { house:" in s and "language: 'Bahasa daerah'" in s:
    print("Sudah v1.2, tidak dipatch ulang."); sys.exit(0)

data = {x["code"]: x for x in json.loads((ROOT / "data/konten-v12.json").read_text(encoding="utf-8"))}
assert len(data) == 38
# Lunakkan klaim yang diperdebatkan antar-sumber (gubernur pertama/kedua Kalteng)
data["62"]["hero"] = "Tjilik Riwut — pahlawan nasional dari Kalimantan Tengah"

shutil.copyfile(P, ROOT / "backup/index-v1.1-website.html")

def rep(old, new, n=1):
    global s
    assert s.count(old) >= n, f"anchor tidak ketemu: {old[:90]!r}"
    s = s.replace(old, new, n)

# 1. Gabungkan field baru ke tiap objek PROVINCES
merged = 0
for code, x in data.items():
    pat = re.compile(r"(\{ code: '" + code + r"',.*?summary: '(?:[^'\\]|\\.)*')(\s*\})", re.S)
    def add(m, x=x):
        return (m.group(1)
                + ", language: " + json.dumps(x["language"], ensure_ascii=False)
                + ", nature: " + json.dumps(x["nature"], ensure_ascii=False)
                + ", hero: " + json.dumps(x["hero"], ensure_ascii=False)
                + ", history: " + json.dumps(x["history"], ensure_ascii=False)
                + m.group(2))
    s, n = pat.subn(add, s, count=1)
    assert n == 1, f"provinsi {code} tidak tergabung"
    merged += 1
print("field tergabung:", merged)

# 2. Label versi
rep("ENSIKLOPEDIA INTERAKTIF • 38 PROVINSI • v1.1", "ENSIKLOPEDIA INTERAKTIF • 38 PROVINSI • v1.2")
rep("NUSANTARA QUEST v1.1", "NUSANTARA QUEST v1.2")

# 3. Panel provinsi tab Budaya: 4 kartu baru setelah ikon
anchor = """              <div>
                <div class="font-ui text-[10px] text-[#116475]">IKON &amp; DESTINASI</div>
                <div class="text-[21px] font-bold text-ink leading-tight">${prov.landmark}</div>
              </div>
            </div>"""
addition = anchor + """
            <div class="px-box-sm p-3.5 bg-white flex items-start gap-3">
              <div class="w-10 h-10 bg-teal-300 border-2 border-ink flex items-center justify-center shrink-0">
                <i data-lucide="languages" class="w-5 h-5 text-ink"></i>
              </div>
              <div>
                <div class="font-ui text-[10px] text-[#0f766e]">BAHASA DAERAH YANG DIKENAL</div>
                <div class="text-[21px] font-bold text-ink leading-tight">${prov.language}</div>
              </div>
            </div>
            <div class="px-box-sm p-3.5 bg-white flex items-start gap-3">
              <div class="w-10 h-10 bg-green-300 border-2 border-ink flex items-center justify-center shrink-0">
                <i data-lucide="leaf" class="w-5 h-5 text-ink"></i>
              </div>
              <div>
                <div class="font-ui text-[10px] text-[#166534]">ALAM KHAS</div>
                <div class="text-[21px] font-bold text-ink leading-tight">${prov.nature}</div>
              </div>
            </div>
            <div class="px-box-sm p-3.5 bg-white flex items-start gap-3">
              <div class="w-10 h-10 bg-yellow-300 border-2 border-ink flex items-center justify-center shrink-0">
                <i data-lucide="medal" class="w-5 h-5 text-ink"></i>
              </div>
              <div>
                <div class="font-ui text-[10px] text-[#854d0e]">PAHLAWAN / TOKOH</div>
                <div class="text-[21px] font-bold text-ink leading-tight">${prov.hero}</div>
              </div>
            </div>
            <div class="px-box-sm p-3.5 bg-[#fff7e0] flex items-start gap-3">
              <div class="w-10 h-10 bg-orange-300 border-2 border-ink flex items-center justify-center shrink-0">
                <i data-lucide="scroll-text" class="w-5 h-5 text-ink"></i>
              </div>
              <div>
                <div class="font-ui text-[10px] text-[#9a3412]">SEJARAH SINGKAT</div>
                <div class="text-[19px] text-ink leading-tight">${prov.history}</div>
              </div>
            </div>"""
rep(anchor, addition)

# 4. Penjelajah Budaya: kategori baru
rep('<button data-culture-cat="landmark" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">IKON &amp; DESTINASI</button>',
    '<button data-culture-cat="landmark" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">IKON &amp; DESTINASI</button>\n'
    '          <button data-culture-cat="language" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">BAHASA</button>\n'
    '          <button data-culture-cat="nature" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">ALAM KHAS</button>\n'
    '          <button data-culture-cat="hero" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">PAHLAWAN/TOKOH</button>\n'
    '          <button data-culture-cat="history" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">SEJARAH</button>')
rep("Lihat rumah adat, tari, kuliner, dan ikon dari seluruh 38 provinsi.",
    "Lihat rumah adat, tari, kuliner, ikon, bahasa, alam khas, pahlawan/tokoh, dan sejarah dari seluruh 38 provinsi.")
rep("const CULTURE_LABELS = { house: 'Rumah adat', dance: 'Tari tradisional', food: 'Kuliner khas', landmark: 'Ikon & destinasi' };",
    "const CULTURE_LABELS = { house: 'Rumah adat', dance: 'Tari tradisional', food: 'Kuliner khas', landmark: 'Ikon & destinasi', language: 'Bahasa daerah yang dikenal', nature: 'Alam khas', hero: 'Pahlawan / tokoh', history: 'Sejarah singkat' };")

# 5. Tabel perbandingan: baris baru
rep("${txtRow('IKON', a.landmark, b.landmark)}",
    "${txtRow('IKON', a.landmark, b.landmark)}\n"
    "            ${txtRow('BAHASA', a.language, b.language)}\n"
    "            ${txtRow('ALAM KHAS', a.nature, b.nature)}\n"
    "            ${txtRow('PAHLAWAN/TOKOH', a.hero, b.hero)}\n"
    "            ${txtRow('SEJARAH', a.history, b.history)}")

# 6. Pencarian mencakup field baru
rep("p.summary.toLowerCase().includes(q) ||",
    "p.summary.toLowerCase().includes(q) ||\n"
    "        p.language.toLowerCase().includes(q) ||\n"
    "        p.nature.toLowerCase().includes(q) ||\n"
    "        p.hero.toLowerCase().includes(q) ||\n"
    "        p.history.toLowerCase().includes(q) ||")
rep("const hay = `${p.name} ${p.capital} ${p.region} ${p.tz} ${p.house} ${p.dance} ${p.food} ${p.landmark} ${p.summary} ${p.code}`.toLowerCase();",
    "const hay = `${p.name} ${p.capital} ${p.region} ${p.tz} ${p.house} ${p.dance} ${p.food} ${p.landmark} ${p.language} ${p.nature} ${p.hero} ${p.history} ${p.summary} ${p.code}`.toLowerCase();")

# 7. Provinsi Hari Ini: baris bahasa + tokoh
rep('<p class="text-[18px] leading-tight text-[#332c24] mt-2">${p.summary}</p>',
    '<p class="text-[18px] leading-tight text-[#332c24] mt-2">${p.summary}</p>\n'
    '            <p class="text-[16px] text-[#5c5340] mt-2">Bahasa: ${p.language} • Tokoh: ${p.hero}</p>')

# 8. Footer: sumber konten v1.2
rep("Data wilayah dapat berubah mengikuti pemekaran resmi.",
    "Konten bahasa/alam/tokoh/sejarah diringkas dari sumber Kemendikbudristek, pemerintah daerah, dan Wikipedia Bahasa Indonesia; "
    "label pahlawan nasional hanya untuk yang bergelar resmi, selebihnya tokoh terkait daerah. Data wilayah dapat berubah mengikuti pemekaran resmi.")

P.write_text(s, encoding="utf-8")
print("Patch v1.2 OK, ukuran:", len(s.encode("utf-8")), "bytes")
