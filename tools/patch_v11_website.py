#!/usr/bin/env python3
"""Patch Nusantara Quest v1.0 -> v1.1 Ensiklopedia Interaktif versi Website.
Idempotent guard: refuses to run twice."""
import pathlib, re, sys

P = pathlib.Path(__file__).resolve().parent.parent / "index.html"
s = P.read_text(encoding="utf-8")
if "view-explore" in s:
    print("Sudah v1.1, tidak dipatch ulang."); sys.exit(0)

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c >= n, f"anchor tidak ketemu ({c}): {old[:90]!r}"
    s = s.replace(old, new, n)

# ---------- 1. Head: meta website ----------
rep('<title>Nusantara Quest — Ensiklopedia Game 2D Retro Indonesia</title>',
    '<title>Nusantara Quest — Ensiklopedia Interaktif 38 Provinsi Indonesia</title>\n'
    '  <meta name="description" content="Ensiklopedia interaktif 38 provinsi Indonesia: peta retro, kodeks budaya, perbandingan provinsi, fakta Nusantara, dan statistik wilayah." />\n'
    '  <meta name="theme-color" content="#172c36" />\n'
    '  <meta property="og:title" content="Nusantara Quest — Ensiklopedia Interaktif 38 Provinsi" />\n'
    '  <meta property="og:description" content="Jelajahi peta, budaya, kuliner, dan data 38 provinsi Indonesia dalam gaya RPG retro 2D." />\n'
    '  <meta property="og:type" content="website" />\n'
    '  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 100 100%27%3E%3Crect width=%27100%27 height=%27100%27 fill=%27%23f5b82e%27/%3E%3Ctext x=%2750%27 y=%2768%27 font-size=%2758%27 text-anchor=%27middle%27%3E%F0%9F%A7%AD%3C/text%3E%3C/svg%3E" />')
rep('ENSIKLOPEDIA RPG • 38 PROVINSI', 'ENSIKLOPEDIA INTERAKTIF • 38 PROVINSI • v1.1')

# ---------- 2. Nav desktop + mobile: tambah JELAJAH ----------
rep('''        <button data-view="stats" class="nav-tab px-3 py-1.5 text-[11px] font-ui flex items-center gap-1.5 whitespace-nowrap">''',
    '''        <button data-view="explore" class="nav-tab px-3 py-1.5 text-[11px] font-ui flex items-center gap-1.5 whitespace-nowrap">
          <i data-lucide="compass" class="w-3.5 h-3.5"></i> JELAJAH
        </button>
        <button data-view="stats" class="nav-tab px-3 py-1.5 text-[11px] font-ui flex items-center gap-1.5 whitespace-nowrap">''')
rep('''        <button data-view="stats" class="nav-tab-mobile px-btn px-btn-cream py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center">''',
    '''        <button data-view="explore" class="nav-tab-mobile px-btn px-btn-cream py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center">
          <i data-lucide="compass" class="w-3.5 h-3.5"></i> JELAJAH
        </button>
        <button data-view="stats" class="nav-tab-mobile px-btn px-btn-cream py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center">''')
# SFX/CRT di menu mobile (sebelumnya tersembunyi di HP)
rep('''          <span id="savedCountBadgeMobile" class="px-1.5 bg-ruby text-white text-[10px] border border-ink hidden">0</span>
        </button>
      </div>
    </div>''',
    '''          <span id="savedCountBadgeMobile" class="px-1.5 bg-ruby text-white text-[10px] border border-ink hidden">0</span>
        </button>
      </div>
      <div class="grid grid-cols-2 gap-2">
        <button id="sfxToggleBtnMobile" class="px-btn px-btn-dark py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center">
          <i data-lucide="volume-2" class="w-3.5 h-3.5"></i> <span id="sfxLabelMobile">SFX</span>
        </button>
        <button id="crtToggleBtnMobile" class="px-btn px-btn-dark py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center">
          <i data-lucide="tv" class="w-3.5 h-3.5"></i> <span id="crtLabelMobile">CRT</span>
        </button>
      </div>
    </div>''')

