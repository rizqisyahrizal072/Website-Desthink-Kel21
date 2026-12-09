import json

with open('real_schedules_master.json', 'r', encoding='utf-8') as f:
    real_schedules = json.load(f)

ROOMS_LIST = [
    { "id": "B2.006", "name": "Ruang B2.006", "building": "Gedung B", "floor": "Lantai 2", "capacity": 40, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B2.007", "name": "Ruang B2.007", "building": "Gedung B", "floor": "Lantai 2", "capacity": 40, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B3.000", "name": "Ruang B3.000", "building": "Gedung B", "floor": "Lantai 3", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B3.001", "name": "Ruang B3.001", "building": "Gedung B", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B3.002", "name": "Ruang B3.002", "building": "Gedung B", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B3.006", "name": "Ruang B3.006", "building": "Gedung B", "floor": "Lantai 3", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B3.007", "name": "Ruang B3.007", "building": "Gedung B", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B4.000", "name": "Ruang B4.000", "building": "Gedung B", "floor": "Lantai 4", "capacity": 40, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B4.001", "name": "Ruang B4.001", "building": "Gedung B", "floor": "Lantai 4", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B4.002", "name": "Ruang B4.002", "building": "Gedung B", "floor": "Lantai 4", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B4.005", "name": "Ruang B4.005", "building": "Gedung B", "floor": "Lantai 4", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B4.006", "name": "Ruang B4.006", "building": "Gedung B", "floor": "Lantai 4", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.000", "name": "Ruang B5.000", "building": "Gedung B", "floor": "Lantai 5", "capacity": 50, "facilities": ["AC", "Proyektor", "Whiteboard", "Sound System", "WiFi"] },
    { "id": "B5.001", "name": "Ruang B5.001", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.002", "name": "Ruang B5.002", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.005", "name": "Ruang B5.005", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.006", "name": "Ruang B5.006", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.007", "name": "Ruang B5.007", "building": "Gedung B", "floor": "Lantai 5", "capacity": 50, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.008", "name": "Ruang B5.008", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "B5.009", "name": "Ruang B5.009", "building": "Gedung B", "floor": "Lantai 5", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E1.004", "name": "Ruang E1.004 (Lab Multimedia)", "building": "Gedung E", "floor": "Lantai 1", "capacity": 35, "facilities": ["AC", "PC Workstation", "Proyektor", "WiFi"] },
    { "id": "E2.001", "name": "Ruang E2.001 (Lab Komputer 1)", "building": "Gedung E", "floor": "Lantai 2", "capacity": 40, "facilities": ["AC", "PC Desktop", "Proyektor", "WiFi"] },
    { "id": "E2.005", "name": "Ruang E2.005", "building": "Gedung E", "floor": "Lantai 2", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E2.006", "name": "Ruang E2.006", "building": "Gedung E", "floor": "Lantai 2", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.000", "name": "Ruang E3.000 (Lab Software)", "building": "Gedung E", "floor": "Lantai 3", "capacity": 40, "facilities": ["AC", "PC Desktop", "Proyektor", "WiFi"] },
    { "id": "E3.001", "name": "Ruang E3.001", "building": "Gedung E", "floor": "Lantai 3", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.002", "name": "Ruang E3.002", "building": "Gedung E", "floor": "Lantai 3", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.003", "name": "Ruang E3.003", "building": "Gedung E", "floor": "Lantai 3", "capacity": 35, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "F1.003", "name": "Ruang F1.003 (Lab Hardware)", "building": "Gedung F", "floor": "Lantai 1", "capacity": 30, "facilities": ["AC", "Oscilloscope", "Solder Station", "WiFi"] },
    { "id": "D1.003", "name": "Ruang D1.003 (Lab Microteaching)", "building": "Gedung D", "floor": "Lantai 1", "capacity": 30, "facilities": ["AC", "Kamera Perekam", "Smart TV", "WiFi"] },
    { "id": "A3.011", "name": "Ruang A3.011 (Auditorium)", "building": "Gedung A", "floor": "Lantai 3", "capacity": 150, "facilities": ["AC", "Proyektor Besar", "Sound System", "WiFi"] }
]

schedules_json_str = json.dumps(real_schedules, ensure_ascii=False)
rooms_json_str = json.dumps(ROOMS_LIST, ensure_ascii=False)

