import json
import os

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
    { "id": "E1.004", "name": "Lab Robotika & Jaringan", "building": "Gedung E", "floor": "Lantai 1", "capacity": 35, "facilities": ["AC", "Komputer Core i7", "Kit IoT", "WiFi"] },
    { "id": "E2.001", "name": "Labkom PGSD", "building": "Gedung E", "floor": "Lantai 2", "capacity": 40, "facilities": ["AC", "40 PC All-in-One", "Proyektor", "WiFi"] },
    { "id": "E2.005", "name": "Labkom iMac RPL", "building": "Gedung E", "floor": "Lantai 2", "capacity": 35, "facilities": ["AC", "Apple iMac 24-inch", "Smart Board", "WiFi"] },
    { "id": "E2.006", "name": "Labkom RPL", "building": "Gedung E", "floor": "Lantai 2", "capacity": 45, "facilities": ["AC", "45 PC Core i7", "Proyektor", "WiFi"] },
    { "id": "E3.000", "name": "Ruang E3.000", "building": "Gedung E", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.001", "name": "Ruang E3.001", "building": "Gedung E", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.002", "name": "Ruang E3.002", "building": "Gedung E", "floor": "Lantai 3", "capacity": 40, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "E3.003", "name": "Ruang E3.003", "building": "Gedung E", "floor": "Lantai 3", "capacity": 45, "facilities": ["AC", "Proyektor", "Whiteboard", "WiFi"] },
    { "id": "F1.003", "name": "Lab IPA Terpadu", "building": "Gedung F", "floor": "Lantai 1", "capacity": 35, "facilities": ["AC", "Meja Praktikum", "Mikroskop", "Wastafel"] },
    { "id": "D1.003", "name": "Lab PGPAUD & Kreativitas", "building": "Gedung D", "floor": "Lantai 1", "capacity": 35, "facilities": ["AC", "APE Kit", "Karpet Edukasi", "Audio"] },
    { "id": "A3.011", "name": "Lab Inovasi & Media Digital", "building": "Gedung A", "floor": "Lantai 3", "capacity": 30, "facilities": ["AC", "Studio Set", "Smart TV 75\"", "Lighting"] }
]

schedules_json_str = json.dumps(real_schedules, ensure_ascii=False)
rooms_json_str = json.dumps(ROOMS_LIST, ensure_ascii=False)

# =========================================================================
# 1. BUILD MAHASISWA PORTAL (index.html)
# =========================================================================
# Fitur Mahasiswa:
# - data real kuliah (Live Monitor)
# - jadwal kuliah prodi (tampilan tabel mahasiswa, TANPA tombol unduh spreadsheet)
# - cari ruang kelas
# - mading organisasi
# + Navigasi ke operator.html di header pojok kanan