# ---------- 3. View JELAJAH ----------
explore_html = '''
    <!-- ==================== VIEW 3: JELAJAH ENSIKLOPEDIA ==================== -->
    <section id="view-explore" class="view-section hidden flex-1 max-w-[1440px] w-full mx-auto px-4 sm:px-6 py-6 sm:py-8">
      <div class="px-box px-4 py-3 mb-6 inline-block">
        <h1 class="font-pixel text-sm sm:text-base text-ink leading-relaxed">JELAJAH ENSIKLOPEDIA</h1>
        <p class="text-[19px] text-[#4a4132] mt-1">Provinsi hari ini, fakta Nusantara, perbandingan antarprovinsi, dan penjelajah budaya.</p>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-5 mb-5">
        <div class="px-box p-4 sm:p-5">
          <div class="flex items-center gap-2 mb-3">
            <i data-lucide="calendar-days" class="w-5 h-5 text-[#9a5f00]"></i>
            <h2 class="font-ui text-[13px] font-bold text-ink">PROVINSI HARI INI</h2>
            <span id="dailyDate" class="font-ui text-[10px] text-[#6d604a] ml-auto"></span>
          </div>
          <div id="dailyCard"></div>
        </div>

        <div class="px-box p-4 sm:p-5 flex flex-col">
          <div class="flex items-center gap-2 mb-3">
            <i data-lucide="lightbulb" class="w-5 h-5 text-[#9a5f00]"></i>
            <h2 class="font-ui text-[13px] font-bold text-ink">FAKTA NUSANTARA</h2>
          </div>
          <p id="factText" class="text-[21px] leading-snug text-ink flex-1"></p>
          <div class="flex flex-wrap gap-2 mt-4">
            <button id="factShuffleBtn" class="px-btn px-btn-gold px-3.5 py-2 text-[11px] inline-flex items-center gap-1.5">
              <i data-lucide="shuffle" class="w-3.5 h-3.5"></i> FAKTA LAIN
            </button>
            <button id="factOpenBtn" class="px-btn px-btn-teal px-3.5 py-2 text-[11px] hidden">BUKA PROVINSINYA</button>
          </div>
        </div>
      </div>

      <div class="px-box p-4 sm:p-5 mb-5">
        <div class="flex items-center gap-2 mb-1">
          <i data-lucide="scale" class="w-5 h-5 text-[#9a5f00]"></i>
          <h2 class="font-ui text-[13px] font-bold text-ink">BANDINGKAN DUA PROVINSI</h2>
        </div>
        <p class="text-[17px] text-[#5c5340] mb-4">Angka yang lebih besar ditandai bintang emas.</p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-4">
          <select id="compareA" class="px-input px-3 py-2 font-ui text-[12px] cursor-pointer w-full" aria-label="Provinsi pertama"></select>
          <select id="compareB" class="px-input px-3 py-2 font-ui text-[12px] cursor-pointer w-full" aria-label="Provinsi kedua"></select>
        </div>
        <div id="compareResult" class="overflow-x-auto custom-scroll"></div>
      </div>

      <div class="px-box p-4 sm:p-5">
        <div class="flex items-center gap-2 mb-1">
          <i data-lucide="landmark" class="w-5 h-5 text-[#9a5f00]"></i>
          <h2 class="font-ui text-[13px] font-bold text-ink">PENJELAJAH BUDAYA</h2>
        </div>
        <p class="text-[17px] text-[#5c5340] mb-4">Lihat rumah adat, tari, kuliner, dan ikon dari seluruh 38 provinsi. Klik untuk membuka kodeksnya.</p>
        <div class="flex flex-wrap gap-2 mb-4" id="cultureCatBar">
          <button data-culture-cat="house" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">RUMAH ADAT</button>
          <button data-culture-cat="dance" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">TARI</button>
          <button data-culture-cat="food" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">KULINER</button>
          <button data-culture-cat="landmark" class="culture-cat-btn px-btn px-btn-cream px-3 py-1.5 text-[11px]">IKON &amp; DESTINASI</button>
        </div>
        <div id="cultureGrid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3"></div>
      </div>
    </section>

'''
rep('    <!-- ==================== VIEW 3: DATA & STATISTIK ==================== -->',
    explore_html + '    <!-- ==================== VIEW 4: DATA & STATISTIK ==================== -->')
rep('VIEW 4: TAS / TERSIMPAN', 'VIEW 5: TAS / TERSIMPAN')

# ---------- 4. Tas: tombol reset progres ----------
rep('''        <button id="clearSavedBtn" class="hidden px-btn px-btn-ruby px-3.5 py-2 text-[11px] w-fit">
          HAPUS SEMUA
        </button>''',
    '''        <div class="flex flex-wrap gap-2">
          <button id="resetProgressBtn" class="px-btn px-btn-cream px-3.5 py-2 text-[11px] inline-flex items-center gap-1.5">
            <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i> RESET PROGRES
          </button>
          <button id="clearSavedBtn" class="hidden px-btn px-btn-ruby px-3.5 py-2 text-[11px]">
            HAPUS SEMUA MARKA
          </button>
        </div>''')