# Write template part by part
part1 = r"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KelasKita - Portal Perkuliahan & Ruang Kelas UPI Kampus di Cibiru</title>
  <link rel="icon" type="image/jpeg" href="logo_kelaskita.jpg">
  <!-- Tailwind CSS & FontAwesome -->
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
            mono: ['"JetBrains Mono"', 'monospace'],
          },
          colors: {
            'upi-red': '#990000',
            'upi-dark': '#6b0000',
            'rose-card': '#fff5f6',
            'rose-pill': '#ffe4e8',
            'rose-border': '#fecdd6',
            'crimson-hero': '#800a1b'
          }
        }
      }
    }
  </script>

  <style>
    /* Styling scrollbar bernuansa merah pastel */
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #faf5f6; }
    ::-webkit-scrollbar-thumb { background: #fca5a5; border-radius: 9999px; }
    ::-webkit-scrollbar-thumb:hover { background: #ef4444; }

    /* Aksesibilitas Ukuran Teks untuk Semua Usia */
    .font-size-normal { font-size: 100%; }
    .font-size-large { font-size: 112.5%; }
    .font-size-xlarge { font-size: 125%; }

    /* Mode Kontras Tinggi */
    .high-contrast {
      filter: contrast(125%);
    }

    /* Tab aktif bernuansa merah */
    .tab-active {
      background-color: #990000 !important;
      color: #ffffff !important;
      box-shadow: 0 4px 14px rgba(153, 0, 0, 0.25) !important;
    }

    /* Print layout */
    @media print {
      body { background: white !important; color: black !important; font-size: 10pt !important; }
      nav, #accessibility-bar, .no-print, #hero-carousel-section, #bento-quick-grid, footer { display: none !important; }
      #section-schedule { display: block !important; }
      .schedule-print-card { box-shadow: none !important; border: 1px solid #ccc !important; }
      table { border-collapse: collapse !important; width: 100% !important; }
      th, td { border: 1px solid #999 !important; padding: 6px !important; color: black !important; }
    }
  </style>
</head>
<body class="bg-[#faf5f6] text-slate-800 min-h-screen flex flex-col font-sans font-size-normal selection:bg-rose-500 selection:text-white">

  <!-- ========================================================================= -->
  <!-- 0. TOP BAR AKSESIBILITAS & LINK OPERATOR                                   -->
  <!-- ========================================================================= -->
  <div id="accessibility-bar" class="bg-white/80 backdrop-blur-md border-b border-rose-100 text-slate-600 text-xs py-1.5 px-4 sm:px-6 no-print">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      
      <!-- Identitas Kampus & Jam Nyata WIB -->
      <div class="flex items-center gap-2">
        <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-rose-50 text-upi-red border border-rose-200">
          <span class="w-2 h-2 rounded-full bg-upi-red animate-pulse"></span>
          KAMPUS CIBIRU
        </span>
        <span class="hidden sm:inline text-slate-300">|</span>
        <span class="text-slate-600 font-medium hidden sm:inline">
          <i class="fa-regular fa-calendar-days text-upi-red mr-1"></i> <span id="topbar-live-date">Senin, 1 Januari 2026</span>
        </span>
      </div>

      <!-- Toolbar Aksesibilitas Font & Tombol Pindah ke Halaman Operator -->
      <div class="flex items-center gap-3">
        <!-- Ukuran Teks untuk Semua Usia -->
        <div class="flex items-center gap-1 bg-rose-50/80 px-2 py-0.5 rounded-full border border-rose-200">
          <span class="text-[10px] uppercase font-bold text-slate-500 mr-1">Teks:</span>
          <button onclick="setAppFontSize('normal')" id="btn-font-normal" class="px-2 py-0.5 rounded-full font-black text-upi-red hover:bg-rose-200 transition" title="Ukuran Font Normal">A</button>
          <button onclick="setAppFontSize('large')" id="btn-font-large" class="px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 transition text-sm" title="Ukuran Font Lebih Besar">A+</button>
          <button onclick="setAppFontSize('xlarge')" id="btn-font-xlarge" class="px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 transition text-base" title="Ukuran Font Sangat Besar">A++</button>
        </div>

        <!-- Mode Kontras -->
        <button onclick="toggleHighContrast()" id="btn-high-contrast" class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold transition">
          <i class="fa-solid fa-circle-half-stroke text-slate-600"></i>
          <span class="hidden sm:inline">Kontras</span>
        </button>

        <!-- Tombol Pindah ke Halaman Operator Akademik -->
        <a href="operator.html" class="inline-flex items-center gap-1.5 px-3.5 py-1 bg-slate-900 hover:bg-slate-800 text-amber-300 font-bold rounded-full transition shadow-xs">
          <i class="fa-solid fa-lock text-[10px]"></i>
          <span>Portal Operator &rarr;</span>
        </a>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- BANNER PENGUMUMAN OPERATOR AKADEMIK (DISIARKAN MELALUI OPERATOR.HTML)      -->
  <!-- ========================================================================= -->
  <div id="operator-announcement-banner" class="hidden bg-gradient-to-r from-rose-600 via-red-600 to-rose-700 text-white font-bold px-4 py-3 shadow-md border-b-2 border-red-800 no-print transition duration-300">
    <div class="max-w-7xl mx-auto flex items-center justify-between gap-3 text-xs sm:text-sm">
      <div class="flex items-center gap-2.5">
        <span class="w-2.5 h-2.5 rounded-full bg-white animate-ping"></span>
        <i class="fa-solid fa-bullhorn text-base text-rose-200"></i>
        <span><strong>PENGUMUMAN OPERATOR:</strong> <span id="announcement-text"></span></span>
        <span id="announcement-time" class="text-[11px] bg-white/20 text-white px-2 py-0.5 rounded-full font-mono ml-1 hidden sm:inline"></span>
      </div>
      <button onclick="document.getElementById('operator-announcement-banner').classList.add('hidden')" class="hover:text-rose-200 cursor-pointer text-base p-1" title="Tutup pengumuman">
        <i class="fa-solid fa-xmark"></i>
      </button>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 1. FLOATING NAVBAR MAHASISWA (GAYA PILIHAN DENGAN BENTUK PILL HALUS)       -->
  <!-- ========================================================================= -->
  <header class="sticky top-2 z-40 max-w-7xl mx-auto px-4 sm:px-6 w-full no-print pt-2">
    <nav class="bg-white/95 backdrop-blur-md border border-rose-100 rounded-full px-4 sm:px-6 py-2.5 shadow-[0_8px_30px_rgb(153,0,0,0.06)] flex items-center justify-between gap-3">
      
      <!-- Logo KelasKita & Identitas Kampus -->
      <div class="flex items-center gap-3 cursor-pointer group" onclick="switchMainTab('live')">
        <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-full bg-rose-50 border border-rose-200 p-1 flex items-center justify-center shadow-xs overflow-hidden">
          <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-full w-full object-contain rounded-full">
        </div>
        <div class="hidden sm:block">
          <div class="flex items-center gap-1.5">
            <span class="font-black text-slate-900 text-sm tracking-tight">KelasKita</span>
            <span class="px-2 py-0.2 rounded-full text-[10px] font-black bg-rose-100 text-upi-red uppercase">Cibiru</span>
          </div>
          <p class="text-[11px] text-slate-400 font-medium">Platform Jadwal & Ruang Kuliah</p>
        </div>
      </div>

      <!-- 4 Fitur Utama Mahasiswa (Pill Navigation Tabs) -->
      <div class="flex items-center overflow-x-auto no-scrollbar py-0.5">
        <div class="inline-flex items-center bg-rose-50/70 p-1 rounded-full border border-rose-100 text-xs sm:text-sm font-bold gap-1 shadow-inner">
          
          <!-- 1. Data Real Kuliah -->
          <button id="nav-btn-live" onclick="switchMainTab('live')" class="tab-active px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer">
            <span class="w-2 h-2 rounded-full bg-rose-300 animate-ping"></span>
            <i class="fa-solid fa-satellite-dish"></i>
            <span>Data Real Kuliah</span>
          </button>

          <!-- 2. Jadwal Kuliah Prodi -->
          <button id="nav-btn-schedule" onclick="switchMainTab('schedule')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer">
            <i class="fa-solid fa-calendar-days text-slate-400"></i>
            <span>Jadwal Prodi</span>
          </button>

          <!-- 3. Cari Ruang Kelas -->
          <button id="nav-btn-classes" onclick="switchMainTab('classes')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer">
            <i class="fa-solid fa-door-open text-slate-400"></i>
            <span>Cari Ruang</span>
          </button>

          <!-- 4. Mading Organisasi -->
          <button id="nav-btn-proker" onclick="switchMainTab('proker')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer">
            <i class="fa-solid fa-bullhorn text-slate-400"></i>
            <span>Mading</span>
          </button>

        </div>
      </div>

      <!-- Aksi Cepat Kanan (Operator Button Pill) -->
      <div class="flex items-center gap-2">
        <a href="operator.html" class="hidden md:inline-flex items-center gap-1.5 px-4 py-2 rounded-full text-xs font-bold border-2 border-rose-200 text-upi-red hover:bg-rose-50 transition" title="Masuk ke Portal Operator Akademik">
          <i class="fa-solid fa-shield-halved text-xs"></i>
          <span>Mode Operator</span>
        </a>
      </div>

    </nav>
  </header>

  <!-- ========================================================================= -->
  <!-- KONTEN UTAMA HALAMAN                                                      -->
  <!-- ========================================================================= -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 space-y-6">

    <!-- ======================================================================= -->
    <!-- HERO SHOWCASE BANNER CAROUSEL (INSPIRASI GAYA BENTO / GENSHIN REFERENCE)  -->
    <!-- ======================================================================= -->
    <section id="hero-carousel-section" class="no-print">
      <div class="relative rounded-[32px] overflow-hidden bg-gradient-to-r from-[#700b1a] via-[#9e1127] to-[#c41e3a] text-white shadow-xl min-h-[250px] sm:min-h-[290px] flex flex-col justify-between p-6 sm:p-10 border border-rose-900/30">
        
        <!-- Decorative Organic Curve Background Wave -->
        <div class="absolute inset-0 pointer-events-none opacity-20">
          <svg class="w-full h-full object-cover" viewBox="0 0 1000 300" fill="none" preserveAspectRatio="none">
            <path d="M0,160 C200,280 400,60 700,200 C850,270 950,150 1000,100 L1000,300 L0,300 Z" fill="#ffffff"/>
            <circle cx="850" cy="80" r="120" fill="#ffffff" opacity="0.15"/>
            <circle cx="200" cy="50" r="80" fill="#ffffff" opacity="0.1"/>
          </svg>
        </div>

        <!-- Carousel Slide 1: Welcome to KelasKita -->
        <div id="hero-slide-1" class="hero-slide transition-opacity duration-500 relative z-10 flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
          <div class="max-w-2xl space-y-3">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-white/20 backdrop-blur-md border border-white/30 text-rose-100">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>UPI KAMPUS DI CIBIRU &bull; SEMESTER GANJIL 2026/2027</span>
            </div>
            <h1 class="text-3xl sm:text-5xl font-black tracking-tight leading-tight text-white drop-shadow-sm">
              KelasKita
            </h1>
            <p class="text-xs sm:text-base text-rose-100/90 leading-relaxed font-medium">
              Platform cerdas memantau aktivitas 31 ruang perkuliahan real-time, mengecek 562 jadwal kuliah seluruh program studi, dan mencari ruang kosong siap pakai.
            </p>
            <div class="pt-2 flex flex-wrap items-center gap-3">
              <button onclick="switchMainTab('classes')" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-white text-upi-red font-black text-xs sm:text-sm hover:bg-rose-50 transition shadow-md cursor-pointer">
                <span>Cari Ruang Kosong</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </button>
              <button onclick="switchMainTab('schedule')" class="text-xs sm:text-sm font-bold text-white underline underline-offset-4 hover:text-rose-200 transition py-2 px-3">
                Jadwal Kuliah Prodi &rarr;
              </button>
            </div>
          </div>

          <!-- Live Campus Digital Card on Right -->
          <div class="bg-white/10 backdrop-blur-md border border-white/20 p-4 sm:p-5 rounded-3xl text-right flex flex-col justify-center items-end shadow-inner self-stretch md:self-auto min-w-[220px]">
            <div class="text-[11px] font-bold text-rose-200 uppercase tracking-wider flex items-center gap-1.5">
              <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
              STATUS KAMPUS LIVE
            </div>
            <div id="hero-clock" class="text-2xl sm:text-3xl font-mono font-black text-white mt-1">08:45:00 WIB</div>
            <div id="hero-date" class="text-xs text-rose-100 font-medium mt-0.5">Senin, 1 Januari 2026</div>
            <div class="mt-3 pt-3 border-t border-white/20 flex items-center justify-end gap-2 text-xs">
              <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/30 text-emerald-200 font-bold border border-emerald-400/40">31 Ruangan Online</span>
            </div>
          </div>
        </div>

        <!-- Carousel Slide 2: Data Real Perkuliahan (Hidden initially) -->
        <div id="hero-slide-2" class="hero-slide hidden transition-opacity duration-500 relative z-10 flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
          <div class="max-w-2xl space-y-3">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-white/20 backdrop-blur-md border border-white/30 text-rose-100">
              <i class="fa-solid fa-satellite-dish"></i>
              <span>MONITOR PERKULIAHAN DETIK INI</span>
            </div>
            <h1 class="text-3xl sm:text-5xl font-black tracking-tight leading-tight text-white drop-shadow-sm">
              Data Real Kuliah
            </h1>
            <p class="text-xs sm:text-base text-rose-100/90 leading-relaxed font-medium">
              Pantau langsung perkuliahan yang sedang berlangsung detik ini di seluruh ruangan dan laboratorium kampus dengan hitungan mundur sisa waktu kelas.
            </p>
            <div class="pt-2">
              <button onclick="switchMainTab('live')" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-white text-upi-red font-black text-xs sm:text-sm hover:bg-rose-50 transition shadow-md cursor-pointer">
                <span>Buka Live Monitor</span>
                <i class="fa-solid fa-satellite-dish text-xs"></i>
              </button>
            </div>
          </div>
        </div>

        <!-- Carousel Slide 3: Mading & Organisasi (Hidden initially) -->
        <div id="hero-slide-3" class="hero-slide hidden transition-opacity duration-500 relative z-10 flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
          <div class="max-w-2xl space-y-3">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-white/20 backdrop-blur-md border border-white/30 text-rose-100">
              <i class="fa-solid fa-bullhorn"></i>
              <span>SARPRAS & ORMAWA UPI CIBIRU</span>
            </div>
            <h1 class="text-3xl sm:text-5xl font-black tracking-tight leading-tight text-white drop-shadow-sm">
              Mading Organisasi
            </h1>
            <p class="text-xs sm:text-base text-rose-100/90 leading-relaxed font-medium">
              Publikasikan agenda resmi BEM, HIMA, dan UKM serta ajukan permohonan peminjaman ruangan kampus yang terhubung langsung ke Operator Akademik.
            </p>
            <div class="pt-2">
              <button onclick="switchMainTab('proker')" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-white text-upi-red font-black text-xs sm:text-sm hover:bg-rose-50 transition shadow-md cursor-pointer">
                <span>Lihat Mading Organisasi</span>
                <i class="fa-solid fa-bullhorn text-xs"></i>
              </button>
            </div>
          </div>
        </div>

        <!-- Carousel Bottom Navigation (Pills & Chevrons) -->
        <div class="relative z-10 pt-4 flex items-center justify-between">
          <!-- Slide Pill Dots -->
          <div class="flex items-center gap-2">
            <button onclick="setHeroSlide(1)" id="hero-dot-1" class="w-8 h-2 rounded-full bg-white transition cursor-pointer" title="Slide 1"></button>
            <button onclick="setHeroSlide(2)" id="hero-dot-2" class="w-2.5 h-2 rounded-full bg-white/40 hover:bg-white/70 transition cursor-pointer" title="Slide 2"></button>
            <button onclick="setHeroSlide(3)" id="hero-dot-3" class="w-2.5 h-2 rounded-full bg-white/40 hover:bg-white/70 transition cursor-pointer" title="Slide 3"></button>
          </div>

          <!-- Arrows -->
          <div class="flex items-center gap-2">
            <button onclick="prevHeroSlide()" class="w-8 h-8 rounded-full bg-white/20 hover:bg-white text-white hover:text-upi-red backdrop-blur-md flex items-center justify-center text-xs transition cursor-pointer">
              <i class="fa-solid fa-chevron-left"></i>
            </button>
            <button onclick="nextHeroSlide()" class="w-8 h-8 rounded-full bg-white/20 hover:bg-white text-white hover:text-upi-red backdrop-blur-md flex items-center justify-center text-xs transition cursor-pointer">
              <i class="fa-solid fa-chevron-right"></i>
            </button>
          </div>
        </div>

      </div>
    </section>

    <!-- ======================================================================= -->
    <!-- BENTO GRID QUICK ACCESS (PERSIS MENGIKUTI STRUKTUR REFERENSI USER)       -->
    <!-- 4 Kolom: Ruang Pilihan | Pencarian Cepat | Status Sticker | Info Prodi   -->
    <!-- ======================================================================= -->
    <section id="bento-quick-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 no-print">
      
      <!-- BENTO 1: Ruang Pilihan > (Mirrors "Artwork >") -->
      <div class="bg-white rounded-[28px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] flex flex-col justify-between space-y-4">
        <div class="flex items-center justify-between">
          <h2 class="text-base font-black text-slate-900 flex items-center gap-1.5 cursor-pointer hover:text-upi-red transition" onclick="switchMainTab('classes')">
            <span>Ruang Pilihan</span>
            <i class="fa-solid fa-chevron-right text-xs text-rose-500"></i>
          </h2>
          <span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-rose-50 text-upi-red">Favorit</span>
        </div>

        <!-- 2 Preview Cards -->
        <div class="grid grid-cols-2 gap-2.5">
          <div onclick="jumpToCariKelas('E1.004', 'TODAY', '')" class="bg-gradient-to-br from-rose-950 to-slate-900 text-white rounded-2xl p-3 flex flex-col justify-between h-28 cursor-pointer hover:scale-102 transition shadow-sm">
            <span class="text-[9px] font-bold px-1.5 py-0.5 rounded-full bg-rose-500/40 text-rose-200 self-start">Lab Multimedia</span>
            <div>
              <div class="font-black text-xs">E1.004</div>
              <div class="text-[10px] text-rose-200">35 Kursi &bull; AC</div>
            </div>
          </div>
          <div onclick="jumpToCariKelas('A3.011', 'TODAY', '')" class="bg-gradient-to-br from-rose-900 to-red-950 text-white rounded-2xl p-3 flex flex-col justify-between h-28 cursor-pointer hover:scale-102 transition shadow-sm">
            <span class="text-[9px] font-bold px-1.5 py-0.5 rounded-full bg-amber-500/40 text-amber-200 self-start">Auditorium</span>
            <div>
              <div class="font-black text-xs">A3.011</div>
              <div class="text-[10px] text-rose-200">150 Kursi &bull; Sound</div>
            </div>
          </div>
        </div>

        <!-- Pill Button: View More -->
        <button onclick="switchMainTab('classes')" class="w-full py-2.5 bg-rose-50 hover:bg-rose-100 text-upi-red font-black text-xs rounded-full transition shadow-xs flex items-center justify-center gap-1.5 cursor-pointer">
          <span>Jelajahi Semua Ruang</span>
          <i class="fa-solid fa-arrow-right text-[10px]"></i>
        </button>
      </div>

      <!-- BENTO 2: Pencarian Cepat (Mirrors "Recent Search" with pill chips) -->
      <div class="bg-white rounded-[28px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-3">
        <h2 class="text-base font-black text-slate-900">Pencarian Cepat</h2>
        <div class="space-y-1.5 text-xs">
          <button onclick="quickFilterAction('ONGOING')" class="w-full py-2 px-3.5 rounded-full bg-rose-50 hover:bg-rose-100 text-rose-900 font-semibold flex items-center gap-2 cursor-pointer transition text-left">
            <i class="fa-solid fa-magnifying-glass text-[10px] text-upi-red"></i>
            <span class="truncate">Kuliah Sedang Berlangsung</span>
          </button>
          <button onclick="quickFilterAction('AVAILABLE')" class="w-full py-2 px-3.5 rounded-full bg-emerald-50 hover:bg-emerald-100 text-emerald-900 font-semibold flex items-center gap-2 cursor-pointer transition text-left">
            <i class="fa-solid fa-door-open text-[10px] text-emerald-600"></i>
            <span class="truncate">Ruangan Kosong Saat Ini</span>
          </button>
          <button onclick="quickFilterAction('GEDUNG_E')" class="w-full py-2 px-3.5 rounded-full bg-rose-50/70 hover:bg-rose-100 text-slate-800 font-semibold flex items-center gap-2 cursor-pointer transition text-left">
            <i class="fa-solid fa-desktop text-[10px] text-slate-500"></i>
            <span class="truncate">Lab Komputer Gedung E</span>
          </button>
          <button onclick="quickFilterAction('PRODI_PMM')" class="w-full py-2 px-3.5 rounded-full bg-slate-900 text-white font-bold flex items-center gap-2 cursor-pointer transition text-left shadow-xs">
            <i class="fa-solid fa-graduation-cap text-[10px] text-amber-300"></i>
            <span class="truncate">Jadwal S1 Multimedia (PMM)</span>
          </button>
          <button onclick="quickFilterAction('PRODI_RPL')" class="w-full py-2 px-3.5 rounded-full bg-white border border-rose-200 hover:bg-rose-50 text-slate-800 font-semibold flex items-center gap-2 cursor-pointer transition text-left">
            <i class="fa-solid fa-code text-[10px] text-rose-600"></i>
            <span class="truncate">Jadwal S1 Rekayasa Perangkat Lunak</span>
          </button>
        </div>
      </div>

      <!-- BENTO 3: Status Real-Time Kampus (Mirrors Character Stickers Cards) -->
      <div class="bg-white rounded-[28px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] flex flex-col justify-between space-y-3">
        <h2 class="text-base font-black text-slate-900">Status Kampus</h2>
        
        <!-- Top Status Card: Ruang Siap Pakai -->
        <div class="bg-emerald-50/70 border border-emerald-200/80 rounded-2xl p-3.5 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-emerald-500 text-white flex items-center justify-center text-lg shadow-sm">
              <i class="fa-solid fa-door-open"></i>
            </div>
            <div>
              <div class="text-xl font-black text-emerald-900" id="bento-count-avail">24</div>
              <div class="text-[11px] font-bold text-emerald-700">Ruang Siap Pakai</div>
            </div>
          </div>
          <span class="w-6 h-6 rounded-full bg-emerald-200 text-emerald-800 flex items-center justify-center text-xs">
            <i class="fa-solid fa-check"></i>
          </span>
        </div>

        <!-- Bottom Status Card: Kelas Sedang Berjalan -->
        <div class="bg-rose-50 border border-rose-200 rounded-2xl p-3.5 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-upi-red text-white flex items-center justify-center text-lg shadow-sm">
              <i class="fa-solid fa-chalkboard-user"></i>
            </div>
            <div>
              <div class="text-xl font-black text-rose-950" id="bento-count-ongoing">7</div>
              <div class="text-[11px] font-bold text-rose-700">Kuliah Berlangsung</div>
            </div>
          </div>
          <span class="w-6 h-6 rounded-full bg-rose-200 text-upi-red flex items-center justify-center text-xs animate-pulse">
            <i class="fa-solid fa-clock"></i>
          </span>
        </div>

      </div>

      <!-- BENTO 4: Direktori Layanan (Mirrors Category rows - Cryo/Sumeru/Akademiya) -->
      <div class="bg-white rounded-[28px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-3">
        <h2 class="text-base font-black text-slate-900">Direktori Akademik</h2>
        <div class="space-y-2 text-xs">
          
          <!-- Category 1: Program Studi -->
          <div onclick="switchMainTab('schedule')" class="p-2.5 rounded-2xl bg-rose-50/60 border border-rose-100/80 hover:bg-rose-100/70 transition flex items-center gap-3 cursor-pointer">
            <div class="w-9 h-9 rounded-xl bg-white border border-rose-200 text-upi-red flex items-center justify-center text-base shadow-2xs">
              <i class="fa-solid fa-graduation-cap"></i>
            </div>
            <div>
              <div class="font-extrabold text-slate-900">6 Program Studi</div>
              <div class="text-[10px] text-slate-500 font-medium">PMM, RPL, PGSD, PAUD, TEKKOM</div>
            </div>
          </div>

          <!-- Category 2: Ruangan Kampus -->
          <div onclick="switchMainTab('classes')" class="p-2.5 rounded-2xl bg-rose-50/60 border border-rose-100/80 hover:bg-rose-100/70 transition flex items-center gap-3 cursor-pointer">
            <div class="w-9 h-9 rounded-xl bg-white border border-rose-200 text-rose-600 flex items-center justify-center text-base shadow-2xs">
              <i class="fa-solid fa-building-columns"></i>
            </div>
            <div>
              <div class="font-extrabold text-slate-900">31 Ruang Perkuliahan</div>
              <div class="text-[10px] text-slate-500 font-medium">Gedung B, E, F, D, dan A</div>
            </div>
          </div>

          <!-- Category 3: Mading Organisasi -->
          <div onclick="switchMainTab('proker')" class="p-2.5 rounded-2xl bg-rose-50/60 border border-rose-100/80 hover:bg-rose-100/70 transition flex items-center gap-3 cursor-pointer">
            <div class="w-9 h-9 rounded-xl bg-white border border-rose-200 text-amber-600 flex items-center justify-center text-base shadow-2xs">
              <i class="fa-solid fa-bullhorn"></i>
            </div>
            <div>
              <div class="font-extrabold text-slate-900">Mading Ormawa & UKM</div>
              <div class="text-[10px] text-slate-500 font-medium">Agenda resmi & permohonan ruang</div>
            </div>
          </div>

        </div>
      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- MODUL 1: DATA REAL KULIAH (LIVE MONITOR HARI INI)                         -->
    <!-- ======================================================================= -->
    <div id="section-live" class="flex-1 flex flex-col space-y-6">
      
      <!-- Sub-Header & Filter Live Bar (Pill Styling) -->
      <div class="bg-white rounded-[28px] p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-5">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-50 text-upi-red font-bold text-xs border border-rose-200">
              <span class="w-2 h-2 rounded-full bg-upi-red animate-ping"></span>
              <i class="fa-solid fa-satellite-dish"></i>
              <span>Live Monitor Perkuliahan</span>
            </div>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
              Aktivitas Ruang Kuliah <span class="text-upi-red">Hari Ini</span>
            </h2>
            <p class="text-xs sm:text-sm text-slate-500 max-w-2xl leading-relaxed">
              Memantau aktivitas 31 ruangan perkuliahan detik ini. Kelas yang sedang berjalan menampilkan sisa waktu dan dosen pengampu.
            </p>
          </div>

          <!-- Tombol Simulasi Waktu Pengujian -->
          <div class="flex items-center gap-2 no-print">
            <button onclick="toggleLiveSimulationModal()" class="px-4 py-2 rounded-full bg-rose-50 hover:bg-rose-100 text-upi-red border border-rose-200 text-xs font-bold transition flex items-center gap-1.5 cursor-pointer">
              <i class="fa-solid fa-sliders"></i>
              <span id="live-sim-indicator">Waktu Real-Time WIB</span>
            </button>
          </div>
        </div>

        <!-- Filter Bar: Hari & Gedung -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-4 border-t border-rose-100 items-center">
          
          <!-- Filter Gedung Dropdown Pill -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Gedung Kampus:</label>
            <select id="live-filter-building" onchange="renderLivePerkuliahan()" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Gedung (31 Ruang)</option>
              <option value="Gedung B">Gedung B (Lantai 2 - 5)</option>
              <option value="Gedung E">Gedung E (Lab Komputer)</option>
              <option value="Gedung F">Gedung F (Lab Hardware)</option>
              <option value="Gedung D">Gedung D (Microteaching)</option>
              <option value="Gedung A">Gedung A (Auditorium)</option>
            </select>
          </div>

          <!-- Filter Status Pill -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Status Ruangan:</label>
            <div class="flex items-center gap-1 bg-rose-50/70 p-1 rounded-full border border-rose-200 text-xs">
              <button onclick="setLiveFilterStatus('ALL')" class="live-status-btn flex-1 py-1 rounded-full font-bold bg-white text-upi-red shadow-xs" data-status="ALL">Semua</button>
              <button onclick="setLiveFilterStatus('AVAILABLE')" class="live-status-btn flex-1 py-1 rounded-full font-bold text-slate-600 hover:text-upi-red" data-status="AVAILABLE">Kosong</button>
              <button onclick="setLiveFilterStatus('ONGOING')" class="live-status-btn flex-1 py-1 rounded-full font-bold text-slate-600 hover:text-upi-red" data-status="ONGOING">Kuliah</button>
            </div>
          </div>

          <!-- Search Input Pill -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Cari Ruangan / Matkul:</label>
            <div class="relative">
              <i class="fa-solid fa-search absolute left-3.5 top-2.5 text-slate-400 text-xs"></i>
              <input type="text" id="live-search-input" oninput="renderLivePerkuliahan()" placeholder="Ketik kode ruang, matkul, dosen..."
                class="w-full bg-rose-50/70 border border-rose-200 rounded-full pl-9 pr-4 py-2 text-xs font-medium text-slate-800 placeholder-slate-400 outline-none focus:border-upi-red">
            </div>
          </div>

        </div>

        <!-- Metric Counter Strip -->
        <div class="flex flex-wrap items-center gap-3 pt-2 text-xs font-bold text-slate-600">
          <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-slate-100 text-slate-800">
            Total: <strong id="live-count-total">31</strong> Ruangan
          </span>
          <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 border border-emerald-200">
            <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
            Siap Pakai: <strong id="live-count-avail">24</strong>
          </span>
          <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-rose-50 text-upi-red border border-rose-200">
            <span class="w-2 h-2 rounded-full bg-upi-red"></span>
            Sedang Kuliah: <strong id="live-count-ongoing">7</strong>
          </span>
        </div>

      </div>

      <!-- Live Room Cards Grid -->
      <div id="live-rooms-container" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
        <!-- Rendered by JavaScript -->
      </div>

    </div>

    <!-- ======================================================================= -->
    <!-- MODUL 2: JADWAL KULIAH PRODI (TABEL RESMI MAHASISWA)                      -->
    <!-- ======================================================================= -->
    <div id="section-schedule" class="hidden flex-1 flex flex-col space-y-6">
      
      <!-- Jadwal Header & Prodi Selector -->
      <div class="bg-white rounded-[28px] p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-5">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-50 text-upi-red font-bold text-xs border border-rose-200">
              <i class="fa-solid fa-calendar-days"></i>
              <span>Jadwal Kuliah Mahasiswa</span>
            </div>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
              Jadwal Kuliah <span class="text-upi-red">Program Studi</span>
            </h2>
            <p class="text-xs sm:text-sm text-slate-500 max-w-2xl leading-relaxed">
              Tampilan tabel jadwal resmi perkuliahan UPI Kampus di Cibiru. Pilih program studi dan kelas Anda untuk menyaring jadwal dengan jelas dan terstruktur.
            </p>
          </div>

          <!-- Aksi Mahasiswa: Cetak Dokumen & Salin WA -->
          <div class="flex flex-wrap items-center gap-2 no-print">
            <button onclick="printSchedule()" class="px-4 py-2.5 rounded-full bg-white border-2 border-rose-200 hover:bg-rose-50 text-slate-800 text-xs sm:text-sm font-bold transition shadow-xs cursor-pointer flex items-center gap-2">
              <i class="fa-solid fa-print text-upi-red"></i>
              <span>Cetak / Simpan PDF</span>
            </button>
            <button onclick="copyScheduleSummary()" class="px-4 py-2.5 rounded-full bg-rose-50 hover:bg-rose-100 text-upi-red border border-rose-200 text-xs sm:text-sm font-bold transition cursor-pointer flex items-center gap-2">
              <i class="fa-solid fa-copy"></i>
              <span>Salin Teks ke WA</span>
            </button>
          </div>
        </div>

        <!-- 1. Pilihan Program Studi (Pill Buttons) -->
        <div class="space-y-2 pt-2 no-print">
          <label class="text-xs font-black uppercase tracking-wider text-slate-700 block">
            <i class="fa-solid fa-graduation-cap text-upi-red mr-1"></i> Pilih Program Studi:
          </label>
          <div class="flex flex-wrap items-center gap-2">
            <button onclick="setScheduleProdi('PMM')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-upi-red text-white shadow-xs cursor-pointer" data-prodi="PMM">
              S1 Pendidikan Multimedia (PMM)
            </button>
            <button onclick="setScheduleProdi('RPL')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer" data-prodi="RPL">
              S1 Rekayasa Perangkat Lunak (RPL)
            </button>
            <button onclick="setScheduleProdi('TEKKOM')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer" data-prodi="TEKKOM">
              S1 Teknik Komputer (TEKKOM)
            </button>
            <button onclick="setScheduleProdi('PGSD')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer" data-prodi="PGSD">
              S1 PGSD
            </button>
            <button onclick="setScheduleProdi('PGPAUD')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer" data-prodi="PGPAUD">
              S1 PGPAUD
            </button>
            <button onclick="setScheduleProdi('S2_PGSD')" class="schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer" data-prodi="S2_PGSD">
              S2 PGSD
            </button>
          </div>
        </div>

        <!-- 2. Filter Lanjutan: Kelas, Hari & Pencarian -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-3 border-t border-rose-100 no-print items-center">
          
          <!-- Filter Kelas Dropdown Pill -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Filter Kelas:</label>
            <select id="schedule-class-select" onchange="setScheduleClass(this.value)" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Kelas</option>
            </select>
          </div>

          <!-- Filter Hari Dropdown Pill -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Hari Perkuliahan:</label>
            <select id="schedule-day-select" onchange="setScheduleDay(this.value)" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Hari (Senin - Sabtu)</option>
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>

          <!-- Search Matkul / Dosen -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Pencarian Cepat:</label>
            <div class="relative">
              <i class="fa-solid fa-search absolute left-3.5 top-2.5 text-slate-400 text-xs"></i>
              <input type="text" id="schedule-search-input" oninput="filterScheduleDataset()" placeholder="Cari matkul, dosen, ruang..."
                class="w-full bg-rose-50/70 border border-rose-200 rounded-full pl-9 pr-4 py-2 text-xs font-medium text-slate-800 placeholder-slate-400 outline-none focus:border-upi-red">
            </div>
          </div>

        </div>

      </div>

      <!-- Tampilan Tabel Jadwal Mahasiswa -->
      <div class="bg-white rounded-[28px] border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] overflow-hidden schedule-print-card">
        
        <!-- Header Tabel Banner -->
        <div class="bg-gradient-to-r from-rose-50 to-white p-4 border-b border-rose-100 flex items-center justify-between">
          <div>
            <h3 id="schedule-table-title" class="font-black text-slate-900 text-sm sm:text-base">
              Jadwal Kuliah S1 Pendidikan Multimedia (PMM)
            </h3>
            <p id="schedule-table-subtitle" class="text-xs text-slate-500 font-medium">
              Menampilkan seluruh kelas semester aktif &bull; UPI Cibiru
            </p>
          </div>
          <span id="schedule-badge-count" class="px-3 py-1 rounded-full text-xs font-black bg-rose-100 text-upi-red">
            0 Mata Kuliah
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs sm:text-sm border-collapse">
            <thead class="bg-rose-50/70 text-slate-700 text-[11px] font-black uppercase tracking-wider border-b border-rose-100">
              <tr>
                <th class="py-3 px-3 text-center w-12">No</th>
                <th class="py-3 px-4">Hari & Jam</th>
                <th class="py-3 px-4">Mata Kuliah</th>
                <th class="py-3 px-2 text-center">Kelas</th>
                <th class="py-3 px-2 text-center">SKS</th>
                <th class="py-3 px-4">Dosen Pengampu</th>
                <th class="py-3 px-4">Ruang Kelas</th>
              </tr>
            </thead>
            <tbody id="schedule-tbody" class="divide-y divide-rose-50">
              <!-- Rendered by JS -->
            </tbody>
          </table>
        </div>

      </div>

    </div>

    <!-- ======================================================================= -->
    <!-- MODUL 3: CARI RUANG KELAS (PENCARIAN RUANG KOSONG & PEMINJAMAN)          -->
    <!-- ======================================================================= -->
    <div id="section-classes" class="hidden flex-1 flex flex-col space-y-6">
      
      <!-- Filter Bar Pencarian Ruang Kelas (Pill Styling) -->
      <div class="bg-white rounded-[28px] p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-5">
        <div class="space-y-1">
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-50 text-upi-red font-bold text-xs border border-rose-200">
            <i class="fa-solid fa-door-open"></i>
            <span>Pencari Ruang Kelas & Laboratorium</span>
          </div>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
            Cari Ruang Kelas <span class="text-upi-red">Kosong & Siap Pakai</span>
          </h2>
          <p class="text-xs sm:text-sm text-slate-500 max-w-2xl leading-relaxed">
            Temukan ruang kelas atau laboratorium kosong untuk kegiatan belajar mandiri, kerja kelompok, atau kegiatan resmi mahasiswa.
          </p>
        </div>

        <!-- Filter Controls -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-3 border-t border-rose-100">
          
          <!-- Hari -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Hari:</label>
            <select id="cari-day-filter" onchange="applyCariKelasFilter()" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="TODAY">Hari Ini (Sesuai Jam Real)</option>
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>

          <!-- Gedung -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Gedung Kampus:</label>
            <select id="cari-building-filter" onchange="applyCariKelasFilter()" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Gedung (31 Ruang)</option>
              <option value="Gedung B">Gedung B (Lantai 2 - 5)</option>
              <option value="Gedung E">Gedung E (Lab Komputer)</option>
              <option value="Gedung F">Gedung F (Lab Hardware)</option>
              <option value="Gedung D">Gedung D (Microteaching)</option>
              <option value="Gedung A">Gedung A (Auditorium)</option>
            </select>
          </div>

          <!-- Kapasitas Minimum -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Kapasitas Kursi:</label>
            <select id="cari-capacity-filter" onchange="applyCariKelasFilter()" class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="0">Semua Kapasitas</option>
              <option value="35">Minimal 35 Kursi</option>
              <option value="40">Minimal 40 Kursi</option>
              <option value="50">Minimal 50 Kursi</option>
              <option value="100">Auditorium (>100 Kursi)</option>
            </select>
          </div>

          <!-- Pencarian Nama Ruangan -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Cari Ruangan:</label>
            <div class="relative">
              <i class="fa-solid fa-search absolute left-3.5 top-2.5 text-slate-400 text-xs"></i>
              <input type="text" id="cari-search-input" oninput="applyCariKelasFilter()" placeholder="Nama/kode ruang (misal B3.001)..."
                class="w-full bg-rose-50/70 border border-rose-200 rounded-full pl-9 pr-4 py-2 text-xs font-medium text-slate-800 placeholder-slate-400 outline-none focus:border-upi-red">
            </div>
          </div>

        </div>

        <div class="flex items-center justify-between text-xs text-slate-500 pt-1">
          <div>
            Menampilkan <strong id="cari-count-result" class="text-upi-red">0</strong> ruangan yang sesuai kriteria pencarian.
          </div>
          <button onclick="resetCariKelasFilter()" class="text-upi-red hover:underline font-bold cursor-pointer">
            <i class="fa-solid fa-rotate-left mr-1"></i> Reset Filter
          </button>
        </div>

      </div>

      <!-- Ruangan Hasil Pencarian Grid -->
      <div id="cari-kelas-container" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
        <!-- Rendered by JS -->
      </div>

    </div>

    <!-- ======================================================================= -->
    <!-- MODUL 4: MADING ORGANISASI (AGENDA ORMAWA & PEMINJAMAN SARPRAS)          -->
    <!-- ======================================================================= -->
    <div id="section-proker" class="hidden flex-1 flex flex-col space-y-6">
      
      <!-- Header Mading & Tombol Pasang Agenda -->
      <div class="bg-white rounded-[28px] p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-50 text-upi-red font-bold text-xs border border-rose-200">
              <i class="fa-solid fa-bullhorn"></i>
              <span>Papan Informasi Organisasi & UKM</span>
            </div>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
              Mading <span class="text-upi-red">Organisasi Mahasiswa</span>
            </h2>
            <p class="text-xs sm:text-sm text-slate-500 max-w-2xl leading-relaxed">
              Papan pengumuman agenda kegiatan organisasi kemahasiswaan (BEM, HIMA, UKM) kampus UPI di Cibiru yang telah terjadwal dan terkoordinasi.
            </p>
          </div>

          <button onclick="openSubmitProkerModal()" class="px-5 py-2.5 rounded-full bg-upi-red hover:bg-rose-800 text-white font-bold text-xs sm:text-sm transition shadow-md flex items-center gap-2 cursor-pointer self-start sm:self-auto">
            <i class="fa-solid fa-plus"></i>
            <span>Pasang Agenda Baru</span>
          </button>
        </div>
      </div>

      <!-- Grid Kartu Mading Organisasi (Bento Style) -->
      <div id="proker-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        <!-- Rendered by JS -->
      </div>

    </div>

  </main>

  <!-- ========================================================================= -->
  <!-- MODALS                                                                    -->
  <!-- ========================================================================= -->

  <!-- Modal 1: Simulasi Jam Perkuliahan -->
  <div id="simulation-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl border border-rose-100 space-y-5">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div class="flex items-center gap-2">
          <div class="w-9 h-9 rounded-full bg-rose-100 text-upi-red flex items-center justify-center font-bold">
            <i class="fa-solid fa-sliders"></i>
          </div>
          <div>
            <h3 class="text-base font-black text-slate-900">Uji Simulasi Jam Perkuliahan</h3>
            <p class="text-xs text-slate-500">Cek status ruangan pada jam dan hari tertentu</p>
          </div>
        </div>
        <button onclick="toggleLiveSimulationModal()" class="text-slate-400 hover:text-slate-600 text-xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="space-y-3">
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Pilih Hari Simulasi:</label>
          <div class="grid grid-cols-3 gap-1.5 text-xs">
            <button onclick="setSimDay('Senin')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Senin</button>
            <button onclick="setSimDay('Selasa')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Selasa</button>
            <button onclick="setSimDay('Rabu')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Rabu</button>
            <button onclick="setSimDay('Kamis')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Kamis</button>
            <button onclick="setSimDay('Jumat')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Jumat</button>
            <button onclick="setSimDay('Sabtu')" class="sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700">Sabtu</button>
          </div>
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Pilih Sesi Jam Kuliah:</label>
          <div class="space-y-1.5 text-xs">
            <button onclick="setSimTime('07:30')" class="sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between">
              <span>Sesi Pagi 1 (07:00 - 08:40)</span>
              <span class="font-mono font-bold text-upi-red">07:30 WIB</span>
            </button>
            <button onclick="setSimTime('08:45')" class="sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between">
              <span>Sesi Pagi 2 (08:40 - 10:20)</span>
              <span class="font-mono font-bold text-upi-red">08:45 WIB</span>
            </button>
            <button onclick="setSimTime('10:30')" class="sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between">
              <span>Sesi Menjelang Siang (10:20 - 12:00)</span>
              <span class="font-mono font-bold text-upi-red">10:30 WIB</span>
            </button>
            <button onclick="setSimTime('13:30')" class="sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between">
              <span>Sesi Siang (13:00 - 15:30)</span>
              <span class="font-mono font-bold text-upi-red">13:30 WIB</span>
            </button>
            <button onclick="setSimTime('15:45')" class="sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between">
              <span>Sesi Sore (15:30 - 17:10)</span>
              <span class="font-mono font-bold text-upi-red">15:45 WIB</span>
            </button>
          </div>
        </div>
      </div>

      <div class="pt-3 border-t border-rose-100 flex items-center justify-between">
        <button onclick="resetSimulationToRealTime()" class="text-xs text-rose-700 hover:underline font-bold">
          <i class="fa-solid fa-rotate-left mr-1"></i> Kembali ke Waktu Nyata
        </button>
        <button onclick="applySimulationTime()" class="px-5 py-2 rounded-full bg-upi-red hover:bg-rose-800 text-white font-bold text-xs transition">
          Terapkan
        </button>
      </div>
    </div>
  </div>

  <!-- Modal 2: Formulir Peminjaman Ruang Mahasiswa (Tersedia di Fitur Cari Ruang) -->
  <div id="booking-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-rose-100 space-y-4">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div>
          <h3 class="text-base font-black text-slate-900">Formulir Peminjaman Ruang</h3>
          <p id="booking-modal-room-subtitle" class="text-xs text-slate-500 font-medium">Ruang B5.000</p>
        </div>
        <button onclick="closeBookingModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <form id="booking-form" onsubmit="submitBooking(event)" class="space-y-3.5 text-xs sm:text-sm">
        <input type="hidden" id="booking-room-id" value="">
        
        <div>
          <label class="block font-bold text-slate-700 mb-1">Nama Mahasiswa / Kelompok / Ormawa:</label>
          <input type="text" id="booking-name" required placeholder="Contoh: Kelompok Tugas Akhir Multimedia" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
        </div>

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">NIM Penanggung Jawab:</label>
            <input type="text" id="booking-nim" required placeholder="Contoh: 2301234" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">No. WhatsApp:</label>
            <input type="text" id="booking-wa" required placeholder="Contoh: 08123456789" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
        </div>

        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="booking-day" class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jam Mulai:</label>
            <input type="time" id="booking-start" required value="13:00" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jam Selesai:</label>
            <input type="time" id="booking-end" required value="15:30" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-700 mb-1">Keperluan Penggunaan Ruang:</label>
          <textarea id="booking-purpose" required rows="2" placeholder="Jelaskan keperluan belajar mandiri / kegiatan ormawa..." class="w-full px-3.5 py-2 rounded-2xl border border-rose-200 outline-none focus:border-upi-red"></textarea>
        </div>

        <div class="flex items-center justify-end gap-2 pt-2 border-t border-rose-100">
          <button type="button" onclick="closeBookingModal()" class="px-4 py-2 font-bold text-slate-600 hover:bg-slate-100 rounded-full transition">Batal</button>
          <button type="submit" class="px-5 py-2 bg-upi-red hover:bg-rose-800 text-white font-bold rounded-full transition shadow-md">Kirim Permohonan</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Modal 3: Formulir Pasang Agenda Mading Ormawa -->
  <div id="submit-proker-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-rose-100 space-y-4">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-full bg-rose-100 text-upi-red flex items-center justify-center font-bold">
            <i class="fa-solid fa-bullhorn text-xs"></i>
          </div>
          <h3 class="text-base font-black text-slate-900">Pasang Agenda Mading Organisasi</h3>
        </div>
        <button onclick="closeSubmitProkerModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <form id="proker-form" onsubmit="submitProker(event)" class="space-y-3 text-xs sm:text-sm">
        <div>
          <label class="block font-bold text-slate-700 mb-1">Nama Agenda / Kegiatan:</label>
          <input type="text" id="proker-title" required placeholder="Contoh: Rapat Kerja BEM Cibiru 2026" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
        </div>

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Organisasi / UKM:</label>
            <input type="text" id="proker-org" required placeholder="Contoh: BEM / HIMA PMM" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Ruangan:</label>
            <select id="proker-room" class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="A3.011 (Auditorium)">A3.011 (Auditorium)</option>
              <option value="B5.000">Ruang B5.000</option>
              <option value="B5.001">Ruang B5.001</option>
              <option value="E1.004">Lab Multimedia E1.004</option>
              <option value="E2.001">Lab Komputer E2.001</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="proker-day" class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Mulai:</label>
            <input type="time" id="proker-start" required value="09:00" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Selesai:</label>
            <input type="time" id="proker-end" required value="12:00" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
        </div>

        <div class="flex items-center justify-end gap-2 pt-2 border-t border-rose-100">
          <button type="button" onclick="closeSubmitProkerModal()" class="px-4 py-2 font-bold text-slate-600 hover:bg-slate-100 rounded-full transition">Batal</button>
          <button type="submit" class="px-5 py-2 bg-upi-red hover:bg-rose-800 text-white font-bold rounded-full transition shadow-md">Pasang di Mading</button>
        </div>
      </form>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- FOOTER MAHASISWA                                                          -->
  <!-- ========================================================================= -->
  <footer class="bg-white border-t border-rose-100 py-8 px-4 sm:px-6 mt-auto no-print">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-6">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-full bg-rose-50 border border-rose-200 p-1 flex items-center justify-center overflow-hidden">
          <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-full w-full object-contain rounded-full">
        </div>
        <div>
          <div class="font-black text-slate-900 text-sm">KelasKita &bull; Portal Mahasiswa</div>
          <div class="text-xs text-slate-500">Universitas Pendidikan Indonesia Kampus di Cibiru &copy; 2026.</div>
        </div>
      </div>
      <div class="text-xs text-slate-500 text-center md:text-right space-y-0.5">
        <div>Jl. Raya Cibiru No. 15, Bandung &bull; Sarana Prasarana & Akademik</div>
        <a href="operator.html" class="inline-block text-upi-red font-bold hover:underline mt-1">Masuk sebagai Operator Akademik &rarr;</a>
      </div>
    </div>
  </footer>

  <!-- ========================================================================= -->
  <!-- SCRIPT LOGIKA KELASKITA MAHASISWA                                         -->
  <!-- ========================================================================= -->
  <script>
    // Data Master
    const CIBIRU_SCHEDULES_MASTER = __SCHEDULES_PLACEHOLDER__;
    const INITIAL_ROOMS = __ROOMS_PLACEHOLDER__;

    // State Variables
    let currentMainTab = 'live';
    let scheduleSelectedProdi = 'PMM';
    let scheduleSelectedClass = 'ALL';
    let scheduleSelectedDay = 'ALL';
    let liveFilterStatus = 'ALL';

    // Carousel state
    let currentHeroSlide = 1;
    let heroTimer = null;

    // Simulation state
    let simulationActive = false;
    let simDaySelected = 'Senin';
    let simTimeSelected = '08:45';

    // Local storage overrides & announcement
    let cancelledClasses = JSON.parse(localStorage.getItem('kelaskita_cancelled') || '[]');
    let bookings = JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');

    const DEFAULT_PROKER = [
      { id: 'PRK-1', title: 'Workshop UI/UX Figma & Tailwind', org: 'HIMA Pendidikan Multimedia', room: 'Lab Multimedia E1.004', day: 'Sabtu', start: '09:00', end: '12:00', status: 'APPROVED' },
      { id: 'PRK-2', title: 'Seminar Nasional AI & Rekayasa Perangkat Lunak', org: 'BEM UPI Kampus di Cibiru', room: 'A3.011 (Auditorium)', day: 'Jumat', start: '13:30', end: '16:30', status: 'APPROVED' },
      { id: 'PRK-3', title: 'Latihan Rutin Karawitan & Tari', org: 'UKM Seni Sunda Cibiru', room: 'Ruang B5.000', day: 'Kamis', start: '15:45', end: '17:30', status: 'APPROVED' }
    ];
    let prokerList = JSON.parse(localStorage.getItem('kelaskita_proker') || JSON.stringify(DEFAULT_PROKER));

    // =========================================================================
    // HERO CAROUSEL CONTROLLER
    // =========================================================================
    function setHeroSlide(slideNum) {
      currentHeroSlide = slideNum;
      for (let i = 1; i <= 3; i++) {
        const slide = document.getElementById(`hero-slide-${i}`);
        const dot = document.getElementById(`hero-dot-${i}`);
        if (slide && dot) {
          if (i === slideNum) {
            slide.classList.remove('hidden');
            dot.className = 'w-8 h-2 rounded-full bg-white transition cursor-pointer';
          } else {
            slide.classList.add('hidden');
            dot.className = 'w-2.5 h-2 rounded-full bg-white/40 hover:bg-white/70 transition cursor-pointer';
          }
        }
      }
    }

    function nextHeroSlide() {
      let next = currentHeroSlide + 1;
      if (next > 3) next = 1;
      setHeroSlide(next);
    }

    function prevHeroSlide() {
      let prev = currentHeroSlide - 1;
      if (prev < 1) prev = 3;
      setHeroSlide(prev);
    }

    function startHeroTimer() {
      if (heroTimer) clearInterval(heroTimer);
      heroTimer = setInterval(nextHeroSlide, 6000);
    }

    // =========================================================================
    // QUICK FILTER ACTION (BENTO CHIPS CONTROLLER)
    // =========================================================================
    function quickFilterAction(action) {
      if (action === 'ONGOING') {
        switchMainTab('live');
        setLiveFilterStatus('ONGOING');
      } else if (action === 'AVAILABLE') {
        switchMainTab('live');
        setLiveFilterStatus('AVAILABLE');
      } else if (action === 'GEDUNG_E') {
        switchMainTab('live');
        const bldSelect = document.getElementById('live-filter-building');
        if (bldSelect) bldSelect.value = 'Gedung E';
        renderLivePerkuliahan();
      } else if (action === 'PRODI_PMM') {
        switchMainTab('schedule');
        setScheduleProdi('PMM');
      } else if (action === 'PRODI_RPL') {
        switchMainTab('schedule');
        setScheduleProdi('RPL');
      }
    }

    // =========================================================================
    // BROADCAST PENGUMUMAN DARI OPERATOR
    // =========================================================================
    function checkOperatorAnnouncement() {
      try {
        const raw = localStorage.getItem('kelaskita_announcement');
        const banner = document.getElementById('operator-announcement-banner');
        if (raw && banner) {
          const data = JSON.parse(raw);
          if (data.active && data.message) {
            banner.classList.remove('hidden');
            document.getElementById('announcement-text').textContent = data.message;
            const timeEl = document.getElementById('announcement-time');
            if (timeEl) timeEl.textContent = data.time || '';
          } else {
            banner.classList.add('hidden');
          }
        }
      } catch (e) {}
    }

    // =========================================================================
    // HELPER WAKTU & KONVERSI
    // =========================================================================
    function timeToMinutes(t) {
      if (!t) return 0;
      const parts = t.split(':');
      return parseInt(parts[0], 10) * 60 + parseInt(parts[1], 10);
    }

    function getEffectiveTimeAndDay() {
      if (simulationActive) {
        return {
          day: simDaySelected,
          timeStr: simTimeSelected,
          timeMin: timeToMinutes(simTimeSelected)
        };
      }
      const now = new Date();
      const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
      let d = days[now.getDay()];
      if (d === 'Minggu') d = 'Senin'; // fallback
      const currentH = String(now.getHours()).padStart(2, '0');
      const currentM = String(now.getMinutes()).padStart(2, '0');
      return {
        day: d,
        timeStr: `${currentH}:${currentM}`,
        timeMin: now.getHours() * 60 + now.getMinutes()
      };
    }

    function updateClockDisplay() {
      const now = new Date();
      const timeStr = now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' WIB';
      const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
      const months = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
      const dateStr = `${days[now.getDay()]}, ${now.getDate()} ${months[now.getMonth()]} ${now.getFullYear()}`;

      const topDate = document.getElementById('topbar-live-date');
      const heroClock = document.getElementById('hero-clock');
      const heroDate = document.getElementById('hero-date');

      if (topDate) topDate.textContent = dateStr;
      if (heroClock) heroClock.textContent = timeStr;
      if (heroDate) heroDate.textContent = dateStr;
    }
    setInterval(updateClockDisplay, 1000);

    // =========================================================================
    // AKSESIBILITAS FONT & MODE KONTRAS
    // =========================================================================
    function setAppFontSize(size) {
      document.body.classList.remove('font-size-normal', 'font-size-large', 'font-size-xlarge');
      document.body.classList.add(`font-size-${size}`);
      document.getElementById('btn-font-normal').className = (size === 'normal') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200';
      document.getElementById('btn-font-large').className = (size === 'large') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200 text-sm' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 text-sm';
      document.getElementById('btn-font-xlarge').className = (size === 'xlarge') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200 text-base' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 text-base';
    }

    function toggleHighContrast() {
      document.body.classList.toggle('high-contrast');
    }

    // =========================================================================
    // MAIN TAB CONTROLLER
    // =========================================================================
    function switchMainTab(tabId) {
      currentMainTab = tabId;
      const tabs = ['live', 'schedule', 'classes', 'proker'];
      tabs.forEach(t => {
        const btn = document.getElementById(`nav-btn-${t}`);
        const sec = document.getElementById(`section-${t}`);
        if (btn && sec) {
          if (t === tabId) {
            btn.className = 'tab-active px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer shadow-md';
            sec.classList.remove('hidden');
          } else {
            btn.className = 'text-slate-600 hover:text-upi-red px-4 py-2 rounded-full transition flex items-center gap-2 cursor-pointer';
            sec.classList.add('hidden');
          }
        }
      });

      if (tabId === 'live') renderLivePerkuliahan();
      if (tabId === 'schedule') renderScheduleProdi();
      if (tabId === 'classes') applyCariKelasFilter();
      if (tabId === 'proker') renderProker();
    }

    // =========================================================================
    // MODUL 1: DATA REAL KULIAH LOGIC
    // =========================================================================
    function setLiveFilterStatus(status) {
      liveFilterStatus = status;
      document.querySelectorAll('.live-status-btn').forEach(btn => {
        if (btn.dataset.status === status) {
          btn.className = 'live-status-btn flex-1 py-1 rounded-full font-bold bg-white text-upi-red shadow-xs';
        } else {
          btn.className = 'live-status-btn flex-1 py-1 rounded-full font-bold text-slate-600 hover:text-upi-red';
        }
      });
      renderLivePerkuliahan();
    }

    function renderLivePerkuliahan() {
      const eff = getEffectiveTimeAndDay();
      const currentDay = eff.day;
      const currentMin = eff.timeMin;

      const buildingFilter = document.getElementById('live-filter-building') ? document.getElementById('live-filter-building').value : 'ALL';
      const searchVal = (document.getElementById('live-search-input') ? document.getElementById('live-search-input').value : '').toLowerCase().trim();

      const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.day === currentDay);
      const operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

      let countAvailable = 0;
      let countOngoing = 0;
      const roomCards = [];

      INITIAL_ROOMS.forEach(room => {
        if (buildingFilter !== 'ALL' && room.building !== buildingFilter) return;

        const roomScheds = daySchedules.filter(s => s.roomId === room.id);
        let activeClass = null;

        for (const sch of roomScheds) {
          const sMin = timeToMinutes(sch.start);
          const eMin = timeToMinutes(sch.end);
          const cancelKey = `${sch.id}_${currentDay}`;
          const isCancelled = cancelledClasses.includes(cancelKey) || (operatorOverrides[sch.id] && operatorOverrides[sch.id].status === 'ONLINE');

          if (!isCancelled && currentMin >= sMin && currentMin < eMin) {
            activeClass = { ...sch, sMin, eMin };
            break;
          }
        }

        let roomStatus = 'AVAILABLE';
        if (activeClass) {
          roomStatus = 'ONGOING';
          countOngoing++;
        } else {
          countAvailable++;
        }

        if (liveFilterStatus === 'AVAILABLE' && roomStatus !== 'AVAILABLE') return;
        if (liveFilterStatus === 'ONGOING' && roomStatus !== 'ONGOING') return;

        if (searchVal) {
          const matchRoom = room.name.toLowerCase().includes(searchVal) || room.id.toLowerCase().includes(searchVal);
          const matchCourse = activeClass && activeClass.course.toLowerCase().includes(searchVal);
          const matchLecturer = activeClass && activeClass.lecturer.toLowerCase().includes(searchVal);
          if (!matchRoom && !matchCourse && !matchLecturer) return;
        }

        roomCards.push({ room, roomStatus, activeClass, currentDay, currentMin });
      });

      // Update counters
      const totalEl = document.getElementById('live-count-total');
      const availEl = document.getElementById('live-count-avail');
      const ongoingEl = document.getElementById('live-count-ongoing');
      const bentoAvail = document.getElementById('bento-count-avail');
      const bentoOngoing = document.getElementById('bento-count-ongoing');

      if (totalEl) totalEl.textContent = INITIAL_ROOMS.length;
      if (availEl) availEl.textContent = countAvailable;
      if (ongoingEl) ongoingEl.textContent = countOngoing;
      if (bentoAvail) bentoAvail.textContent = countAvailable;
      if (bentoOngoing) bentoOngoing.textContent = countOngoing;

      // Render cards
      const container = document.getElementById('live-rooms-container');
      if (!container) return;

      if (roomCards.length === 0) {
        container.innerHTML = `
          <div class="col-span-full bg-white rounded-3xl p-10 text-center border border-rose-100 shadow-sm space-y-3">
            <div class="w-16 h-16 rounded-full bg-rose-50 text-upi-red flex items-center justify-center text-2xl mx-auto">
              <i class="fa-solid fa-door-closed"></i>
            </div>
            <h3 class="font-black text-slate-800 text-lg">Tidak Ada Ruangan yang Sesuai</h3>
            <p class="text-xs text-slate-500">Coba ubah filter gedung, status, atau kata kunci pencarian Anda.</p>
          </div>
        `;
        return;
      }

      let html = '';
      roomCards.forEach(({ room, roomStatus, activeClass }) => {
        let statusBadge = '';
        let contentHtml = '';

        if (roomStatus === 'ONGOING') {
          const totalDur = activeClass.eMin - activeClass.sMin;
          const passed = currentMin - activeClass.sMin;
          const pct = Math.min(100, Math.max(5, Math.round((passed / totalDur) * 100)));
          const remain = activeClass.eMin - currentMin;

          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-rose-50 text-upi-red border border-rose-200">
              <span class="w-2 h-2 rounded-full bg-upi-red animate-ping"></span>
              SEDANG KULIAH
            </span>
          `;

          contentHtml = `
            <div class="mt-3 p-3.5 bg-rose-50/50 rounded-2xl border border-rose-100 space-y-2">
              <div class="flex items-center justify-between text-xs">
                <span class="px-2 py-0.5 rounded-full bg-rose-200 text-rose-900 font-bold">${activeClass.prodiKey} - Kelas ${activeClass.classCode || activeClass.classGroup}</span>
                <span class="text-upi-red font-bold font-mono"><i class="fa-regular fa-clock mr-1"></i>Sisa ${remain} mnt</span>
              </div>
              <div class="font-black text-slate-900 text-sm leading-snug line-clamp-2">
                ${activeClass.course}
              </div>
              <div class="text-xs text-slate-600 flex items-center gap-1.5 truncate">
                <i class="fa-solid fa-chalkboard-user text-slate-400 text-[10px]"></i>
                <span class="truncate">${activeClass.lecturer}</span>
              </div>
              <div class="w-full bg-rose-200/70 h-1.5 rounded-full overflow-hidden mt-1.5">
                <div class="bg-upi-red h-full rounded-full transition-all duration-300" style="width: ${pct}%"></div>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500 font-mono pt-1">
                <span>${activeClass.start} - ${activeClass.end}</span>
                <span class="font-bold text-rose-800">${activeClass.sks} SKS</span>
              </div>
            </div>
          `;
        } else {
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-emerald-50 text-emerald-800 border border-emerald-200">
              <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
              SIAP PAKAI
            </span>
          `;

          contentHtml = `
            <div class="mt-3 p-4 bg-emerald-50/40 rounded-2xl border border-emerald-100 text-xs text-emerald-800 flex items-center gap-2.5">
              <i class="fa-solid fa-circle-check text-emerald-600 text-base"></i>
              <span>Ruangan bersih, fasilitas AC & proyektor siap digunakan.</span>
            </div>
          `;
        }

        html += `
          <div class="bg-white rounded-[26px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] hover:shadow-[0_8px_30px_rgb(153,0,0,0.08)] transition duration-200 flex flex-col justify-between">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div>
                  <h3 class="font-black text-slate-900 text-base leading-tight">${room.name}</h3>
                  <div class="text-xs text-slate-500 font-medium">${room.building} &bull; ${room.floor}</div>
                </div>
                ${statusBadge}
              </div>

              ${contentHtml}

              <div class="mt-3 pt-3 border-t border-rose-50 flex flex-wrap items-center gap-1.5 text-[11px] font-semibold text-slate-500">
                <span class="bg-rose-50 px-2 py-0.5 rounded-full"><i class="fa-solid fa-users text-slate-400 mr-1"></i>${room.capacity} Kursi</span>
                ${room.facilities.slice(0, 3).map(f => `<span class="bg-rose-50 px-2 py-0.5 rounded-full">${f}</span>`).join('')}
              </div>
            </div>

            <!-- Tombol Navigasi ke Cari Ruang Kelas (Tanpa Pinjam Ruang di Data Real) -->
            <div class="pt-3">
              <button onclick="jumpToCariKelas('${room.id}', '${currentDay}', '')" class="w-full py-2.5 px-3 text-xs font-bold rounded-full bg-rose-50 hover:bg-rose-100 text-upi-red transition flex items-center justify-center gap-1.5 cursor-pointer shadow-2xs">
                <i class="fa-solid fa-magnifying-glass text-xs"></i>
                <span>Cek Jadwal Lengkap di Cari Ruang</span>
              </button>
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    // =========================================================================
    // MODUL 2: JADWAL KULIAH PRODI LOGIC
    // =========================================================================
    const PRODI_CLASS_OPTIONS = {
      PMM: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '7A', '7B'],
      RPL: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '7 MDG A', '7 MDG B', '7 RDIB A', '7 RDIB B'],
      TEKKOM: ['ALL', '1A', '1B', '3A', '3B', '5A', '5B', '7 ESD', '7 IDD', '7 NSD', 'MBKM'],
      PGSD: ['ALL', '1A', '1B', '1C', '1D', '1E', '1F', '3A', '3B', '3C', '3D', '3E', '3F', '5A', '5B', '5C', '5D', '5E', '5F', '7A', '7B', '7C', '7D', '7E', '7F'],
      PGPAUD: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '5C', '7A', 'RPL'],
      S2_PGSD: ['ALL', '1A', '1B', '3A', '3B', 'MK', 'MT']
    };

    function setScheduleProdi(prodiKey) {
      scheduleSelectedProdi = prodiKey;
      scheduleSelectedClass = 'ALL';

      document.querySelectorAll('.schedule-prodi-btn').forEach(btn => {
        if (btn.dataset.prodi === prodiKey) {
          btn.className = 'schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-upi-red text-white shadow-xs cursor-pointer';
        } else {
          btn.className = 'schedule-prodi-btn px-4 py-2 rounded-full text-xs sm:text-sm font-bold transition bg-rose-50 text-slate-700 border border-rose-200 hover:bg-rose-100 cursor-pointer';
        }
      });

      // Update class select
      const classSelect = document.getElementById('schedule-class-select');
      if (classSelect) {
        classSelect.innerHTML = '';
        const opts = PRODI_CLASS_OPTIONS[prodiKey] || ['ALL'];
        opts.forEach(c => {
          const opt = document.createElement('option');
          opt.value = c;
          opt.textContent = (c === 'ALL') ? 'Semua Kelas' : `Kelas ${c}`;
          classSelect.appendChild(opt);
        });
      }

      filterScheduleDataset();
    }

    function setScheduleClass(c) {
      scheduleSelectedClass = c;
      filterScheduleDataset();
    }

    function setScheduleDay(d) {
      scheduleSelectedDay = d;
      filterScheduleDataset();
    }

    function filterScheduleDataset() {
      renderScheduleProdi();
    }

    function renderScheduleProdi() {
      const searchVal = (document.getElementById('schedule-search-input') ? document.getElementById('schedule-search-input').value : '').toLowerCase().trim();
      const operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

      let list = CIBIRU_SCHEDULES_MASTER.filter(s => s.prodiKey === scheduleSelectedProdi);

      if (scheduleSelectedClass !== 'ALL') {
        list = list.filter(s => (s.classCode === scheduleSelectedClass || s.classGroup === scheduleSelectedClass));
      }

      if (scheduleSelectedDay !== 'ALL') {
        list = list.filter(s => s.day === scheduleSelectedDay);
      }

      if (searchVal) {
        list = list.filter(s => {
          const mCourse = (s.course || '').toLowerCase().includes(searchVal);
          const mLect = (s.lecturer || '').toLowerCase().includes(searchVal);
          const mRoom = (s.roomId || '').toLowerCase().includes(searchVal);
          const mClass = (s.classCode || s.classGroup || '').toLowerCase().includes(searchVal);
          return mCourse || mLect || mRoom || mClass;
        });
      }

      const tbody = document.getElementById('schedule-tbody');
      const badge = document.getElementById('schedule-badge-count');
      const title = document.getElementById('schedule-table-title');

      if (badge) badge.textContent = `${list.length} Mata Kuliah`;
      if (title) title.textContent = `Jadwal Kuliah ${getProdiLongName(scheduleSelectedProdi)}`;

      if (!tbody) return;

      if (list.length === 0) {
        tbody.innerHTML = `<tr><td colspan="7" class="p-8 text-center text-slate-500">Tidak ada jadwal kuliah yang sesuai dengan filter.</td></tr>`;
        return;
      }

      let rows = '';
      list.forEach((item, idx) => {
        const isOnline = operatorOverrides[item.id] && operatorOverrides[item.id].status === 'ONLINE';

        rows += `
          <tr class="hover:bg-rose-50/50 transition">
            <td class="py-3 px-3 text-center text-slate-400 font-mono text-xs">${idx + 1}</td>
            <td class="py-3 px-4 whitespace-nowrap">
              <div class="font-bold text-slate-900">${item.day}</div>
              <div class="text-xs text-upi-red font-mono font-bold">${item.start} - ${item.end}</div>
            </td>
            <td class="py-3 px-4">
              <div class="font-black text-slate-900">${item.course}</div>
              <div class="text-[11px] text-slate-500 font-mono">${item.courseCode || 'KODE-MK'} &bull; ${item.type || 'Teori'}</div>
            </td>
            <td class="py-3 px-2 text-center font-bold text-slate-800">${item.classCode || item.classGroup}</td>
            <td class="py-3 px-2 text-center font-bold text-upi-red">${item.sks}</td>
            <td class="py-3 px-4 text-xs text-slate-700">${item.lecturer}</td>
            <td class="py-3 px-4 whitespace-nowrap">
              <span class="font-bold font-mono text-slate-900">${item.roomId}</span>
              <span class="block text-[10px] text-slate-500">${item.location}</span>
              ${isOnline ? '<span class="inline-block mt-1 px-2 py-0.5 rounded-full bg-amber-100 text-amber-800 text-[10px] font-bold">DARING</span>' : ''}
            </td>
          </tr>
        `;
      });

      tbody.innerHTML = rows;
    }

    function getProdiLongName(key) {
      const map = {
        PMM: 'S1 Pendidikan Multimedia (PMM)',
        RPL: 'S1 Rekayasa Perangkat Lunak (RPL)',
        TEKKOM: 'S1 Teknik Komputer (TEKKOM)',
        PGSD: 'S1 Pendidikan Guru SD (PGSD)',
        PGPAUD: 'S1 Pendidikan Guru PAUD (PGPAUD)',
        S2_PGSD: 'S2 Pendidikan Guru SD'
      };
      return map[key] || key;
    }

    function printSchedule() {
      window.print();
    }

    function copyScheduleSummary() {
      const prodiName = getProdiLongName(scheduleSelectedProdi);
      const text = `*Jadwal Kuliah UPI Cibiru - ${prodiName}*\nKelas: ${scheduleSelectedClass}\nHari: ${scheduleSelectedDay}\n\nLihat selengkapnya di web KelasKita UPI Cibiru: http://localhost:8000/index.html`;
      navigator.clipboard.writeText(text).then(() => {
        alert('Ringkasan jadwal berhasil disalin! Siap dibagikan ke WhatsApp.');
      });
    }

    // =========================================================================
    // MODUL 3: CARI RUANG KELAS LOGIC
    // =========================================================================
    function jumpToCariKelas(roomId, day, time) {
      switchMainTab('classes');
      if (day && day !== 'TODAY') {
        const daySelect = document.getElementById('cari-day-filter');
        if (daySelect) daySelect.value = day;
      }
      const searchBox = document.getElementById('cari-search-input');
      if (searchBox && roomId) {
        searchBox.value = roomId;
      }
      applyCariKelasFilter();
    }

    function resetCariKelasFilter() {
      document.getElementById('cari-day-filter').value = 'TODAY';
      document.getElementById('cari-building-filter').value = 'ALL';
      document.getElementById('cari-capacity-filter').value = '0';
      document.getElementById('cari-search-input').value = '';
      applyCariKelasFilter();
    }

    function applyCariKelasFilter() {
      const daySelect = document.getElementById('cari-day-filter');
      const bldSelect = document.getElementById('cari-building-filter');
      const capSelect = document.getElementById('cari-capacity-filter');
      const searchBox = document.getElementById('cari-search-input');

      const dayVal = daySelect ? daySelect.value : 'TODAY';
      const bldVal = bldSelect ? bldSelect.value : 'ALL';
      const capVal = capSelect ? parseInt(capSelect.value, 10) : 0;
      const searchVal = (searchBox ? searchBox.value : '').toLowerCase().trim();

      const eff = getEffectiveTimeAndDay();
      const targetDay = (dayVal === 'TODAY') ? eff.day : dayVal;
      const currentMin = eff.timeMin;

      const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.day === targetDay);
      const operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

      const results = [];

      INITIAL_ROOMS.forEach(room => {
        if (bldVal !== 'ALL' && room.building !== bldVal) return;
        if (capVal > 0 && room.capacity < capVal) return;
        if (searchVal) {
          const matchName = room.name.toLowerCase().includes(searchVal);
          const matchId = room.id.toLowerCase().includes(searchVal);
          if (!matchName && !matchId) return;
        }

        const roomScheds = daySchedules.filter(s => s.roomId === room.id);
        let isOccupiedNow = false;
        let ongoingCourse = null;

        for (const sch of roomScheds) {
          const sMin = timeToMinutes(sch.start);
          const eMin = timeToMinutes(sch.end);
          const isOver = operatorOverrides[sch.id] && operatorOverrides[sch.id].status === 'ONLINE';

          if (!isOver && currentMin >= sMin && currentMin < eMin) {
            isOccupiedNow = true;
            ongoingCourse = sch;
            break;
          }
        }

        results.push({ room, isOccupiedNow, ongoingCourse, roomScheds, targetDay });
      });

      const countEl = document.getElementById('cari-count-result');
      if (countEl) countEl.textContent = results.length;

      const container = document.getElementById('cari-kelas-container');
      if (!container) return;

      if (results.length === 0) {
        container.innerHTML = `
          <div class="col-span-full bg-white rounded-3xl p-10 text-center border border-rose-100 shadow-sm space-y-3">
            <div class="w-16 h-16 rounded-full bg-rose-50 text-upi-red flex items-center justify-center text-2xl mx-auto">
              <i class="fa-solid fa-magnifying-glass"></i>
            </div>
            <h3 class="font-black text-slate-800 text-lg">Ruangan Tidak Ditemukan</h3>
            <p class="text-xs text-slate-500">Sesuaikan kapasitas atau pilih gedung lain.</p>
          </div>
        `;
        return;
      }

      let html = '';
      results.forEach(({ room, isOccupiedNow, ongoingCourse, roomScheds, targetDay }) => {
        let statusBadge = isOccupiedNow
          ? `<span class="px-3 py-1 rounded-full text-xs font-black bg-rose-50 text-upi-red border border-rose-200">TERPAKAI</span>`
          : `<span class="px-3 py-1 rounded-full text-xs font-black bg-emerald-50 text-emerald-800 border border-emerald-200">KOSONG</span>`;

        let schedSummary = '';
        if (roomScheds.length === 0) {
          schedSummary = `<div class="text-[11px] text-emerald-700 italic">Tidak ada jadwal kuliah sepanjang hari ${targetDay}.</div>`;
        } else {
          schedSummary = `
            <div class="text-[11px] text-slate-500 font-bold mb-1">Agenda Hari ${targetDay} (${roomScheds.length} kelas):</div>
            <div class="space-y-1 max-h-24 overflow-y-auto pr-1">
              ${roomScheds.map(s => `
                <div class="text-[11px] flex items-center justify-between bg-rose-50/50 p-1.5 rounded-lg border border-rose-100">
                  <span class="font-mono font-bold text-slate-800">${s.start}-${s.end}</span>
                  <span class="truncate ml-2 text-slate-600 font-medium">${s.course}</span>
                </div>
              `).join('')}
            </div>
          `;
        }

        html += `
          <div class="bg-white rounded-[26px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] flex flex-col justify-between space-y-4">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div>
                  <h3 class="font-black text-slate-900 text-base leading-tight">${room.name}</h3>
                  <div class="text-xs text-slate-500 font-medium">${room.building} &bull; ${room.floor}</div>
                </div>
                ${statusBadge}
              </div>

              <div class="mt-3 flex items-center gap-2 text-xs font-bold text-slate-600">
                <span class="bg-rose-50 px-2.5 py-1 rounded-full"><i class="fa-solid fa-users text-slate-400 mr-1"></i>${room.capacity} Kursi</span>
                <span class="bg-rose-50 px-2.5 py-1 rounded-full">${room.facilities[0] || 'AC'}</span>
              </div>

              <div class="mt-3 pt-3 border-t border-rose-50">
                ${schedSummary}
              </div>
            </div>

            <!-- Tombol Pinjam Ruangan Resmi di Fitur Cari Ruang -->
            <div class="pt-2">
              <button onclick="openBookingModalForRoom('${room.id}', '${room.name}', '${room.building} ${room.floor}')" class="w-full py-2.5 rounded-full bg-upi-red hover:bg-rose-800 text-white font-bold text-xs transition shadow-xs flex items-center justify-center gap-1.5 cursor-pointer">
                <i class="fa-solid fa-calendar-plus"></i>
                <span>Pinjam Ruang Ini</span>
              </button>
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    function openBookingModalForRoom(roomId, roomName, roomLoc) {
      document.getElementById('booking-room-id').value = roomId;
      document.getElementById('booking-modal-room-subtitle').textContent = `${roomName} (${roomLoc})`;
      const modal = document.getElementById('booking-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeBookingModal() {
      const modal = document.getElementById('booking-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    function submitBooking(e) {
      e.preventDefault();
      const roomId = document.getElementById('booking-room-id').value;
      const name = document.getElementById('booking-name').value;
      const nim = document.getElementById('booking-nim').value;
      const day = document.getElementById('booking-day').value;
      const start = document.getElementById('booking-start').value;
      const end = document.getElementById('booking-end').value;
      const purpose = document.getElementById('booking-purpose').value;

      const newBooking = {
        id: `BK-${Date.now()}`,
        roomId, name, nim, day, start, end, purpose,
        status: 'PENDING',
        submittedAt: new Date().toISOString()
      };

      bookings.push(newBooking);
      localStorage.setItem('kelaskita_bookings', JSON.stringify(bookings));

      alert('Permohonan peminjaman ruang berhasil diajukan! Menunggu persetujuan Operator Akademik.');
      closeBookingModal();
      document.getElementById('booking-form').reset();
    }

    // =========================================================================
    // MODUL 4: MADING ORGANISASI LOGIC
    // =========================================================================
    function renderProker() {
      const container = document.getElementById('proker-container');
      if (!container) return;

      let html = '';
      prokerList.forEach(p => {
        let badgeHtml = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-100 text-amber-800"><i class="fa-solid fa-clock mr-1"></i> MENUNGGU ACC</span>';
        if (p.status === 'APPROVED') {
          badgeHtml = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800"><i class="fa-solid fa-check-circle mr-1"></i> RESMI DISETUJUI</span>';
        } else if (p.status === 'REJECTED') {
          badgeHtml = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-rose-100 text-rose-800"><i class="fa-solid fa-ban mr-1"></i> DITOLAK</span>';
        }

        html += `
          <div class="bg-white rounded-[28px] p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.04)] space-y-3 flex flex-col justify-between">
            <div class="space-y-2">
              <div class="flex items-start justify-between gap-2">
                <span class="px-3 py-1 rounded-full text-xs font-black bg-rose-50 text-upi-red border border-rose-200">${p.org}</span>
                ${badgeHtml}
              </div>
              <h3 class="font-black text-slate-900 text-base leading-snug">${p.title}</h3>
            </div>
            <div class="pt-3 border-t border-rose-50 text-xs font-bold text-slate-600 flex items-center justify-between">
              <span><i class="fa-regular fa-clock text-rose-400 mr-1"></i>${p.day}, ${p.start} - ${p.end}</span>
              <span class="text-upi-red font-mono"><i class="fa-solid fa-location-dot mr-1"></i>${p.room}</span>
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    function openSubmitProkerModal() {
      const modal = document.getElementById('submit-proker-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeSubmitProkerModal() {
      const modal = document.getElementById('submit-proker-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    function submitProker(e) {
      e.preventDefault();
      const title = document.getElementById('proker-title').value;
      const org = document.getElementById('proker-org').value;
      const room = document.getElementById('proker-room').value;
      const day = document.getElementById('proker-day').value;
      const start = document.getElementById('proker-start').value;
      const end = document.getElementById('proker-end').value;

      const newP = {
        id: `PRK-${Date.now()}`,
        title, org, room, day, start, end,
        status: 'APPROVED'
      };

      prokerList.push(newP);
      localStorage.setItem('kelaskita_proker', JSON.stringify(prokerList));

      alert('Agenda berhasil dipasang di mading organisasi!');
      closeSubmitProkerModal();
      document.getElementById('proker-form').reset();
      renderProker();
    }

    // =========================================================================
    // SIMULATION TIME MODAL CONTROLS
    // =========================================================================
    function toggleLiveSimulationModal() {
      const modal = document.getElementById('simulation-modal');
      modal.classList.toggle('hidden');
      modal.classList.toggle('flex');
    }

    function setSimDay(day) {
      simDaySelected = day;
      document.querySelectorAll('.sim-day-btn').forEach(btn => {
        if (btn.textContent.includes(day)) {
          btn.className = 'sim-day-btn py-1.5 rounded-full border border-upi-red font-bold bg-upi-red text-white';
        } else {
          btn.className = 'sim-day-btn py-1.5 rounded-full border border-rose-200 font-bold bg-white text-slate-700';
        }
      });
    }

    function setSimTime(timeStr) {
      simTimeSelected = timeStr;
      document.querySelectorAll('.sim-time-btn').forEach(btn => {
        if (btn.textContent.includes(timeStr)) {
          btn.className = 'sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-upi-red bg-rose-50 font-bold flex items-center justify-between';
        } else {
          btn.className = 'sim-time-btn w-full text-left py-2 px-3 rounded-xl border border-rose-100 hover:bg-rose-50 flex items-center justify-between';
        }
      });
    }

    function applySimulationTime() {
      simulationActive = true;
      document.getElementById('live-sim-indicator').textContent = `Simulasi: ${simDaySelected} ${simTimeSelected} WIB`;
      toggleLiveSimulationModal();
      renderLivePerkuliahan();
    }

    function resetSimulationToRealTime() {
      simulationActive = false;
      document.getElementById('live-sim-indicator').textContent = 'Waktu Real-Time WIB';
      toggleLiveSimulationModal();
      renderLivePerkuliahan();
    }

    // =========================================================================
    // INITIALIZATION ON LOAD
    // =========================================================================
    window.addEventListener('DOMContentLoaded', () => {
      updateClockDisplay();
      checkOperatorAnnouncement();
      startHeroTimer();
      setScheduleProdi('PMM');
      renderLivePerkuliahan();
      applyCariKelasFilter();
    });
  </script>
</body>
</html>
"""

final_html = part1.replace('__ROOMS_PLACEHOLDER__', rooms_json_str).replace('__SCHEDULES_PLACEHOLDER__', schedules_json_str)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print("Generated new index.html with red-themed Bento UI/UX successfully! Bytes:", len(final_html))