mahasiswa_template = """<!DOCTYPE html>
<html lang="id" class="text-[16px]">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KelasKita - Portal Mahasiswa UPI Kampus di Cibiru</title>
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Font Awesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  
  <!-- Font Plus Jakarta Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
          },
          colors: {
            upi: {
              red: '#990000',
              hover: '#800000',
              dark: '#550000',
              light: '#fef2f2',
              border: '#fee2e2'
            }
          }
        }
      }
    }
  </script>

  <style>
    :root {
      --app-font-scale: 1;
    }
    body {
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: calc(1rem * var(--app-font-scale));
      transition: font-size 0.2s ease, background-color 0.2s ease, color 0.2s ease;
    }
    .font-scale-large {
      --app-font-scale: 1.15;
    }
    .font-scale-xlarge {
      --app-font-scale: 1.30;
    }
    body.high-contrast {
      background-color: #ffffff !important;
      color: #000000 !important;
    }
    body.high-contrast .border-slate-200 {
      border-color: #000000 !important;
      border-width: 2px !important;
    }
    .tab-active {
      background-color: #990000 !important;
      color: #ffffff !important;
      box-shadow: 0 4px 12px rgba(153, 0, 0, 0.28);
    }
    @keyframes pulse-subtle {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.88; transform: scale(1.02); }
    }
    .live-pulse {
      animation: pulse-subtle 2s infinite ease-in-out;
    }
    @media print {
      nav, #accessibility-bar, footer, .no-print {
        display: none !important;
      }
      body {
        background: white !important;
        color: black !important;
      }
      .print-area {
        display: block !important;
        width: 100% !important;
      }
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 min-h-screen flex flex-col antialiased selection:bg-red-200 selection:text-red-900">

  <!-- ========================================================================= -->
  <!-- 1. TOOLBAR AKSESIBILITAS MAHASISWA & RENTANG USIA                         -->
  <!-- ========================================================================= -->
  <div id="accessibility-bar" class="bg-slate-900 text-slate-200 text-xs py-1.5 px-4 border-b border-slate-800 no-print">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      
      <div class="flex items-center gap-2 text-[12px] font-semibold text-slate-300">
        <i class="fa-solid fa-graduation-cap text-amber-400 text-sm"></i>
        <span>Portal Mahasiswa &bull; <b>Universitas Pendidikan Indonesia Kampus di Cibiru</b></span>
      </div>

      <div class="flex items-center gap-3">
        <!-- Ukuran Huruf -->
        <div class="flex items-center gap-1.5 bg-slate-800/90 px-2 py-0.5 rounded-lg border border-slate-700">
          <span class="text-[11px] font-bold text-slate-400 mr-1"><i class="fa-solid fa-text-height"></i> Huruf:</span>
          <button onclick="setAppFontSize('normal')" id="btn-font-normal" class="px-2 py-0.5 rounded font-black text-xs transition bg-upi-red text-white cursor-pointer" title="Ukuran Huruf Standar">A</button>
          <button onclick="setAppFontSize('large')" id="btn-font-large" class="px-2 py-0.5 rounded font-black text-xs transition bg-slate-700 text-slate-200 hover:bg-slate-600 cursor-pointer" title="Ukuran Huruf Besar (+15%)">A+</button>
          <button onclick="setAppFontSize('xlarge')" id="btn-font-xlarge" class="px-2 py-0.5 rounded font-black text-xs transition bg-slate-700 text-slate-200 hover:bg-slate-600 cursor-pointer" title="Ukuran Huruf Sangat Besar (+30%)">A++</button>
        </div>

        <!-- Mode Kontras -->
        <button onclick="toggleHighContrast()" id="btn-high-contrast" class="inline-flex items-center gap-1.5 px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 text-[11px] font-bold rounded-lg border border-slate-700 transition cursor-pointer" title="Mode Kontras Tinggi">
          <i class="fa-solid fa-circle-half-stroke text-amber-300"></i>
          <span>Mode Kontras</span>
        </button>

        <!-- Tombol Pindah ke Halaman Operator Akademik -->
        <a href="operator.html" class="inline-flex items-center gap-1.5 px-3 py-1 bg-amber-500 hover:bg-amber-600 text-slate-950 font-black text-[11px] rounded-lg shadow-xs transition">
          <i class="fa-solid fa-lock"></i>
          <span>Portal Operator Akademik &rarr;</span>
        </a>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 2. NAVBAR UTAMA MAHASISWA: 4 FITUR UTAMA MAHASISWA                        -->
  <!-- ========================================================================= -->
  <nav class="bg-white/95 backdrop-blur-md border-b border-slate-200 sticky top-0 z-30 shadow-xs no-print">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-2.5">
      <div class="flex flex-col lg:flex-row items-center justify-between gap-3">
        
        <!-- Logo KelasKita & Identitas Kampus -->
        <div class="flex items-center justify-between w-full lg:w-auto gap-4">
          <div class="flex items-center gap-3 cursor-pointer group" onclick="switchMainTab('live')">
            <img src="logo_kelaskita.jpg" alt="KelasKita - Platform Belajar Bersama" class="h-11 sm:h-13 w-auto object-contain rounded-lg shadow-2xs group-hover:scale-102 transition duration-200">
            <div class="hidden sm:block border-l border-slate-200 pl-3">
              <div class="flex items-center gap-1.5">
                <span class="font-black text-slate-900 text-sm tracking-tight">UPI CIBIRU</span>
                <span class="px-2 py-0.2 rounded-full text-[10px] font-extrabold bg-blue-100 text-blue-800 uppercase">Portal Mahasiswa</span>
              </div>
              <p class="text-[11px] text-slate-500 font-medium">Jadwal Kuliah, Ruang Kelas & Mading Kampus</p>
            </div>
          </div>

          <div class="lg:hidden">
            <a href="operator.html" class="px-2.5 py-1.5 bg-amber-500 text-slate-950 font-black text-xs rounded-xl shadow-xs">
              <i class="fa-solid fa-lock"></i> Mode Operator
            </a>
          </div>
        </div>

        <!-- 4 Fitur Utama Mahasiswa -->
        <div class="flex items-center justify-center w-full lg:w-auto overflow-x-auto py-1 no-scrollbar">
          <div class="inline-flex items-center bg-slate-100 p-1 rounded-2xl border border-slate-200 text-xs sm:text-sm font-bold gap-1 shadow-2xs">
            
            <!-- 1. Data Real Kuliah -->
            <button id="nav-btn-live" onclick="switchMainTab('live')" class="tab-active px-4 py-2 rounded-xl transition flex items-center gap-2 cursor-pointer">
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-ping"></span>
              <i class="fa-solid fa-satellite-dish text-emerald-300"></i>
              <span>Data Real Kuliah</span>
            </button>

            <!-- 2. Jadwal Kuliah Prodi -->
            <button id="nav-btn-schedule" onclick="switchMainTab('schedule')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-xl transition flex items-center gap-2 cursor-pointer">
              <i class="fa-solid fa-calendar-days text-slate-400"></i>
              <span>Jadwal Kuliah Prodi</span>
            </button>

            <!-- 3. Cari Ruang Kelas -->
            <button id="nav-btn-classes" onclick="switchMainTab('classes')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-xl transition flex items-center gap-2 cursor-pointer">
              <i class="fa-solid fa-door-open text-slate-400"></i>
              <span>Cari Ruang Kelas</span>
            </button>

            <!-- 4. Mading Organisasi -->
            <button id="nav-btn-proker" onclick="switchMainTab('proker')" class="text-slate-600 hover:text-upi-red px-4 py-2 rounded-xl transition flex items-center gap-2 cursor-pointer">
              <i class="fa-solid fa-bullhorn text-slate-400"></i>
              <span>Mading Organisasi</span>
            </button>

          </div>
        </div>

      </div>
    </div>
  </nav>

  <!-- ========================================================================= -->
  <!-- MODUL 1: DATA REAL KULIAH (LIVE MONITOR HARI INI)                         -->
  <!-- ========================================================================= -->
  <div id="section-live" class="flex-1 flex flex-col">
    <header class="bg-white border-b border-gray-200 py-8 px-4 sm:px-6">
      <div class="max-w-7xl mx-auto space-y-5">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div class="space-y-2">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 text-xs font-bold border border-emerald-200">
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-ping"></span>
              <i class="fa-solid fa-satellite-dish text-emerald-600"></i>
              <span>Live Monitor Kampus UPI di Cibiru</span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-black text-slate-900 tracking-tight">
              Data Real <span class="text-upi-red">Perkuliahan Hari Ini</span>
            </h1>
            <p class="text-xs sm:text-base text-slate-600 max-w-2xl leading-relaxed">
              Pantau langsung perkuliahan yang sedang berlangsung detik ini di seluruh ruangan dan laboratorium kampus UPI Cibiru.
            </p>
          </div>

          <!-- Digital Clock Widget -->
          <div class="bg-slate-900 text-white p-5 rounded-2xl border border-slate-800 shadow-md flex flex-col items-center sm:items-end min-w-[280px]">
            <div class="flex items-center gap-2 text-xs sm:text-sm text-slate-300 font-bold">
              <i class="fa-regular fa-calendar-days text-amber-400"></i>
              <span id="live-clock-day">Senin, 23 November 2026</span>
            </div>
            <div id="live-clock-time" class="text-3xl sm:text-4xl font-black tracking-wider text-emerald-400 font-mono my-1.5 drop-shadow-sm">
              08:30:00 WIB
            </div>
            <div class="flex items-center gap-2 text-xs text-slate-300">
              <span id="live-clock-mode-label" class="bg-emerald-950 text-emerald-300 px-2.5 py-0.5 rounded-md font-bold border border-emerald-800">
                Mode Real-Time
              </span>
              <button onclick="toggleLiveSimulationModal()" class="text-amber-300 hover:text-amber-200 font-bold underline cursor-pointer">
                <i class="fa-solid fa-sliders"></i> Coba Simulasi Jam
              </button>
            </div>
          </div>
        </div>

        <!-- KPI Summary Cards -->
        <div class="grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4 pt-2">
          <div class="bg-emerald-50/80 border-2 border-emerald-200 rounded-2xl p-4 sm:p-5 flex items-center gap-4 shadow-2xs">
            <div class="w-12 h-12 rounded-xl bg-emerald-600 text-white flex items-center justify-center text-xl flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-door-open"></i>
            </div>
            <div>
              <div class="text-xs sm:text-sm font-bold text-emerald-800 uppercase tracking-wide">Ruang Siap Pakai</div>
              <div id="kpi-available-rooms" class="text-2xl sm:text-3xl font-black text-emerald-950">0</div>
              <div class="text-[11px] text-emerald-700 font-semibold">Tersedia untuk belajar/diskusi</div>
            </div>
          </div>

          <div class="bg-rose-50/80 border-2 border-rose-200 rounded-2xl p-4 sm:p-5 flex items-center gap-4 shadow-2xs">
            <div class="w-12 h-12 rounded-xl bg-upi-red text-white flex items-center justify-center text-xl flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-chalkboard-user"></i>
            </div>
            <div>
              <div class="text-xs sm:text-sm font-bold text-rose-900 uppercase tracking-wide">Sedang Kuliah</div>
              <div id="kpi-active-classes" class="text-2xl sm:text-3xl font-black text-rose-950">0</div>
              <div class="text-[11px] text-rose-700 font-semibold">Ruangan sedang digunakan</div>
            </div>
          </div>

          <div class="bg-amber-50/80 border-2 border-amber-200 rounded-2xl p-4 sm:p-5 flex items-center gap-4 shadow-2xs">
            <div class="w-12 h-12 rounded-xl bg-amber-500 text-white flex items-center justify-center text-xl flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-clock"></i>
            </div>
            <div>
              <div class="text-xs sm:text-sm font-bold text-amber-900 uppercase tracking-wide">Kuliah Berikutnya</div>
              <div id="kpi-upcoming-classes" class="text-2xl sm:text-3xl font-black text-amber-950">0</div>
              <div class="text-[11px] text-amber-700 font-semibold">Mulai dalam rentang 1 jam</div>
            </div>
          </div>

          <div class="bg-blue-50/80 border-2 border-blue-200 rounded-2xl p-4 sm:p-5 flex items-center gap-4 shadow-2xs">
            <div class="w-12 h-12 rounded-xl bg-blue-600 text-white flex items-center justify-center text-xl flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-list-check"></i>
            </div>
            <div>
              <div class="text-xs sm:text-sm font-bold text-blue-900 uppercase tracking-wide">Jadwal Hari Ini</div>
              <div id="kpi-total-today" class="text-2xl sm:text-3xl font-black text-blue-950">0</div>
              <div class="text-[11px] text-blue-700 font-semibold">Total perkuliahan terjadwal</div>
            </div>
          </div>
        </div>

      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">
      
      <!-- Filter Bar Live -->
      <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div class="flex flex-wrap items-center gap-2">
          <span class="text-xs sm:text-sm font-bold text-slate-500 mr-1"><i class="fa-solid fa-filter"></i> Status:</span>
          <button onclick="setLiveFilterStatus('ALL')" class="live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-900 text-white cursor-pointer" data-status="ALL">Semua Ruangan</button>
          <button onclick="setLiveFilterStatus('AVAILABLE')" class="live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-status="AVAILABLE">🟢 Kosong (Siap Pakai)</button>
          <button onclick="setLiveFilterStatus('ONGOING')" class="live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-status="ONGOING">🔴 Sedang Kuliah</button>
          <button onclick="setLiveFilterStatus('UPCOMING')" class="live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-status="UPCOMING">🟡 Akan Dimulai</button>
        </div>

        <div class="flex items-center gap-2">
          <select id="live-filter-building" onchange="renderLivePerkuliahan()" class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-bold text-slate-700 bg-white focus:ring-2 focus:ring-upi-red outline-none">
            <option value="ALL">Semua Gedung</option>
            <option value="Gedung B">Gedung B (Lt. 2 - 5)</option>
            <option value="Gedung E">Gedung E (Labkom & Kelas)</option>
            <option value="Gedung F">Gedung F (Lab IPA)</option>
            <option value="Gedung D">Gedung D (Lab PGPAUD)</option>
            <option value="Gedung A">Gedung A (Lab Inovasi)</option>
          </select>

          <div class="relative">
            <input type="text" id="live-search-input" oninput="renderLivePerkuliahan()" placeholder="Cari nama ruang / matkul..." class="pl-8 pr-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-semibold text-slate-800 w-44 sm:w-56 focus:ring-2 focus:ring-upi-red outline-none">
            <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-2.5 text-slate-400 text-xs"></i>
          </div>
        </div>
      </div>

      <!-- Container Ruangan Live -->
      <div id="live-rooms-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"></div>

      <div id="live-empty-state" class="hidden bg-white p-12 rounded-3xl border border-slate-200 text-center space-y-3">
        <div class="w-16 h-16 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center text-2xl mx-auto">
          <i class="fa-solid fa-magnifying-glass"></i>
        </div>
        <h3 class="text-base sm:text-lg font-black text-slate-800">Tidak Ada Ruangan yang Cocok</h3>
        <p class="text-xs sm:text-sm text-slate-500 max-w-md mx-auto">Coba ubah filter status atau gedung di atas.</p>
      </div>

    </main>
  </div>

  <!-- ========================================================================= -->
  <!-- MODUL 2: JADWAL KULIAH PRODI (TABEL RESMI MAHASISWA - TANPA SPREADSHEET)  -->
  <!-- ========================================================================= -->
  <div id="section-schedule" class="hidden flex-1 flex flex-col">
    <header class="bg-white border-b border-gray-200 py-8 px-4 sm:px-6">
      <div class="max-w-7xl mx-auto space-y-4">
        
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-50 text-blue-800 text-xs font-bold border border-blue-200 mb-2">
              <i class="fa-solid fa-calendar-check text-blue-600"></i>
              <span>Jadwal Perkuliahan Resmi Semester Ganjil 2026/2027</span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-black text-slate-900 tracking-tight">
              Jadwal Kuliah <span class="text-upi-red">Program Studi</span>
            </h1>
            <p class="text-xs sm:text-base text-slate-600 mt-1 max-w-2xl leading-relaxed">
              Tampilan jadwal kuliah mahasiswa UPI Kampus di Cibiru. Pilih prodi dan kelas Anda untuk menyaring jadwal dengan jelas dan terstruktur.
            </p>
          </div>

          <!-- Aksi Mahasiswa: Cetak PDF & Salin WA (Tanpa Spreadsheet Eksklusif Operator) -->
          <div class="flex flex-wrap items-center gap-2 no-print">
            <button onclick="printSchedule()" class="inline-flex items-center gap-2 px-4 py-2.5 bg-white hover:bg-slate-100 text-slate-800 border-2 border-slate-300 text-xs sm:text-sm font-bold rounded-xl shadow-xs transition cursor-pointer" title="Cetak jadwal atau simpan sebagai dokumen PDF">
              <i class="fa-solid fa-print text-base text-slate-600"></i>
              <span>Cetak / Simpan PDF</span>
            </button>
            <button onclick="copyScheduleSummary()" class="inline-flex items-center gap-2 px-3.5 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs sm:text-sm font-bold rounded-xl transition cursor-pointer" title="Salin ringkasan jadwal untuk dibagikan ke WhatsApp">
              <i class="fa-solid fa-copy"></i>
              <span>Salin Teks ke WA</span>
            </button>
          </div>
        </div>

        <!-- 1. Pilihan Program Studi -->
        <div class="space-y-2 pt-2 no-print">
          <label class="text-xs sm:text-sm font-extrabold text-slate-700 uppercase tracking-wider block">
            <i class="fa-solid fa-graduation-cap text-upi-red mr-1"></i> Pilih Program Studi:
          </label>
          <div class="flex flex-wrap items-center gap-2">
            <button onclick="setScheduleProdi('PMM')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-black transition bg-upi-red text-white shadow-xs cursor-pointer" data-prodi="PMM">
              🎓 S1 Pend. Multimedia (PMM)
            </button>
            <button onclick="setScheduleProdi('RPL')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="RPL">
              💻 S1 Rekayasa Perangkat Lunak (RPL)
            </button>
            <button onclick="setScheduleProdi('TEKKOM')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="TEKKOM">
              ⚡ S1 Teknik Komputer (Tekkom)
            </button>
            <button onclick="setScheduleProdi('PGSD')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="PGSD">
              🎒 S1 Pendidikan Guru SD (PGSD)
            </button>
            <button onclick="setScheduleProdi('PGPAUD')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="PGPAUD">
              🎨 S1 PGPAUD
            </button>
            <button onclick="setScheduleProdi('S2_PGSD')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="S2_PGSD">
              📚 S2 Pendidikan Guru SD
            </button>
            <button onclick="setScheduleProdi('ALL')" class="schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer" data-prodi="ALL">
              🌐 Semua Program Studi
            </button>
          </div>
        </div>

        <!-- 2. Pilihan Kelas & Filter Tambahan -->
        <div class="bg-slate-100 p-4 rounded-2xl border border-slate-200 space-y-3 no-print">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="flex items-center gap-2">
              <span class="text-xs sm:text-sm font-bold text-slate-700"><i class="fa-solid fa-users text-slate-500"></i> Pilih Kelas:</span>
              <div id="schedule-class-buttons" class="flex flex-wrap items-center gap-1.5"></div>
            </div>

            <div class="flex flex-wrap items-center gap-2">
              <select id="schedule-day-filter" onchange="setScheduleDay(this.value)" class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-bold text-slate-700 bg-white focus:ring-2 focus:ring-upi-red outline-none">
                <option value="ALL">Semua Hari (Senin - Sabtu)</option>
                <option value="Senin">Senin</option>
                <option value="Selasa">Selasa</option>
                <option value="Rabu">Rabu</option>
                <option value="Kamis">Kamis</option>
                <option value="Jumat">Jumat</option>
                <option value="Sabtu">Sabtu</option>
              </select>

              <select id="schedule-semester-filter" onchange="setScheduleSemester(this.value)" class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-bold text-slate-700 bg-white focus:ring-2 focus:ring-upi-red outline-none">
                <option value="ALL">Semua Semester</option>
                <option value="1">Semester 1</option>
                <option value="2">Semester 2</option>
                <option value="3">Semester 3</option>
                <option value="4">Semester 4</option>
                <option value="5">Semester 5</option>
                <option value="6">Semester 6</option>
                <option value="7">Semester 7</option>
              </select>

              <div class="relative">
                <input type="text" id="schedule-search-input" oninput="renderScheduleProdi()" placeholder="Cari matkul, dosen, ruang..." class="pl-8 pr-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-semibold text-slate-800 w-44 sm:w-56 focus:ring-2 focus:ring-upi-red outline-none">
                <i class="fa-solid fa-magnifying-glass absolute left-2.5 top-2.5 text-slate-400 text-xs"></i>
              </div>
            </div>
          </div>
        </div>

      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">
      
      <!-- Container Tabel Standar Resmi Akademik -->
      <div class="print-area bg-white rounded-2xl border-2 border-slate-200 shadow-sm overflow-hidden">
        
        <div class="bg-slate-900 text-white p-5 border-b border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div class="flex items-center gap-4">
            <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-10 w-auto object-contain rounded bg-white p-0.5">
            <div>
              <div class="text-[11px] uppercase tracking-widest text-slate-400 font-extrabold">UNIVERSITAS PENDIDIKAN INDONESIA &bull; KAMPUS DI CIBIRU</div>
              <h2 id="table-banner-prodi" class="text-base sm:text-xl font-black text-white">PRODI PENDIDIKAN MULTIMEDIA (PMM)</h2>
              <div class="text-xs text-slate-300 font-semibold mt-0.5">
                Semester Ganjil 2026/2027 &bull; <span id="table-banner-class" class="text-amber-400 font-bold">SEMUA KELAS</span> &bull; <span id="table-banner-semester" class="text-emerald-400 font-bold">SEMUA SEMESTER</span>
              </div>
            </div>
          </div>
          <div class="text-right">
            <span id="table-footer-count" class="inline-block px-3 py-1 rounded-full bg-slate-800 text-slate-200 text-xs font-bold border border-slate-700">
              0 Mata Kuliah Terjadwal
            </span>
          </div>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs sm:text-sm">
            <thead class="bg-slate-100 text-slate-800 font-black border-b-2 border-slate-300 sticky top-0 uppercase tracking-wider text-[11px] sm:text-xs">
              <tr>
                <th class="py-3 px-3 text-center border-r border-slate-300 w-24">Hari</th>
                <th class="py-3 px-3 text-center border-r border-slate-300 w-36">Pukul (WIB)</th>
                <th class="py-3 px-4 border-r border-slate-300">Mata Kuliah & Kode</th>
                <th class="py-3 px-2 text-center border-r border-slate-300 w-16">SKS</th>
                <th class="py-3 px-4 border-r border-slate-300">Dosen Pengampu</th>
                <th class="py-3 px-4 text-center w-48">Tempat / Ruang</th>
              </tr>
            </thead>
            <tbody id="schedule-table-body" class="divide-y divide-slate-200 font-medium text-slate-800"></tbody>
          </table>
        </div>

      </div>

      <div id="schedule-empty-state" class="hidden bg-white p-12 rounded-3xl border border-slate-200 text-center space-y-3">
        <div class="w-16 h-16 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center text-2xl mx-auto">
          <i class="fa-solid fa-calendar-xmark"></i>
        </div>
        <h3 class="text-base sm:text-lg font-black text-slate-800">Tidak Ada Jadwal Kuliah yang Sesuai</h3>
        <p class="text-xs sm:text-sm text-slate-500 max-w-md mx-auto">Silakan pilih kelas lain atau ubah filter hari dan semester di bagian atas.</p>
      </div>

    </main>
  </div>

  <!-- ========================================================================= -->
  <!-- MODUL 3: CARI RUANG KELAS KOSONG                                          -->
  <!-- ========================================================================= -->
  <div id="section-classes" class="hidden flex-1 flex flex-col">
    <header class="bg-white border-b border-gray-200 py-8 px-4 sm:px-6">
      <div class="max-w-7xl mx-auto space-y-4">
        <div>
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 text-xs font-bold border border-emerald-200 mb-2">
            <i class="fa-solid fa-door-open text-emerald-600"></i>
            <span>Pencarian Ketersediaan Ruangan Kampus</span>
          </div>
          <h1 class="text-2xl sm:text-4xl font-black text-slate-900 tracking-tight">
            Cari <span class="text-upi-red">Ruang Kelas Kosong</span>
          </h1>
          <p class="text-xs sm:text-base text-slate-600 mt-1 max-w-2xl leading-relaxed">
            Temukan ruangan kuliah atau laboratorium yang kosong dan siap digunakan untuk belajar mandiri, kerja kelompok, atau diskusi mahasiswa.
          </p>
        </div>

        <div class="bg-slate-100 p-4 rounded-2xl border border-slate-200 flex flex-wrap items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-2">
            <span class="text-xs sm:text-sm font-bold text-slate-700"><i class="fa-regular fa-clock text-slate-500 mr-1"></i> Waktu:</span>
            <select id="cari-day-filter" onchange="applyCariKelasFilter()" class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-bold text-slate-700 bg-white">
              <option value="TODAY">Hari Ini (Real-Time)</option>
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>

            <select id="cari-building-filter" onchange="applyCariKelasFilter()" class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-bold text-slate-700 bg-white">
              <option value="ALL">Semua Gedung</option>
              <option value="Gedung B">Gedung B (Ruang B2-B5)</option>
              <option value="Gedung E">Gedung E (Ruang & Lab)</option>
              <option value="Gedung F">Gedung F (Lab IPA)</option>
              <option value="Gedung D">Gedung D (Lab PGPAUD)</option>
              <option value="Gedung A">Gedung A (Lab Inovasi)</option>
            </select>
          </div>

          <div class="flex items-center gap-2">
            <input type="text" id="cari-search-input" oninput="applyCariKelasFilter()" placeholder="Cari nomor ruang / fasilitas..." class="px-3 py-1.5 rounded-xl border border-slate-300 text-xs sm:text-sm font-semibold text-slate-800 w-52 sm:w-64 focus:ring-2 focus:ring-upi-red outline-none">
          </div>
        </div>

      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">
      <div id="cari-rooms-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"></div>
    </main>
  </div>

  <!-- ========================================================================= -->
  <!-- MODUL 4: MADING ORGANISASI (AGENDA & KEGIATAN MAHASISWA)                  -->
  <!-- ========================================================================= -->
  <div id="section-proker" class="hidden flex-1 flex flex-col">
    <header class="bg-white border-b border-gray-200 py-8 px-4 sm:px-6">
      <div class="max-w-7xl mx-auto space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-purple-50 text-purple-800 text-xs font-bold border border-purple-200 mb-2">
              <i class="fa-solid fa-bullhorn text-purple-600"></i>
              <span>Papan Informasi & Kalender Kegiatan Kampus</span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-black text-slate-900 tracking-tight">
              Mading <span class="text-upi-red">Organisasi Mahasiswa</span>
            </h1>
            <p class="text-xs sm:text-base text-slate-600 mt-1 max-w-2xl leading-relaxed">
              Pusat informasi agenda dan kegiatan ormawa UPI Kampus di Cibiru (BEM, HIMA PMM, RPL, Tekkom, PGSD, PGPAUD, dan UKM).
            </p>
          </div>
          <div>
            <button onclick="openSubmitProkerModal()" class="inline-flex items-center gap-2 px-4 py-2.5 bg-upi-red hover:bg-upi-hover text-white text-xs sm:text-sm font-bold rounded-xl shadow-xs transition cursor-pointer">
              <i class="fa-solid fa-plus"></i>
              <span>Pasang Pengumuman Agenda</span>
            </button>
          </div>
        </div>
      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">
      <div id="proker-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"></div>
    </main>
  </div>

  <!-- FOOTER -->
  <footer class="bg-white border-t border-slate-200 py-8 px-4 sm:px-6 mt-auto no-print">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-6">
      <div class="flex items-center gap-3">
        <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-10 w-auto object-contain rounded">
        <div>
          <div class="font-black text-slate-900 text-sm">KelasKita &bull; Portal Mahasiswa</div>
          <div class="text-xs text-slate-500">Universitas Pendidikan Indonesia Kampus di Cibiru &copy; 2026.</div>
        </div>
      </div>
      <div class="text-xs text-slate-500 text-center md:text-right space-y-0.5">
        <div>Jl. Raya Cibiru No. 15, Bandung &bull; Portal Akademik & Fasilitas</div>
        <a href="operator.html" class="inline-block text-amber-600 font-bold hover:underline mt-1">Masuk sebagai Operator Akademik &rarr;</a>
      </div>
    </div>
  </footer>

  <!-- MODALS -->
  <!-- Modal Simulasi Jam -->
  <div id="simulation-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl border border-slate-200 space-y-5">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <div class="flex items-center gap-2">
          <div class="w-9 h-9 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold">
            <i class="fa-solid fa-sliders"></i>
          </div>
          <div>
            <h3 class="font-black text-base text-slate-900">Uji Simulasi Waktu</h3>
            <p class="text-xs text-slate-500">Lihat tampilan monitor pada hari & jam tertentu</p>
          </div>
        </div>
        <button onclick="toggleLiveSimulationModal()" class="text-slate-400 hover:text-slate-600 text-xl font-bold cursor-pointer">&times;</button>
      </div>

      <div class="space-y-4">
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Pilih Hari:</label>
          <div class="grid grid-cols-3 gap-1.5">
            <button onclick="setSimDay('Senin')" class="sim-day-btn py-2 text-xs font-black rounded-xl border border-slate-900 transition bg-slate-900 text-white cursor-pointer" data-day="Senin">Senin</button>
            <button onclick="setSimDay('Selasa')" class="sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 cursor-pointer" data-day="Selasa">Selasa</button>
            <button onclick="setSimDay('Rabu')" class="sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 cursor-pointer" data-day="Rabu">Rabu</button>
            <button onclick="setSimDay('Kamis')" class="sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 cursor-pointer" data-day="Kamis">Kamis</button>
            <button onclick="setSimDay('Jumat')" class="sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 cursor-pointer" data-day="Jumat">Jumat</button>
            <button onclick="setSimDay('Sabtu')" class="sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 cursor-pointer" data-day="Sabtu">Sabtu</button>
          </div>
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">Pilih Jam:</label>
          <div class="grid grid-cols-4 gap-1.5 mb-2">
            <button onclick="setSimTime('07:30')" class="px-2 py-1.5 text-xs font-bold rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 cursor-pointer">07:30 Pagi</button>
            <button onclick="setSimTime('09:45')" class="px-2 py-1.5 text-xs font-bold rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 cursor-pointer">09:45 Pagi</button>
            <button onclick="setSimTime('13:30')" class="px-2 py-1.5 text-xs font-bold rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 cursor-pointer">13:30 Siang</button>
            <button onclick="setSimTime('16:30')" class="px-2 py-1.5 text-xs font-bold rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 cursor-pointer">16:30 Sore</button>
          </div>
          <input type="time" id="sim-time-input" value="08:30" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-mono text-base font-bold text-center">
        </div>
      </div>

      <div class="flex items-center justify-between gap-3 pt-2">
        <button onclick="resetSimulationToRealTime()" class="px-4 py-2 text-xs font-bold text-slate-600 hover:text-slate-900 cursor-pointer">Kembali ke Real-Time</button>
        <button onclick="applySimulationTime()" class="px-5 py-2.5 bg-upi-red hover:bg-upi-hover text-white text-xs font-black rounded-xl shadow-xs cursor-pointer">Terapkan</button>
      </div>
    </div>
  </div>

  <!-- Modal Booking Mahasiswa -->
  <div id="booking-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <div>
          <h3 class="font-black text-lg text-slate-900">Formulir Peminjaman Ruang Belajar</h3>
          <p id="booking-modal-room-subtitle" class="text-xs text-slate-500 font-medium">Ruang B5.000</p>
        </div>
        <button onclick="closeBookingModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">&times;</button>
      </div>

      <form id="booking-form" onsubmit="submitBooking(event)" class="space-y-3.5 text-xs sm:text-sm">
        <input type="hidden" id="booking-room-id" value="">
        <div>
          <label class="block font-bold text-slate-700 mb-1">Nama Mahasiswa / Kelompok:</label>
          <input type="text" id="booking-name" required placeholder="Contoh: Kelompok Tugas Akhir Multimedia" class="w-full px-3.5 py-2 rounded-xl border border-slate-300 font-semibold focus:ring-2 focus:ring-upi-red outline-none">
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">NIM Ketua Kelompok:</label>
            <input type="text" id="booking-nim" required placeholder="Contoh: 2301234" class="w-full px-3.5 py-2 rounded-xl border border-slate-300 font-semibold focus:ring-2 focus:ring-upi-red outline-none">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Nomor WhatsApp:</label>
            <input type="text" id="booking-wa" required placeholder="Contoh: 08123456789" class="w-full px-3.5 py-2 rounded-xl border border-slate-300 font-semibold focus:ring-2 focus:ring-upi-red outline-none">
          </div>
        </div>
        <div class="grid grid-cols-3 gap-2">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="booking-day" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold bg-white">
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
            <input type="time" id="booking-start" required value="13:00" class="w-full px-2 py-2 rounded-xl border border-slate-300 font-bold text-center">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jam Selesai:</label>
            <input type="time" id="booking-end" required value="15:30" class="w-full px-2 py-2 rounded-xl border border-slate-300 font-bold text-center">
          </div>
        </div>
        <div>
          <label class="block font-bold text-slate-700 mb-1">Keperluan Penggunaan:</label>
          <textarea id="booking-purpose" required rows="2" placeholder="Jelaskan keperluan belajar mandiri / kerja kelompok..." class="w-full px-3.5 py-2 rounded-xl border border-slate-300 font-semibold focus:ring-2 focus:ring-upi-red outline-none"></textarea>
        </div>
        <div class="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
          <button type="button" onclick="closeBookingModal()" class="px-4 py-2 font-bold text-slate-600 hover:text-slate-800 cursor-pointer">Batal</button>
          <button type="submit" class="px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white font-black rounded-xl shadow-xs cursor-pointer">Kirim Permohonan</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Modal Tambah Mading -->
  <div id="submit-proker-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <h3 class="font-black text-lg text-slate-900">Pasang Agenda di Mading</h3>
        <button onclick="closeSubmitProkerModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">&times;</button>
      </div>

      <form id="proker-form" onsubmit="submitProker(event)" class="space-y-3.5 text-xs sm:text-sm">
        <div>
          <label class="block font-bold text-slate-700 mb-1">Nama Agenda / Kegiatan:</label>
          <input type="text" id="proker-title" required placeholder="Contoh: Webinar Desain Grafis & UI/UX" class="w-full px-3.5 py-2 rounded-xl border border-slate-300 font-semibold focus:ring-2 focus:ring-upi-red outline-none">
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Nama Ormawa / Komunitas:</label>
            <select id="proker-org" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold bg-white">
              <option value="BEM">BEM UPI Cibiru</option>
              <option value="HIMA PMM">HIMA PMM</option>
              <option value="HIMA RPL">HIMA RPL</option>
              <option value="HIMA TEKKOM">HIMA TEKKOM</option>
              <option value="HIMA PGSD">HIMA PGSD</option>
              <option value="HIMA PGPAUD">HIMA PGPAUD</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Ruangan / Tempat:</label>
            <select id="proker-room" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold bg-white">
              <option value="B5.000">Ruang B5.000</option>
              <option value="E2.006">Labkom RPL</option>
              <option value="E2.005">Labkom iMac RPL</option>
              <option value="E2.001">Labkom PGSD</option>
              <option value="A3.011">Lab Inovasi</option>
            </select>
          </div>
        </div>
        <div class="grid grid-cols-3 gap-2">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="proker-day" class="w-full px-3 py-2 rounded-xl border border-slate-300 font-bold bg-white">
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
            <input type="time" id="proker-start" required value="15:30" class="w-full px-2 py-2 rounded-xl border border-slate-300 font-bold text-center">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Selesai:</label>
            <input type="time" id="proker-end" required value="18:00" class="w-full px-2 py-2 rounded-xl border border-slate-300 font-bold text-center">
          </div>
        </div>
        <div class="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
          <button type="button" onclick="closeSubmitProkerModal()" class="px-4 py-2 font-bold text-slate-600 hover:text-slate-800 cursor-pointer">Batal</button>
          <button type="submit" class="px-5 py-2.5 bg-upi-red hover:bg-upi-hover text-white font-black rounded-xl shadow-xs cursor-pointer">Kirim ke Mading</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    const INITIAL_ROOMS = __ROOMS_PLACEHOLDER__;
    const CIBIRU_SCHEDULES_MASTER = __SCHEDULES_PLACEHOLDER__;

    const DEFAULT_PROKER = [
      { id: "PRK-1", title: "Workshop UI/UX & Motion Graphic", org: "HIMA PMM", room: "B5.000", day: "Kamis", start: "15:30", end: "18:00", desc: "Pelatihan antarmuka dan animasi grafis." },
      { id: "PRK-2", title: "Competitive Programming Bootcamp", org: "HIMA RPL", room: "E2.006", day: "Jumat", start: "13:30", end: "16:30", desc: "Latihan algoritma & struktur data." },
      { id: "PRK-3", title: "IoT & Embedded System Workshop", org: "HIMA TEKKOM", room: "E1.004", day: "Rabu", start: "16:00", end: "18:00", desc: "Eksplorasi sensor ESP32 dan kendali robotika." },
      { id: "PRK-4", title: "Gelar Karya Media Pembelajaran SD", org: "HIMA PGSD", room: "B3.001", day: "Senin", start: "15:00", end: "17:30", desc: "Pameran alat peraga edukatif." }
    ];

    let currentMainTab = 'live';
    let appFontSize = 'normal';
    let isHighContrast = false;

    let liveFilterStatus = 'ALL';
    let isLiveSimulation = false;
    let simDay = 'Senin';
    let simTime = '08:30';

    let scheduleSelectedProdi = 'PMM';
    let scheduleSelectedClass = 'ALL';
    let scheduleSelectedDay = 'ALL';
    let scheduleSelectedSemester = 'ALL';

    let cancelledClasses = JSON.parse(localStorage.getItem('kelaskita_cancelled') || '[]');
    let bookings = JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');
    let prokerList = JSON.parse(localStorage.getItem('kelaskita_proker') || JSON.stringify(DEFAULT_PROKER));

    function setAppFontSize(size) {
      appFontSize = size;
      const body = document.body;
      body.classList.remove('font-scale-large', 'font-scale-xlarge');
      
      const btnNormal = document.getElementById('btn-font-normal');
      const btnLarge = document.getElementById('btn-font-large');
      const btnXLarge = document.getElementById('btn-font-xlarge');

      [btnNormal, btnLarge, btnXLarge].forEach(b => {
        b.className = 'px-2 py-0.5 rounded font-black text-xs transition bg-slate-700 text-slate-200 hover:bg-slate-600 cursor-pointer';
      });

      if (size === 'large') {
        body.classList.add('font-scale-large');
        btnLarge.className = 'px-2 py-0.5 rounded font-black text-xs transition bg-upi-red text-white cursor-pointer';
      } else if (size === 'xlarge') {
        body.classList.add('font-scale-xlarge');
        btnXLarge.className = 'px-2 py-0.5 rounded font-black text-xs transition bg-upi-red text-white cursor-pointer';
      } else {
        btnNormal.className = 'px-2 py-0.5 rounded font-black text-xs transition bg-upi-red text-white cursor-pointer';
      }
    }

    function toggleHighContrast() {
      isHighContrast = !isHighContrast;
      const body = document.body;
      const btn = document.getElementById('btn-high-contrast');
      if (isHighContrast) {
        body.classList.add('high-contrast');
        btn.className = 'inline-flex items-center gap-1.5 px-2.5 py-1 bg-amber-400 text-slate-900 text-[11px] font-black rounded-lg border border-amber-300 shadow-xs cursor-pointer';
      } else {
        body.classList.remove('high-contrast');
        btn.className = 'inline-flex items-center gap-1.5 px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 text-[11px] font-bold rounded-lg border border-slate-700 transition cursor-pointer';
      }
    }

    function switchMainTab(tab) {
      currentMainTab = tab;
      
      const sections = {
        live: document.getElementById('section-live'),
        schedule: document.getElementById('section-schedule'),
        classes: document.getElementById('section-classes'),
        proker: document.getElementById('section-proker')
      };

      const buttons = {
        live: document.getElementById('nav-btn-live'),
        schedule: document.getElementById('nav-btn-schedule'),
        classes: document.getElementById('nav-btn-classes'),
        proker: document.getElementById('nav-btn-proker')
      };

      Object.values(sections).forEach(s => s && s.classList.add('hidden'));
      Object.values(buttons).forEach(b => {
        if (b) b.className = 'text-slate-600 hover:text-upi-red px-4 py-2 rounded-xl transition flex items-center gap-2 font-bold cursor-pointer';
      });

      if (sections[tab]) sections[tab].classList.remove('hidden');
      if (buttons[tab]) buttons[tab].className = 'tab-active px-4 py-2 rounded-xl transition flex items-center gap-2 font-black cursor-pointer';

      if (tab === 'live') renderLivePerkuliahan();
      else if (tab === 'schedule') { updateScheduleClassButtons(); renderScheduleProdi(); }
      else if (tab === 'classes') applyCariKelasFilter();
      else if (tab === 'proker') renderProker();

      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function timeToMinutes(str) {
      if (!str) return 0;
      const clean = str.replace('.', ':');
      const parts = clean.split(':').map(Number);
      return (parts[0] || 0) * 60 + (parts[1] || 0);
    }

    const DAY_NAMES = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
    const MONTH_NAMES = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];

    function getEffectiveTimeAndDay() {
      if (isLiveSimulation) {
        return {
          day: simDay,
          time: simTime,
          timeMin: timeToMinutes(simTime),
          isSim: true
        };
      }
      const now = new Date();
      const day = DAY_NAMES[now.getDay()];
      const time = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}`;
      return {
        day: (day === 'Minggu' ? 'Senin' : day),
        time: time,
        timeMin: timeToMinutes(time),
        isSim: false
      };
    }

    function updateClockDisplay() {
      const now = new Date();
      const eff = getEffectiveTimeAndDay();
      
      const clockDayEl = document.getElementById('live-clock-day');
      const clockTimeEl = document.getElementById('live-clock-time');
      const clockModeEl = document.getElementById('live-clock-mode-label');

      if (!clockDayEl || !clockTimeEl || !clockModeEl) return;

      if (eff.isSim) {
        clockDayEl.textContent = `Mode Simulasi: ${eff.day}`;
        clockTimeEl.textContent = `${eff.time}:00 WIB`;
        clockModeEl.textContent = 'Simulasi Waktu Aktif';
        clockModeEl.className = 'bg-amber-900 text-amber-200 px-2.5 py-0.5 rounded-md font-bold border border-amber-700';
      } else {
        const dayStr = DAY_NAMES[now.getDay()];
        const dateStr = `${now.getDate()} ${MONTH_NAMES[now.getMonth()]} ${now.getFullYear()}`;
        clockDayEl.textContent = `${dayStr}, ${dateStr}`;
        const sec = String(now.getSeconds()).padStart(2, '0');
        clockTimeEl.textContent = `${eff.time}:${sec} WIB`;
        clockModeEl.textContent = 'Mode Real-Time';
        clockModeEl.className = 'bg-emerald-950 text-emerald-300 px-2.5 py-0.5 rounded-md font-bold border border-emerald-800';
      }
    }

    setInterval(updateClockDisplay, 1000);

    function toggleLiveSimulationModal() {
      const modal = document.getElementById('simulation-modal');
      modal.classList.toggle('hidden');
      modal.classList.toggle('flex');
    }

    function setSimDay(d) {
      simDay = d;
      document.querySelectorAll('.sim-day-btn').forEach(b => {
        if (b.dataset.day === d) {
          b.className = 'sim-day-btn py-2 text-xs font-black rounded-xl border border-slate-900 transition bg-slate-900 text-white cursor-pointer';
        } else {
          b.className = 'sim-day-btn py-2 text-xs font-bold rounded-xl border border-slate-200 transition bg-slate-50 text-slate-700 hover:bg-slate-100 cursor-pointer';
        }
      });
    }

    function setSimTime(t) {
      document.getElementById('sim-time-input').value = t;
    }

    function applySimulationTime() {
      const t = document.getElementById('sim-time-input').value;
      if (!t) return;
      simTime = t;
      isLiveSimulation = true;
      toggleLiveSimulationModal();
      updateClockDisplay();
      renderLivePerkuliahan();
    }

    function resetSimulationToRealTime() {
      isLiveSimulation = false;
      toggleLiveSimulationModal();
      updateClockDisplay();
      renderLivePerkuliahan();
    }

    function setLiveFilterStatus(status) {
      liveFilterStatus = status;
      document.querySelectorAll('.live-status-btn').forEach(b => {
        if (b.dataset.status === status) {
          b.className = 'live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-black transition bg-slate-900 text-white shadow-xs cursor-pointer';
        } else {
          b.className = 'live-status-btn px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer';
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
      
      let countAvailable = 0;
      let countOngoing = 0;
      let countUpcoming = 0;

      const roomCards = [];

      INITIAL_ROOMS.forEach(room => {
        if (buildingFilter !== 'ALL' && room.building !== buildingFilter) return;

        const roomScheds = daySchedules.filter(s => s.roomId === room.id);

        let activeClass = null;
        let upcomingClass = null;

        for (const sch of roomScheds) {
          const sMin = timeToMinutes(sch.start);
          const eMin = timeToMinutes(sch.end);
          const cancelKey = `${sch.id}_${currentDay}`;
          const isCancelled = cancelledClasses.includes(cancelKey);

          if (!isCancelled && currentMin >= sMin && currentMin < eMin) {
            activeClass = { ...sch, sMin, eMin };
            break;
          } else if (!isCancelled && currentMin < sMin) {
            if (!upcomingClass || sMin < upcomingClass.sMin) {
              upcomingClass = { ...sch, sMin, eMin };
            }
          }
        }

        let roomStatus = 'AVAILABLE';
        if (activeClass) {
          roomStatus = 'ONGOING';
          countOngoing++;
        } else if (upcomingClass && (upcomingClass.sMin - currentMin) <= 60) {
          roomStatus = 'UPCOMING';
          countUpcoming++;
          countAvailable++;
        } else {
          countAvailable++;
        }

        if (liveFilterStatus === 'AVAILABLE' && roomStatus !== 'AVAILABLE' && roomStatus !== 'UPCOMING') return;
        if (liveFilterStatus === 'ONGOING' && roomStatus !== 'ONGOING') return;
        if (liveFilterStatus === 'UPCOMING' && roomStatus !== 'UPCOMING') return;

        if (searchVal) {
          const matchRoom = room.name.toLowerCase().includes(searchVal) || room.id.toLowerCase().includes(searchVal);
          const matchCourse = activeClass && (activeClass.course.toLowerCase().includes(searchVal) || activeClass.lecturer.toLowerCase().includes(searchVal));
          if (!matchRoom && !matchCourse) return;
        }

        roomCards.push({ room, roomStatus, activeClass, upcomingClass });
      });

      const kpiAvail = document.getElementById('kpi-available-rooms');
      const kpiActive = document.getElementById('kpi-active-classes');
      const kpiUp = document.getElementById('kpi-upcoming-classes');
      const kpiTotal = document.getElementById('kpi-total-today');

      if (kpiAvail) kpiAvail.textContent = countAvailable;
      if (kpiActive) kpiActive.textContent = countOngoing;
      if (kpiUp) kpiUp.textContent = countUpcoming;
      if (kpiTotal) kpiTotal.textContent = daySchedules.length;

      const container = document.getElementById('live-rooms-container');
      const emptyState = document.getElementById('live-empty-state');
      if (!container) return;

      if (roomCards.length === 0) {
        container.innerHTML = '';
        if (emptyState) emptyState.classList.remove('hidden');
        return;
      }

      if (emptyState) emptyState.classList.add('hidden');

      let html = '';
      roomCards.forEach(({ room, roomStatus, activeClass, upcomingClass }) => {
        let statusBadge = '';
        let cardBorder = 'border-slate-200';
        let contentHtml = '';

        if (roomStatus === 'ONGOING') {
          cardBorder = 'border-rose-300 ring-1 ring-rose-200';
          const totalDur = activeClass.eMin - activeClass.sMin;
          const passed = currentMin - activeClass.sMin;
          const pct = Math.min(100, Math.max(5, Math.round((passed / totalDur) * 100)));

          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-rose-100 text-rose-800 border border-rose-300">
              <span class="w-2 h-2 rounded-full bg-rose-600 animate-ping"></span>
              🔴 SEDANG KULIAH
            </span>
          `;

          contentHtml = `
            <div class="mt-3 p-3.5 bg-rose-50/70 rounded-xl border border-rose-200 space-y-2">
              <div class="flex items-start justify-between gap-2">
                <div>
                  <span class="px-2 py-0.5 rounded text-[10px] font-black bg-white text-slate-800 border border-slate-200">${activeClass.courseCode}</span>
                  <h4 class="font-black text-slate-900 text-sm mt-1 leading-snug">${activeClass.course}</h4>
                </div>
                <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-rose-200 text-rose-900">${activeClass.classCode}</span>
              </div>
              <div class="text-xs text-slate-600 font-medium">
                <i class="fa-solid fa-chalkboard-user text-slate-400 mr-1"></i> ${activeClass.lecturer}
              </div>
              <div class="text-xs font-bold text-slate-700 flex items-center justify-between">
                <span>Pukul: ${activeClass.start} - ${activeClass.end} WIB</span>
                <span class="text-rose-700 text-[11px]">Sisa ${activeClass.eMin - currentMin} mnt</span>
              </div>
              <div class="w-full bg-rose-200 rounded-full h-1.5 overflow-hidden">
                <div class="bg-upi-red h-1.5 rounded-full" style="width: ${pct}%"></div>
              </div>
            </div>
          `;
        } else if (roomStatus === 'UPCOMING') {
          cardBorder = 'border-amber-300';
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300">
              🟡 AKAN MULAI (${upcomingClass.start} WIB)
            </span>
          `;

          contentHtml = `
            <div class="mt-3 p-3.5 bg-amber-50/70 rounded-xl border border-amber-200 space-y-1.5">
              <div class="text-[11px] font-bold text-amber-800 uppercase">Perkuliahan Berikutnya:</div>
              <div class="font-black text-slate-900 text-sm leading-snug">${upcomingClass.course} (${upcomingClass.classCode})</div>
              <div class="text-xs text-slate-600 font-medium">${upcomingClass.lecturer}</div>
              <div class="text-xs font-bold text-slate-700">Mulai Pukul: <b>${upcomingClass.start} - ${upcomingClass.end} WIB</b></div>
            </div>
          `;
        } else {
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-emerald-100 text-emerald-800 border border-emerald-300">
              🟢 KOSONG / TERSEDIA
            </span>
          `;

          contentHtml = `
            <div class="mt-3 p-3.5 bg-emerald-50/70 rounded-xl border border-emerald-200 text-center space-y-1">
              <div class="text-xs font-bold text-emerald-800"><i class="fa-solid fa-circle-check text-emerald-600 mr-1"></i> Tidak Ada Kuliah Detik Ini</div>
              <p class="text-[11px] text-emerald-700">Ruangan dapat digunakan untuk diskusi atau belajar mandiri.</p>
            </div>
          `;
        }

        html += `
          <div class="bg-white rounded-2xl p-4 sm:p-5 border-2 ${cardBorder} shadow-xs hover:shadow-md transition space-y-3 flex flex-col justify-between">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div>
                  <h3 class="font-black text-slate-900 text-base sm:text-lg leading-tight">${room.name}</h3>
                  <div class="text-xs text-slate-500 font-medium">${room.building} &bull; ${room.floor}</div>
                </div>
                ${statusBadge}
              </div>

              ${contentHtml}

              <div class="mt-3 pt-3 border-t border-slate-100 flex flex-wrap items-center gap-1.5 text-[11px] font-semibold text-slate-500">
                <span class="bg-slate-100 px-2 py-0.5 rounded"><i class="fa-solid fa-users text-slate-400"></i> ${room.capacity} Kursi</span>
                ${room.facilities.slice(0, 3).map(f => `<span class="bg-slate-100 px-2 py-0.5 rounded">${f}</span>`).join('')}
              </div>
            </div>

            <div class="pt-2">
              <button onclick="jumpToCariKelas('${room.id}', '${currentDay}', '')" class="w-full py-2.5 px-3 text-xs font-bold rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 transition flex items-center justify-center gap-2 cursor-pointer shadow-2xs" title="Cek jadwal penggunaan & reservasi ruangan di fitur Cari Ruang Kelas">
                <i class="fa-solid fa-magnifying-glass text-upi-red"></i>
                <span>Cek Jadwal Lengkap di Cari Ruang</span>
              </button>
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    const PRODI_CLASS_OPTIONS = {
      PMM: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '7A', '7B'],
      RPL: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '7 MDG A', '7 MDG B', '7 RDIB A', '7 RDIB B', '7A', '7B'],
      TEKKOM: ['ALL', '1A', '1B', '3A', '3B', '5A', '5B', '7 ESD', '7 IDD', '7 NSD', 'MBKM'],
      PGSD: ['ALL', '1A', '1B', '1C', '1D', '1E', '1F', '3A', '3B', '3C', '3D', '3E', '3F', '5A', '5B', '5C', '5D', '5E', '5F', '7 PA21 A', '7 PA21 B', '7 PD A', '7 PD B', '7 PPMSD A', '7 PPMSD B', '7A', '7B', '7C', '7D', '7E', '7F'],
      PGPAUD: ['ALL', '1A', '1B', '1C', '3A', '3B', '3C', '5A', '5B', '5C', '7A', 'RPL'],
      S2_PGSD: ['ALL', '1A', '1B', '3A', '3B', 'MK', 'MT'],
      ALL: ['ALL', '1A', '1B', '1C', '3A', '3B', '5A', '5B', '7A']
    };

    function setScheduleProdi(prodiKey) {
      scheduleSelectedProdi = prodiKey;
      scheduleSelectedClass = 'ALL';
      
      document.querySelectorAll('.schedule-prodi-btn').forEach(b => {
        if (b.dataset.prodi === prodiKey) {
          b.className = 'schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-black transition bg-upi-red text-white shadow-xs cursor-pointer';
        } else {
          b.className = 'schedule-prodi-btn px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer';
        }
      });

      updateScheduleClassButtons();
      renderScheduleProdi();
    }

    function setScheduleClass(classCode) {
      scheduleSelectedClass = classCode;
      updateScheduleClassButtons();
      renderScheduleProdi();
    }

    function updateScheduleClassButtons() {
      const container = document.getElementById('schedule-class-buttons');
      if (!container) return;
      const classes = PRODI_CLASS_OPTIONS[scheduleSelectedProdi] || ['ALL', '1A', '1B', '1C'];

      let html = '';
      classes.forEach(cls => {
        const isActive = (scheduleSelectedClass === cls);
        const activeClass = isActive 
          ? 'bg-slate-900 text-white font-black shadow-xs' 
          : 'bg-white text-slate-700 hover:bg-slate-200 font-bold border border-slate-300';
        
        const label = (cls === 'ALL') ? 'Semua Kelas' : `Kelas ${cls}`;
        html += `
          <button onclick="setScheduleClass('${cls}')" class="px-3 py-1.5 rounded-lg text-xs transition cursor-pointer ${activeClass}">
            ${label}
          </button>
        `;
      });

      container.innerHTML = html;
    }

    function setScheduleDay(dayVal) {
      scheduleSelectedDay = dayVal;
      renderScheduleProdi();
    }

    function setScheduleSemester(semVal) {
      scheduleSelectedSemester = semVal;
      renderScheduleProdi();
    }

    function filterScheduleDataset() {
      const searchBox = document.getElementById('schedule-search-input');
      const searchVal = (searchBox ? searchBox.value : '').toLowerCase().trim();

      return CIBIRU_SCHEDULES_MASTER.filter(sch => {
        if (scheduleSelectedProdi !== 'ALL' && sch.prodiKey !== scheduleSelectedProdi) return false;

        if (scheduleSelectedClass !== 'ALL') {
          const matchExact = sch.classCode.toLowerCase() === scheduleSelectedClass.toLowerCase();
          const matchGroup = sch.classGroup.toLowerCase() === scheduleSelectedClass.toLowerCase();
          const matchStart = sch.classCode.toLowerCase().startsWith(scheduleSelectedClass.toLowerCase());
          if (!matchExact && !matchGroup && !matchStart) return false;
        }

        if (scheduleSelectedDay !== 'ALL' && sch.day !== scheduleSelectedDay) return false;

        if (scheduleSelectedSemester !== 'ALL' && String(sch.semester) !== String(scheduleSelectedSemester)) return false;

        if (searchVal) {
          const matchCourse = sch.course.toLowerCase().includes(searchVal) || sch.courseCode.toLowerCase().includes(searchVal);
          const matchLecturer = sch.lecturer.toLowerCase().includes(searchVal) || String(sch.lecturerCode).includes(searchVal);
          const matchRoom = sch.roomName.toLowerCase().includes(searchVal) || sch.roomId.toLowerCase().includes(searchVal);
          if (!matchCourse && !matchLecturer && !matchRoom) return false;
        }

        return true;
      });
    }

    function renderScheduleProdi() {
      const filtered = filterScheduleDataset();
      const emptyState = document.getElementById('schedule-empty-state');
      const tableBody = document.getElementById('schedule-table-body');
      const tableContainer = document.querySelector('.print-area');

      const prodiLabels = {
        PMM: 'PRODI PENDIDIKAN MULTIMEDIA (PMM)',
        RPL: 'PRODI REKAYASA PERANGKAT LUNAK (RPL)',
        TEKKOM: 'PRODI TEKNIK KOMPUTER (TEKKOM)',
        PGSD: 'PRODI PENDIDIKAN GURU SD (PGSD)',
        PGPAUD: 'PRODI PENDIDIKAN GURU PAUD (PGPAUD)',
        S2_PGSD: 'PRODI S2 PENDIDIKAN GURU SD (MAGISTER)',
        ALL: 'SELURUH PROGRAM STUDI UPI KAMPUS DI CIBIRU'
      };

      const bannerProdi = document.getElementById('table-banner-prodi');
      const bannerClass = document.getElementById('table-banner-class');
      const bannerSem = document.getElementById('table-banner-semester');
      const footerCount = document.getElementById('table-footer-count');

      if (bannerProdi) bannerProdi.textContent = prodiLabels[scheduleSelectedProdi] || scheduleSelectedProdi;
      if (bannerClass) bannerClass.textContent = (scheduleSelectedClass === 'ALL') ? 'SEMUA KELAS' : `KELAS ${scheduleSelectedClass}`;
      if (bannerSem) bannerSem.textContent = (scheduleSelectedSemester === 'ALL') ? 'SEMUA SEMESTER' : `SEMESTER ${scheduleSelectedSemester}`;
      if (footerCount) footerCount.textContent = `${filtered.length} Mata Kuliah Terjadwal`;

      if (!tableBody) return;

      if (filtered.length === 0) {
        tableBody.innerHTML = '';
        if (tableContainer) tableContainer.classList.add('hidden');
        if (emptyState) emptyState.classList.remove('hidden');
        return;
      }

      if (tableContainer) tableContainer.classList.remove('hidden');
      if (emptyState) emptyState.classList.add('hidden');

      const dayOrder = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
      const dayGroups = {};
      dayOrder.forEach(d => { dayGroups[d] = []; });

      filtered.forEach(item => {
        if (!dayGroups[item.day]) dayGroups[item.day] = [];
        dayGroups[item.day].push(item);
      });

      dayOrder.forEach(d => {
        dayGroups[d].sort((a, b) => timeToMinutes(a.start) - timeToMinutes(b.start));
      });

      const dayStyles = {
        Senin: { bg: 'bg-blue-50/70', text: 'text-blue-900', border: 'border-l-4 border-l-blue-600' },
        Selasa: { bg: 'bg-purple-50/70', text: 'text-purple-900', border: 'border-l-4 border-l-purple-600' },
        Rabu: { bg: 'bg-teal-50/70', text: 'text-teal-900', border: 'border-l-4 border-l-teal-600' },
        Kamis: { bg: 'bg-amber-50/70', text: 'text-amber-900', border: 'border-l-4 border-l-amber-600' },
        Jumat: { bg: 'bg-rose-50/70', text: 'text-rose-900', border: 'border-l-4 border-l-rose-600' },
        Sabtu: { bg: 'bg-indigo-50/70', text: 'text-indigo-900', border: 'border-l-4 border-l-indigo-600' }
      };

      let rowsHtml = '';

      dayOrder.forEach(day => {
        const items = dayGroups[day];
        if (!items || items.length === 0) return;

        const dStyle = dayStyles[day] || { bg: 'bg-gray-50', text: 'text-slate-800', border: '' };

        items.forEach((item, index) => {
          const duration = timeToMinutes(item.end) - timeToMinutes(item.start);
          const isFirstRowOfDay = (index === 0);

          rowsHtml += `
            <tr class="hover:bg-red-50/30 transition">
              ${isFirstRowOfDay ? `
                <td rowspan="${items.length}" class="py-4 px-3 text-center align-middle ${dStyle.bg} ${dStyle.border} border-r border-slate-300">
                  <div class="font-black text-sm sm:text-base ${dStyle.text} uppercase tracking-wider">${day}</div>
                  <span class="inline-block mt-1 text-[11px] text-slate-600 font-bold bg-white px-2.5 py-0.5 rounded-full border border-slate-200 shadow-2xs">
                    ${items.length} Matkul
                  </span>
                </td>
              ` : ''}

              <td class="py-3 px-3 text-center border-r border-slate-200 align-middle">
                <div class="font-black text-slate-900 font-mono text-xs sm:text-sm">${item.start} - ${item.end}</div>
                <span class="inline-block mt-0.5 text-[10px] text-slate-500 font-bold bg-slate-100 px-2 py-0.2 rounded border border-slate-200">
                  (${duration} Menit)
                </span>
              </td>

              <td class="py-3 px-4 border-r border-slate-200 align-middle">
                <div class="flex items-start gap-2.5">
                  <span class="px-2 py-1 rounded bg-slate-100 text-slate-800 font-mono font-black text-xs border border-slate-300 flex-shrink-0">
                    ${item.courseCode || item.id}
                  </span>
                  <div>
                    <div class="font-black text-slate-900 text-xs sm:text-sm leading-snug">
                      ${item.course} <span class="font-normal text-slate-500 text-xs">(${item.type || 'Teori'})</span>
                    </div>
                    <div class="mt-1 flex flex-wrap items-center gap-1.5">
                      <span class="inline-flex items-center px-2 py-0.5 rounded text-[10px] font-bold bg-blue-100 text-blue-900 border border-blue-200">
                        Kelas ${item.classCode}
                      </span>
                      <span class="text-[11px] text-slate-500 font-semibold">
                        Semester ${item.semester} &bull; ${item.prodi}
                      </span>
                    </div>
                  </div>
                </div>
              </td>

              <td class="py-3 px-2 text-center border-r border-slate-200 align-middle">
                <div class="font-black text-slate-900 text-sm sm:text-base">${item.sks}</div>
                <div class="text-[10px] text-slate-400 font-bold uppercase">SKS</div>
              </td>

              <td class="py-3 px-4 border-r border-slate-200 align-middle">
                <div class="flex items-start gap-2 text-xs sm:text-sm">
                  <span class="px-1.5 py-0.5 rounded bg-slate-100 font-mono text-[10px] font-bold text-slate-600 border border-slate-200 flex-shrink-0">
                    ${item.lecturerCode || '101'}
                  </span>
                  <span class="font-bold text-slate-800 leading-snug">
                    ${item.lecturer}
                  </span>
                </div>
              </td>

              <td class="py-3 px-4 text-center align-middle">
                <span class="font-black text-slate-900 text-xs sm:text-sm block leading-tight">${item.roomName}</span>
                <span class="text-[11px] text-slate-500 block mb-1.5">${item.location}</span>
                <button onclick="jumpToCariKelas('${item.roomId}', '${item.day}', '${item.start}')" class="inline-flex items-center gap-1 px-2.5 py-1 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-[11px] font-bold rounded-lg border border-emerald-200 transition shadow-2xs cursor-pointer" title="Cek apakah ruangan ini kosong di Cari Ruang">
                  <i class="fa-solid fa-magnifying-glass text-[10px] text-emerald-600"></i>
                  <span>Cek Ruangan</span>
                </button>
              </td>
            </tr>
          `;
        });
      });

      tableBody.innerHTML = rowsHtml;
    }

    function printSchedule() {
      window.print();
    }

    function copyScheduleSummary() {
      const data = filterScheduleDataset();
      if (data.length === 0) {
        alert('Tidak ada jadwal untuk disalin.');
        return;
      }

      let text = `=== JADWAL PERKULIAHAN UPI KAMPUS DI CIBIRU ===\\n`;
      text += `Program Studi: ${scheduleSelectedProdi} | Kelas: ${scheduleSelectedClass}\\n`;
      text += `Total: ${data.length} Mata Kuliah\\n\\n`;

      data.forEach((d, i) => {
        text += `${i + 1}. [${d.day} ${d.start}-${d.end}] ${d.courseCode || ''} - ${d.course} (${d.classCode})\\n`;
        text += `   Dosen: ${d.lecturer} | Ruang: ${d.roomName}\\n\\n`;
      });

      navigator.clipboard.writeText(text).then(() => {
        alert('Teks jadwal berhasil disalin ke clipboard! Siap dibagikan ke WhatsApp grup kelas.');
      }).catch(() => {
        alert('Gagal menyalin otomatis.');
      });
    }

    function jumpToCariKelas(roomId, day, time) {
      switchMainTab('classes');
      if (day) {
        const daySelect = document.getElementById('cari-day-filter');
        if (daySelect) daySelect.value = day;
      }
      const searchBox = document.getElementById('cari-search-input');
      if (searchBox && roomId) {
        searchBox.value = roomId;
      }
      applyCariKelasFilter();
    }

    function applyCariKelasFilter() {
      const daySelect = document.getElementById('cari-day-filter');
      const bldSelect = document.getElementById('cari-building-filter');
      const searchBox = document.getElementById('cari-search-input');

      const dayVal = daySelect ? daySelect.value : 'TODAY';
      const bldVal = bldSelect ? bldSelect.value : 'ALL';
      const searchVal = (searchBox ? searchBox.value : '').toLowerCase().trim();

      const eff = getEffectiveTimeAndDay();
      const targetDay = (dayVal === 'TODAY') ? eff.day : dayVal;
      const currentMin = eff.timeMin;

      const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.day === targetDay);

      const container = document.getElementById('cari-rooms-container');
      if (!container) return;
      let html = '';

      INITIAL_ROOMS.forEach(room => {
        if (bldVal !== 'ALL' && room.building !== bldVal) return;

        if (searchVal) {
          const matchRoom = room.name.toLowerCase().includes(searchVal) || room.id.toLowerCase().includes(searchVal);
          const matchFac = room.facilities.some(f => f.toLowerCase().includes(searchVal));
          if (!matchRoom && !matchFac) return;
        }

        const roomScheds = daySchedules.filter(s => s.roomId === room.id);
        
        let activeClass = null;
        for (const sch of roomScheds) {
          const sMin = timeToMinutes(sch.start);
          const eMin = timeToMinutes(sch.end);
          const cancelKey = `${sch.id}_${targetDay}`;
          const isCancelled = cancelledClasses.includes(cancelKey);

          if (!isCancelled && currentMin >= sMin && currentMin < eMin) {
            activeClass = sch;
            break;
          }
        }

        const isAvailable = !activeClass;

        html += `
          <div class="bg-white rounded-2xl p-4 sm:p-5 border-2 ${isAvailable ? 'border-emerald-200' : 'border-rose-200'} shadow-xs hover:shadow-md transition space-y-3 flex flex-col justify-between">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div>
                  <h3 class="font-black text-slate-900 text-base sm:text-lg">${room.name}</h3>
                  <div class="text-xs text-slate-500 font-semibold">${room.building} &bull; ${room.floor}</div>
                </div>
                <span class="px-2.5 py-1 rounded-full text-xs font-black ${isAvailable ? 'bg-emerald-100 text-emerald-800 border border-emerald-300' : 'bg-rose-100 text-rose-800 border border-rose-300'}">
                  ${isAvailable ? '🟢 TERSEDIA' : '🔴 DIGUNAKAN'}
                </span>
              </div>

              ${activeClass ? `
                <div class="mt-2.5 p-3 bg-rose-50 rounded-xl border border-rose-200 text-xs space-y-1">
                  <div class="font-bold text-rose-900">${activeClass.course} (${activeClass.classCode})</div>
                  <div class="text-slate-600">${activeClass.lecturer}</div>
                  <div class="text-slate-700 font-bold">Pukul: ${activeClass.start} - ${activeClass.end} WIB</div>
                </div>
              ` : `
                <div class="mt-2.5 p-3 bg-emerald-50 rounded-xl border border-emerald-200 text-xs text-emerald-800 font-semibold">
                  Ruangan ini tidak memiliki jadwal pada jam ini. Siap digunakan!
                </div>
              `}

              <div class="mt-3 pt-3 border-t border-slate-100 flex flex-wrap items-center gap-1.5 text-[11px] font-bold text-slate-600">
                <span class="bg-slate-100 px-2 py-0.5 rounded"><i class="fa-solid fa-users text-slate-400"></i> ${room.capacity} Kursi</span>
                ${room.facilities.map(f => `<span class="bg-slate-100 px-2 py-0.5 rounded">${f}</span>`).join('')}
              </div>
            </div>

            <div class="pt-2">
              <button onclick="openBookingModalForRoom('${room.id}', '${room.name}', '${room.building} ${room.floor}')" class="w-full py-2 text-xs font-black rounded-xl bg-slate-900 hover:bg-slate-800 text-white transition cursor-pointer">
                <i class="fa-solid fa-calendar-plus mr-1"></i> Pinjam Ruang Ini
              </button>
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    function renderProker() {
      const container = document.getElementById('proker-container');
      if (!container) return;
      let html = '';

      prokerList.forEach(p => {
        html += `
          <div class="bg-white rounded-2xl p-5 border-2 border-slate-200 shadow-xs space-y-3">
            <div class="flex items-start justify-between gap-2">
              <span class="px-2.5 py-0.5 rounded-full text-xs font-black bg-purple-100 text-purple-900 border border-purple-200">${p.org}</span>
              <span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800">Terdaftar di Mading</span>
            </div>
            <h3 class="font-black text-slate-900 text-base">${p.title}</h3>
            <p class="text-xs text-slate-600 font-medium">${p.desc || 'Kegiatan ormawa terintegrasi di kampus.'}</p>
            <div class="pt-2 border-t border-slate-100 text-xs font-bold text-slate-700 flex items-center justify-between">
              <span><i class="fa-regular fa-clock text-slate-400 mr-1"></i> ${p.day}, ${p.start} - ${p.end}</span>
              <span class="text-upi-red"><i class="fa-solid fa-location-dot mr-1"></i> Ruang ${p.room}</span>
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
        id: `BOOK-${Date.now()}`,
        roomId, name, nim, day, start, end, purpose, status: 'PENDING', createdAt: new Date().toISOString()
      };

      bookings.push(newBooking);
      localStorage.setItem('kelaskita_bookings', JSON.stringify(bookings));

      alert(`Permohonan peminjaman ruang ${roomId} untuk hari ${day} (${start} - ${end}) berhasil dikirim ke Operator Sarpras!`);
      closeBookingModal();
      document.getElementById('booking-form').reset();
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
        title, org, room, day, start, end, status: 'APPROVED'
      };

      prokerList.push(newP);
      localStorage.setItem('kelaskita_proker', JSON.stringify(prokerList));

      alert('Agenda berhasil dipasang di mading organisasi!');
      closeSubmitProkerModal();
      document.getElementById('proker-form').reset();
      renderProker();
    }

    window.addEventListener('DOMContentLoaded', () => {
      updateClockDisplay();
      setScheduleProdi('PMM');
      renderLivePerkuliahan();
      applyCariKelasFilter();
    });
  </script>
</body>
</html>
"""

final_mhs_html = mahasiswa_template.replace('__ROOMS_PLACEHOLDER__', rooms_json_str).replace('__SCHEDULES_PLACEHOLDER__', schedules_json_str)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_mhs_html)

print("Generated index.html (Portal Mahasiswa) successfully! Bytes:", len(final_mhs_html))