# ---------- 5. Footer sumber data ----------
rep('''  </main>

  <!-- ==================== RETRO RPG DIALOGUE / CODEX DRAWER ==================== -->''',
    '''  </main>

  <footer class="bg-[#172c36] border-t-4 border-ink text-[#cfeaf2]">
    <div class="max-w-[1440px] mx-auto px-4 sm:px-6 py-4 flex flex-col md:flex-row md:items-center justify-between gap-2 text-[16px] leading-snug">
      <div><span class="font-pixel text-[9px] text-gold">NUSANTARA QUEST v1.1</span> — Ensiklopedia interaktif 38 provinsi Indonesia.</div>
      <div class="text-[#8ab8c7]">
        Sumber: kode wilayah &amp; jumlah wilayah Kemendagri (via apiindonesia.id), ibu kota &amp; zona waktu Indonesiabaik.id/Wikipedia,
        peta <a class="underline decoration-gold underline-offset-2 hover:text-gold" href="https://github.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces" target="_blank" rel="noopener noreferrer">TopoJSON 38 provinsi</a> (CC BY 4.0).
        Data wilayah dapat berubah mengikuti pemekaran resmi.
      </div>
    </div>
  </footer>

  <!-- ==================== RETRO RPG DIALOGUE / CODEX DRAWER ==================== -->''')

# ---------- 6. Drawer: tombol bagikan ----------
rep('''          <button id="drBookmarkBtn" class="px-btn px-btn-cream p-2" title="Simpan ke tas" aria-label="Simpan provinsi">''',
    '''          <button id="drShareBtn" class="px-btn px-btn-cream p-2" title="Salin tautan provinsi ini" aria-label="Salin tautan provinsi">
            <i data-lucide="share-2" class="w-4 h-4"></i>
          </button>
          <button id="drBookmarkBtn" class="px-btn px-btn-cream p-2" title="Simpan ke tas" aria-label="Simpan provinsi">''')

# ---------- 7. State: riwayat + kategori budaya + fakta ----------
rep("      saved: safeGet('nusantara_atlas_saved', []),",
    "      saved: safeGet('nusantara_atlas_saved', []),\n"
    "      recent: safeGet('nusantara_quest_recent', []),\n"
    "      cultureCat: 'house',\n"
    "      factIdx: -1,")

# ---------- 8. Helper: riwayat, URL, bagikan, reset ----------
helpers = '''
    // =========================================================================
    // 3B. RIWAYAT, TAUTAN LANGSUNG & RESET (v1.1 website)
    // =========================================================================
    function addRecent(code) {
      state.recent = [code, ...state.recent.filter(c => c !== code)].slice(0, 8);
      safeSet('nusantara_quest_recent', state.recent);
    }

    function syncUrl(view, code) {
      try {
        const params = new URLSearchParams();
        if (view && view !== 'map') params.set('view', view);
        if (code) params.set('prov', code);
        const qs = params.toString();
        history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
      } catch (e) { /* file:// di sebagian browser menolak replaceState */ }
    }

    async function copyProvinceLink(code) {
      const prov = provinceByCode.get(code);
      const url = location.href.split('?')[0].split('#')[0] + '?prov=' + code;
      try {
        await navigator.clipboard.writeText(url);
        showToast(`Tautan ${prov ? prov.name : 'provinsi'} tersalin!`);
      } catch (e) {
        const ta = document.createElement('textarea');
        ta.value = url;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); showToast('Tautan provinsi tersalin!'); }
        catch (err) { showToast(url); }
        ta.remove();
      }
    }

    function resetProgress() {
      if (!window.confirm('Reset progres penjelajahan? XP, level, misi, provinsi terjelajah, dan riwayat akan dihapus. Marka buku dan tema tetap disimpan.')) return;
      state.discovered = [];
      state.xp = 0;
      state.questIdx = 0;
      state.recent = [];
      safeSet('nusantara_quest_discovered', state.discovered);
      safeSet('nusantara_quest_xp', state.xp);
      safeSet('nusantara_quest_idx', state.questIdx);
      safeSet('nusantara_quest_recent', state.recent);
      updatePlayerHUD();
      updateQuestUI();
      updateMapStyles();
      if (state.view === 'index') renderIndex();
      if (state.view === 'saved') renderSaved();
      if (state.selectedCode) {
        document.getElementById('drDiscBadge').classList.add('hidden');
      }
      SFX.questClear();
      showToast('Progres direset. Selamat menjelajah dari awal!');
      lucide.createIcons();
    }

'''
rep("    function formatNum(num) {", helpers + "    function formatNum(num) {")

# ---------- 9. switchView + applyTheme: view explore ----------
rep("      if (viewName === 'index') renderIndex();",
    "      if (viewName === 'index') renderIndex();\n      if (viewName === 'explore') renderExplore();\n      syncUrl(viewName, state.selectedCode);")
rep("      if (state.view === 'index') renderIndex();\n      if (state.view === 'saved') renderSaved();",
    "      if (state.view === 'index') renderIndex();\n      if (state.view === 'explore') renderExplore();\n      if (state.view === 'saved') renderSaved();")

# ---------- 10. selectProvince / closeDrawer: riwayat + URL ----------
rep("      discoverProvince(code);\n      updateMapStyles();",
    "      discoverProvince(code);\n      addRecent(code);\n      syncUrl(state.view, code);\n      updateMapStyles();")
rep("      state.selectedCode = null;\n      updateMapStyles();\n    }",
    "      state.selectedCode = null;\n      syncUrl(state.view, null);\n      updateMapStyles();\n    }")

# ---------- 11. Pencarian lebih luas ----------
rep("""        p.landmark.toLowerCase().includes(q) ||
        p.food.toLowerCase().includes(q) ||
        p.code.includes(q)""",
    """        p.landmark.toLowerCase().includes(q) ||
        p.food.toLowerCase().includes(q) ||
        p.house.toLowerCase().includes(q) ||
        p.dance.toLowerCase().includes(q) ||
        p.summary.toLowerCase().includes(q) ||
        p.tz.toLowerCase() === q ||
        p.code.includes(q)""")
rep("const hay = `${p.name} ${p.capital} ${p.house} ${p.dance} ${p.food} ${p.landmark} ${p.code}`.toLowerCase();",
    "const hay = `${p.name} ${p.capital} ${p.region} ${p.tz} ${p.house} ${p.dance} ${p.food} ${p.landmark} ${p.summary} ${p.code}`.toLowerCase();")
rep('placeholder="Cari provinsi, ibu kota, ikon..."',
    'placeholder="Cari provinsi, ibu kota, budaya, ikon... ( / )"')
rep('placeholder="Cari nama, ibu kota, ikon..."',
    'placeholder="Cari nama, ibu kota, budaya, kuliner, ikon..."')

# ---------- 12. renderSaved: riwayat terakhir dilihat ----------
new_saved = '''    function renderSaved() {
      const container = document.getElementById('savedContainer');
      const clearBtn = document.getElementById('clearSavedBtn');
      const items = state.saved.map(c => provinceByCode.get(c)).filter(Boolean);
      const recentItems = state.recent.map(c => provinceByCode.get(c)).filter(Boolean);
      clearBtn.classList.toggle('hidden', !items.length);

      let html = '';
      if (recentItems.length) {
        html += `
          <div class="px-box p-4 mb-5">
            <div class="flex items-center gap-2 mb-3">
              <i data-lucide="history" class="w-4 h-4 text-[#9a5f00]"></i>
              <h2 class="font-ui text-[12px] font-bold text-ink">TERAKHIR DILIHAT</h2>
              <button id="clearRecentBtn" class="ml-auto font-ui text-[10px] text-[#8a2632] underline underline-offset-2">HAPUS RIWAYAT</button>
            </div>
            <div class="flex flex-wrap gap-2">
              ${recentItems.map(p => `
                <button data-open-detail="${p.code}" class="px-btn px-btn-cream px-3 py-1.5 text-[11px] inline-flex items-center gap-1.5">
                  <span class="w-2.5 h-2.5 border border-ink shrink-0" style="background:${REGION_COLORS[p.region] || '#2ecc71'}"></span>
                  ${p.name} <span class="text-[#6d604a]">• ${p.capital}</span>
                </button>`).join('')}
            </div>
          </div>`;
      }

      if (!items.length) {
        html += `
          <div class="px-box p-10 text-center max-w-lg mx-auto">
            <div class="w-12 h-12 bg-cream border-[3px] border-ink flex items-center justify-center mx-auto mb-3">
              <i data-lucide="bookmark" class="w-6 h-6 text-ink"></i>
            </div>
            <h2 class="font-pixel text-xs text-ink leading-relaxed">TAS MASIH KOSONG!</h2>
            <p class="text-[19px] text-[#5c5340] mt-2">Klik tombol marka buku di panel provinsi untuk menyimpan favoritmu.</p>
            <button data-goto="map" class="px-btn px-btn-gold mt-5 px-4 py-2 text-[11px]">
              JELAJAHI PETA
            </button>
          </div>`;
      } else {
        html += `<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">${items.map(renderProvinceCard).join('')}</div>`;
      }
      container.innerHTML = html;
      bindCardActions(container);
      const gotoBtn = container.querySelector('[data-goto="map"]');
      if (gotoBtn) gotoBtn.addEventListener('click', () => { SFX.click(); switchView('map'); });
      const clearRecentBtn = document.getElementById('clearRecentBtn');
      if (clearRecentBtn) clearRecentBtn.addEventListener('click', () => {
        SFX.click();
        state.recent = [];
        safeSet('nusantara_quest_recent', state.recent);
        renderSaved();
        showToast('Riwayat terakhir dilihat dihapus');
      });
      lucide.createIcons();
    }

'''
s, n = re.subn(r"    function renderSaved\(\) \{.*?\n    \}\n\n    // =+\n    // 10\. RETRO CHART\.JS STATS",
               new_saved + "    // =========================================================================\n    // 10. RETRO CHART.JS STATS",
               s, count=1, flags=re.S)
assert n == 1, "renderSaved tidak terganti"

# ---------- 13. Fungsi Jelajah (fakta, harian, banding, budaya) ----------
explore_js = '''
    // =========================================================================
    // 9B. JELAJAH ENSIKLOPEDIA (v1.1 website)
    // =========================================================================
    const FACTS = [
      { text: 'Jawa Tengah memiliki desa/kelurahan terbanyak di Indonesia: 8.563 unit, sekaligus rumah bagi Candi Borobudur.', code: '33' },
      { text: 'Jawa Timur adalah provinsi dengan kabupaten/kota terbanyak (38) dan kecamatan terbanyak (666).', code: '35' },
      { text: 'Papua Pegunungan adalah satu-satunya provinsi di Indonesia yang tidak memiliki garis pantai.', code: '95' },
      { text: 'Dari 38 provinsi, 18 berada di zona WIB, 12 di WITA, dan 8 di WIT — Indonesia membentang tiga zona waktu.', code: null },
      { text: 'Kawasan Sumatra menampung provinsi terbanyak: 10 provinsi, dari Aceh sampai Kepulauan Riau.', code: '11' },
      { text: 'Total wilayah Indonesia dalam dataset ini: 416 kabupaten, 98 kota, 7.285 kecamatan, dan 83.762 desa/kelurahan.', code: null },
      { text: 'Kalimantan Barat dilintasi tepat oleh garis khatulistiwa di Kota Pontianak, dan dijuluki Negeri Seribu Sungai.', code: '61' },
      { text: 'Kepulauan Riau sebagian besar wilayahnya berupa perairan dan menjadi persimpangan jalur pelayaran dunia.', code: '21' },
      { text: 'Lima provinsi dalam dataset ini tercatat tanpa kota otonom: Sulawesi Barat, Papua Barat, Papua Selatan, Papua Tengah, dan Papua Pegunungan.', code: '76' },
      { text: 'DKI Jakarta unik: hanya 1 kabupaten (Kepulauan Seribu) berbanding 5 kota administrasi.', code: '31' },
      { text: 'Maluku pernah menjadi magnet perdagangan dunia sejak abad ke-16 sebagai Kepulauan Rempah penghasil cengkih dan pala.', code: '81' },
      { text: 'Papua Barat Daya adalah provinsi ke-38 Indonesia dan gerbang menuju Kepulauan Raja Ampat.', code: '96' },
      { text: 'Nusa Tenggara Timur adalah satu-satunya habitat alami komodo, kadal terbesar di dunia.', code: '53' },
      { text: 'Sumatera Barat adalah pusat kebudayaan Minangkabau dengan sistem kekerabatan matrilineal dan kuliner rendang.', code: '13' },
    ];

    function provinceOfDay() {
      const now = new Date();
      const key = now.getFullYear() * 372 + (now.getMonth() + 1) * 31 + now.getDate();
      return PROVINCES[key % PROVINCES.length];
    }

    function renderDaily() {
      const p = provinceOfDay();
      const dateEl = document.getElementById('dailyDate');
      if (dateEl) dateEl.textContent = new Intl.DateTimeFormat('id-ID', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date());
      const color = REGION_COLORS[p.region] || '#2ecc71';
      document.getElementById('dailyCard').innerHTML = `
        <div class="border-[3px] border-ink overflow-hidden">
          <div class="h-3 w-full border-b-2 border-ink" style="background:${color}"></div>
          <div class="p-3.5 bg-white/60">
            <div class="flex items-center gap-1.5 flex-wrap mb-1.5">
              <span class="px-1.5 py-0.5 bg-ink text-gold font-ui text-[9px]">${p.code}</span>
              <span class="px-1.5 py-0.5 border-2 border-ink font-ui text-[9px] bg-white">${p.region.toUpperCase()}</span>
              <span class="px-1.5 py-0.5 bg-gold border-2 border-ink font-ui text-[9px]">${p.tz}</span>
            </div>
            <h3 class="font-pixel text-[13px] text-ink leading-relaxed">${p.name.toUpperCase()}</h3>
            <p class="text-[17px] text-[#5c5340]">Ibu kota: <strong class="text-ink">${p.capital}</strong> • Ikon: ${p.landmark}</p>
            <p class="text-[18px] leading-tight text-[#332c24] mt-2">${p.summary}</p>
            <div class="flex flex-wrap gap-2 mt-3.5">
              <button data-open-detail="${p.code}" class="px-btn px-btn-teal px-3.5 py-1.5 text-[10px]">BUKA KODEKS</button>
              <button data-jump-map="${p.code}" class="px-btn px-btn-gold px-3.5 py-1.5 text-[10px] inline-flex items-center gap-1.5">
                <i data-lucide="map" class="w-3.5 h-3.5"></i> LIHAT DI PETA
              </button>
            </div>
          </div>
        </div>`;
      bindCardActions(document.getElementById('dailyCard'));
    }

    function renderFact() {
      if (state.factIdx < 0) state.factIdx = Math.floor(Math.random() * FACTS.length);
      const fact = FACTS[state.factIdx];
      document.getElementById('factText').textContent = fact.text;
      const openBtn = document.getElementById('factOpenBtn');
      openBtn.classList.toggle('hidden', !fact.code);
      openBtn.dataset.code = fact.code || '';
    }

    function populateCompareSelects() {
      ['compareA', 'compareB'].forEach((id, i) => {
        const sel = document.getElementById(id);
        if (!sel || sel.options.length) return;
        sel.innerHTML = PROVINCES.map(p => `<option value="${p.code}">${p.name}</option>`).join('');
        sel.value = i === 0 ? '33' : '35';
      });
    }

    function renderCompare() {
      populateCompareSelects();
      const a = provinceByCode.get(document.getElementById('compareA').value) || PROVINCES[0];
      const b = provinceByCode.get(document.getElementById('compareB').value) || PROVINCES[1];
      const numRow = (label, va, vb) => `
        <tr class="border-b-2 border-dashed border-[#c4b48a]">
          <th class="text-left font-ui text-[11px] text-[#6d604a] py-2 pr-2">${label}</th>
          <td class="py-2 px-2 text-center ${va > vb ? 'bg-[#fff1c2] font-bold' : ''}">${formatNum(va)}${va > vb ? ' ★' : ''}</td>
          <td class="py-2 px-2 text-center ${vb > va ? 'bg-[#fff1c2] font-bold' : ''}">${formatNum(vb)}${vb > va ? ' ★' : ''}</td>
        </tr>`;
      const txtRow = (label, va, vb) => `
        <tr class="border-b-2 border-dashed border-[#c4b48a]">
          <th class="text-left font-ui text-[11px] text-[#6d604a] py-2 pr-2">${label}</th>
          <td class="py-2 px-2 text-center">${va}</td>
          <td class="py-2 px-2 text-center">${vb}</td>
        </tr>`;
      document.getElementById('compareResult').innerHTML = `
        <table class="w-full min-w-[520px] text-[18px] text-ink">
          <thead>
            <tr class="border-b-[3px] border-ink">
              <th class="text-left font-ui text-[11px] text-[#6d604a] py-2 pr-2">ASPEK</th>
              <th class="py-2 px-2"><button data-open-detail="${a.code}" class="font-pixel text-[11px] underline decoration-gold decoration-2 underline-offset-4">${a.name.toUpperCase()}</button></th>
              <th class="py-2 px-2"><button data-open-detail="${b.code}" class="font-pixel text-[11px] underline decoration-gold decoration-2 underline-offset-4">${b.name.toUpperCase()}</button></th>
            </tr>
          </thead>
          <tbody>
            ${txtRow('IBU KOTA', a.capital, b.capital)}
            ${txtRow('KEPULAUAN', a.region, b.region)}
            ${txtRow('ZONA WAKTU', a.tz, b.tz)}
            ${numRow('KABUPATEN', a.kab, b.kab)}
            ${numRow('KOTA', a.kota, b.kota)}
            ${numRow('KAB + KOTA', a.kab + a.kota, b.kab + b.kota)}
            ${numRow('KECAMATAN', a.kec, b.kec)}
            ${numRow('DESA / KEL.', a.desa, b.desa)}
            ${txtRow('RUMAH ADAT', a.house, b.house)}
            ${txtRow('TARI', a.dance, b.dance)}
            ${txtRow('KULINER', a.food, b.food)}
            ${txtRow('IKON', a.landmark, b.landmark)}
          </tbody>
        </table>`;
      bindCardActions(document.getElementById('compareResult'));
    }

    const CULTURE_LABELS = { house: 'Rumah adat', dance: 'Tari tradisional', food: 'Kuliner khas', landmark: 'Ikon & destinasi' };

    function renderCulture() {
      document.querySelectorAll('.culture-cat-btn').forEach(btn => {
        const active = btn.dataset.cultureCat === state.cultureCat;
        btn.className = `culture-cat-btn px-btn ${active ? 'px-btn-gold' : 'px-btn-cream'} px-3 py-1.5 text-[11px]`;
      });
      const grid = document.getElementById('cultureGrid');
      grid.innerHTML = PROVINCES.map(p => `
        <button data-open-detail="${p.code}" class="text-left border-[3px] border-ink bg-white/70 hover:bg-[#fff0c2] transition p-3">
          <span class="flex items-center gap-1.5 font-ui text-[10px] text-[#6d604a]">
            <span class="w-2.5 h-2.5 border border-ink shrink-0" style="background:${REGION_COLORS[p.region] || '#2ecc71'}"></span>
            ${p.name.toUpperCase()}
          </span>
          <span class="block text-[19px] font-bold text-ink leading-tight mt-1">${p[state.cultureCat]}</span>
          <span class="block text-[15px] text-[#6d604a]">${CULTURE_LABELS[state.cultureCat]} • ${p.capital}</span>
        </button>`).join('');
      bindCardActions(grid);
    }

    function renderExplore() {
      renderDaily();
      renderFact();
      renderCompare();
      renderCulture();
      lucide.createIcons();
    }

'''
rep("    // =========================================================================\n    // 10. RETRO CHART.JS STATS",
    explore_js + "    // =========================================================================\n    // 10. RETRO CHART.JS STATS")

# ---------- 14. SFX/CRT refactor (desktop + mobile) ----------
old_sfx = """    document.getElementById('sfxToggleBtn').addEventListener('click', () => {
      sfxEnabled = !sfxEnabled;
      document.getElementById('sfxLabel').textContent = sfxEnabled ? 'SFX' : 'MUTE';
      document.getElementById('sfxToggleBtn').className = sfxEnabled
        ? 'px-btn px-btn-dark px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1'
        : 'px-btn px-btn-ruby px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1';
      if (sfxEnabled) SFX.click();
      showToast(sfxEnabled ? 'Efek suara 8-bit aktif' : 'Efek suara dimatikan');
    });

    document.getElementById('crtToggleBtn').addEventListener('click', () => {
      SFX.click();
      state.crt = !state.crt;
      document.body.classList.toggle('crt-on', state.crt);
      document.getElementById('crtToggleBtn').className = state.crt
        ? 'px-btn px-btn-gold px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1'
        : 'px-btn px-btn-dark px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1';
      showToast(state.crt ? 'Mode layar CRT retro aktif' : 'Mode layar CRT dimatikan');
    });"""
new_sfx = """    function toggleSfx() {
      sfxEnabled = !sfxEnabled;
      ['sfxLabel', 'sfxLabelMobile'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = sfxEnabled ? 'SFX' : 'MUTE';
      });
      const desk = document.getElementById('sfxToggleBtn');
      desk.className = (sfxEnabled ? 'px-btn px-btn-dark' : 'px-btn px-btn-ruby') + ' px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1';
      const mob = document.getElementById('sfxToggleBtnMobile');
      if (mob) mob.className = (sfxEnabled ? 'px-btn px-btn-dark' : 'px-btn px-btn-ruby') + ' py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center';
      if (sfxEnabled) SFX.click();
      showToast(sfxEnabled ? 'Efek suara 8-bit aktif' : 'Efek suara dimatikan');
    }
    document.getElementById('sfxToggleBtn').addEventListener('click', toggleSfx);
    document.getElementById('sfxToggleBtnMobile').addEventListener('click', toggleSfx);

    function toggleCrt() {
      SFX.click();
      state.crt = !state.crt;
      document.body.classList.toggle('crt-on', state.crt);
      const desk = document.getElementById('crtToggleBtn');
      desk.className = (state.crt ? 'px-btn px-btn-gold' : 'px-btn px-btn-dark') + ' px-2 py-1.5 text-[10px] hidden sm:inline-flex items-center gap-1';
      const mob = document.getElementById('crtToggleBtnMobile');
      if (mob) mob.className = (state.crt ? 'px-btn px-btn-gold' : 'px-btn px-btn-dark') + ' py-2 px-2.5 text-[11px] flex items-center gap-2 justify-center';
      showToast(state.crt ? 'Mode layar CRT retro aktif' : 'Mode layar CRT dimatikan');
    }
    document.getElementById('crtToggleBtn').addEventListener('click', toggleCrt);
    document.getElementById('crtToggleBtnMobile').addEventListener('click', toggleCrt);"""
rep(old_sfx, new_sfx)

# ---------- 15. Listener baru: share, reset, jelajah, keyboard ----------
rep("""    document.getElementById('drBookmarkBtn').addEventListener('click', () => {
      if (state.selectedCode) toggleBookmark(state.selectedCode);
    });""",
    """    document.getElementById('drBookmarkBtn').addEventListener('click', () => {
      if (state.selectedCode) toggleBookmark(state.selectedCode);
    });
    document.getElementById('drShareBtn').addEventListener('click', () => {
      SFX.click();
      if (state.selectedCode) copyProvinceLink(state.selectedCode);
    });""")
rep("    // Index filter listeners",
    """    // Jelajah listeners
    document.getElementById('factShuffleBtn').addEventListener('click', () => {
      SFX.click();
      let next = state.factIdx;
      while (FACTS.length > 1 && next === state.factIdx) next = Math.floor(Math.random() * FACTS.length);
      state.factIdx = next;
      renderFact();
    });
    document.getElementById('factOpenBtn').addEventListener('click', (e) => {
      const code = e.currentTarget.dataset.code;
      if (code) selectProvince(code, { openDrawer: true, zoomTo: false });
    });
    ['compareA', 'compareB'].forEach(id => {
      document.getElementById(id).addEventListener('change', () => { SFX.click(); renderCompare(); lucide.createIcons(); });
    });
    document.querySelectorAll('.culture-cat-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        SFX.click();
        state.cultureCat = btn.dataset.cultureCat;
        renderCulture();
      });
    });
    document.getElementById('resetProgressBtn').addEventListener('click', resetProgress);

    // Index filter listeners""")
rep("""    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeDrawer();
    });""",
    """    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeDrawer();
      const tag = (e.target && e.target.tagName) || '';
      if (e.key === '/' && tag !== 'INPUT' && tag !== 'SELECT' && tag !== 'TEXTAREA') {
        e.preventDefault();
        if (state.view === 'index') document.getElementById('indexSearchInput').focus();
        else { switchView('map'); document.getElementById('mapSearchInput').focus(); }
      }
    });""")

# ---------- 16. Init: tautan langsung ?view=&prov= ----------
rep("""      switchView('map');
      renderLegend();
      updateRegionChips();
      loadIndonesiaTopoJSON();
      lucide.createIcons();""",
    """      const params = new URLSearchParams(location.search);
      const startView = ['map', 'index', 'explore', 'stats', 'saved'].includes(params.get('view')) ? params.get('view') : 'map';
      switchView(startView);
      renderLegend();
      updateRegionChips();
      loadIndonesiaTopoJSON();
      const startProv = params.get('prov');
      if (startProv && provinceByCode.has(startProv)) {
        selectProvince(startProv, { openDrawer: true, zoomTo: startView === 'map' });
        if (startView === 'map') setTimeout(() => zoomToFeature(startProv), 1500);
      }
      lucide.createIcons();""")

P.write_text(s, encoding="utf-8")
print("Patch v1.1 OK, ukuran baru:", len(s.encode('utf-8')), "bytes")
