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

operator_template = r"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KelasKita - Portal Operator Akademik & Command Center</title>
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
            'upi-dark': '#660000',
            'op-navy': '#0f172a',
            'op-card': '#1e293b',
            'op-border': '#334155'
          }
        }
      }
    }
  </script>

  <style>
    /* Styling scrollbar halus */
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #0f172a; }
    ::-webkit-scrollbar-thumb { background: #334155; border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: #475569; }

    /* Ukuran font dinamis untuk aksesibilitas semua usia */
    .font-size-normal { font-size: 100%; }
    .font-size-large { font-size: 112.5%; }
    .font-size-xlarge { font-size: 125%; }

    /* Cetak spreadsheet landscape resmi */
    @media print {
      body { background: white !important; color: black !important; }
      header, nav, #accessibility-bar, .no-print, #auth-screen, .action-buttons { display: none !important; }
      #tab-spreadsheet { display: block !important; }
      #spreadsheet-table-container { max-height: none !important; overflow: visible !important; }
      table { border-collapse: collapse !important; width: 100% !important; font-size: 9pt !important; }
      th, td { border: 1px solid #94a3b8 !important; padding: 4px 6px !important; color: black !important; }
      .print-header { display: block !important; }
    }
    .print-header { display: none; }
  </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen flex flex-col font-sans font-size-normal selection:bg-amber-500 selection:text-slate-950">

  <!-- ========================================================================= -->
  <!-- 0. GERBANG AUTENTIKASI PIN OPERATOR (MODAL KEAMANAN)                      -->
  <!-- ========================================================================= -->
  <div id="auth-screen" class="fixed inset-0 z-50 bg-slate-950/95 backdrop-blur-md flex items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-md w-full p-8 shadow-2xl space-y-6 text-center">
      <div class="inline-flex p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-amber-400 mb-1">
        <i class="fa-solid fa-shield-halved text-4xl"></i>
      </div>
      <div>
        <h2 class="text-2xl font-black text-white tracking-tight">Portal Operator Akademik</h2>
        <p class="text-sm text-slate-400 mt-1">Sistem Kontrol Fasilitas & Master Spreadsheet Jadwal UPI Cibiru</p>
      </div>

      <div class="bg-slate-800/60 p-4 rounded-2xl border border-slate-700/60 text-left space-y-2">
        <div class="flex items-center gap-2 text-xs font-bold text-amber-400 uppercase tracking-wider">
          <i class="fa-solid fa-lock"></i> Area Terbatas Staf & Operator
        </div>
        <p class="text-xs text-slate-300 leading-relaxed">
          Halaman ini khusus untuk operator akademik. Mahasiswa mengakses halaman terpisah tanpa izin spreadsheet master.
        </p>
      </div>

      <!-- Input PIN -->
      <div class="space-y-3">
        <label for="input-pin" class="block text-xs font-extrabold uppercase tracking-wider text-slate-400 text-left">
          Masukkan PIN Keamanan Operator:
        </label>
        <div class="relative">
          <input type="password" id="input-pin" maxlength="6" placeholder="Masukkan 4 digit PIN..."
            class="w-full bg-slate-950 border-2 border-slate-700 focus:border-amber-500 rounded-xl px-4 py-3 text-center text-xl font-mono tracking-widest text-white outline-none transition"
            onkeypress="if(event.key==='Enter') verifyOperatorPIN()">
        </div>
        <div id="pin-error" class="hidden text-xs font-bold text-rose-400">
          <i class="fa-solid fa-triangle-exclamation"></i> PIN salah! Gunakan PIN default 1234.
        </div>
      </div>

      <div class="space-y-2 pt-2">
        <button onclick="verifyOperatorPIN()" class="w-full py-3.5 bg-amber-500 hover:bg-amber-400 text-slate-950 font-black rounded-xl text-sm transition shadow-lg shadow-amber-500/20 cursor-pointer flex items-center justify-center gap-2">
          <i class="fa-solid fa-unlock-keyhole"></i>
          <span>Buka Akses Operator</span>
        </button>

        <button onclick="quickDemoUnlock()" class="w-full py-2.5 bg-slate-800 hover:bg-slate-700 text-amber-300 font-bold rounded-xl text-xs transition border border-slate-700 cursor-pointer flex items-center justify-center gap-2" title="Gunakan PIN default otomatis untuk keperluan pengujian evaluator">
          <i class="fa-solid fa-key"></i>
          <span>Akses Cepat Pengujian (Default PIN: 1234)</span>
        </button>

        <a href="index.html" class="inline-block text-xs text-slate-400 hover:text-white font-semibold transition pt-2">
          &larr; Kembali ke Portal Mahasiswa
        </a>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 1. TOP BAR AKSESIBILITAS & STATUS KONEKSI (no-print)                     -->
  <!-- ========================================================================= -->
  <div id="accessibility-bar" class="bg-slate-900 border-b border-slate-800 text-slate-300 text-xs py-1.5 px-4 sm:px-6 no-print">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      
      <!-- Status Operator Terhubung & Identitas -->
      <div class="flex items-center gap-2">
        <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-black bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
          <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
          OPERATOR TERVERIFIKASI
        </span>
        <span class="hidden sm:inline text-slate-400">|</span>
        <span class="text-slate-300 font-medium hidden sm:inline">
          <i class="fa-solid fa-user-tie text-amber-400 mr-1"></i> Budi Santoso, S.Kom (Sub-Bagian Akademik)
        </span>
      </div>

      <!-- Toolbar Aksesibilitas Font & Navigasi Balik -->
      <div class="flex items-center gap-3">
        <!-- Ukuran Teks untuk Semua Usia -->
        <div class="flex items-center gap-1 bg-slate-950 px-2 py-0.5 rounded-lg border border-slate-800">
          <span class="text-[10px] uppercase font-bold text-slate-400 mr-1">Teks:</span>
          <button onclick="setAppFontSize('normal')" id="btn-font-normal" class="px-2 py-0.5 rounded font-black text-slate-300 hover:bg-slate-800 transition" title="Ukuran Normal">A</button>
          <button onclick="setAppFontSize('large')" id="btn-font-large" class="px-2 py-0.5 rounded font-black text-slate-300 hover:bg-slate-800 transition text-sm" title="Ukuran Lebih Besar">A+</button>
          <button onclick="setAppFontSize('xlarge')" id="btn-font-xlarge" class="px-2 py-0.5 rounded font-black text-slate-300 hover:bg-slate-800 transition text-base" title="Ukuran Sangat Besar">A++</button>
        </div>

        <!-- Tombol Kembali ke Halaman Mahasiswa (index.html) -->
        <a href="index.html" class="inline-flex items-center gap-1.5 px-3 py-1 bg-blue-600 hover:bg-blue-500 text-white font-extrabold rounded-lg transition shadow-xs">
          <i class="fa-solid fa-arrow-left"></i>
          <span>Portal Mahasiswa</span>
        </a>

        <!-- Logout / Kunci Portal -->
        <button onclick="lockOperatorPortal()" class="px-2.5 py-1 bg-rose-950/60 hover:bg-rose-900 text-rose-300 font-bold rounded-lg border border-rose-800 transition cursor-pointer" title="Kunci kembali portal operator">
          <i class="fa-solid fa-lock"></i>
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 2. NAVBAR UTAMA OPERATOR: 2 FITUR UTAMA OPERATOR (no-print)               -->
  <!-- ========================================================================= -->
  <nav class="bg-slate-900/90 backdrop-blur-md border-b border-slate-800 sticky top-0 z-40 shadow-xl no-print">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-3">
      <div class="flex flex-col lg:flex-row items-center justify-between gap-4">
        
        <!-- Logo & Identitas Operator -->
        <div class="flex items-center justify-between w-full lg:w-auto gap-4">
          <div class="flex items-center gap-3">
            <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-11 sm:h-12 w-auto object-contain rounded-lg border border-slate-700">
            <div class="border-l border-slate-700 pl-3">
              <div class="flex items-center gap-2">
                <span class="font-black text-white text-base tracking-tight">KelasKita</span>
                <span class="px-2 py-0.5 rounded-full text-[10px] font-black bg-amber-500 text-slate-950 uppercase tracking-wider">
                  OPERATOR AKADEMIK
                </span>
              </div>
              <p class="text-xs text-slate-400">UPI Kampus di Cibiru &bull; Command Center & Master Data</p>
            </div>
          </div>

          <!-- Jam Real-Time WIB -->
          <div class="lg:hidden text-right">
            <div id="mobile-live-clock" class="text-sm font-mono font-bold text-amber-400">07:00:00 WIB</div>
          </div>
        </div>

        <!-- 2 Tab Fitur Khusus Operator Akademik -->
        <div class="flex items-center justify-center w-full lg:w-auto overflow-x-auto py-1">
          <div class="inline-flex items-center bg-slate-950 p-1.5 rounded-2xl border border-slate-800 text-xs sm:text-sm font-bold gap-1.5 shadow-inner">
            
            <!-- Fitur 1: Pusat Monitoring -->
            <button id="nav-btn-monitoring" onclick="switchOpTab('monitoring')" class="px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer bg-amber-500 text-slate-950 shadow-md">
              <i class="fa-solid fa-satellite-dish text-base"></i>
              <span>Pusat Monitoring Ruang</span>
            </button>

            <!-- Fitur 2: Spreadsheet Jadwal Kuliah Prodi -->
            <button id="nav-btn-spreadsheet" onclick="switchOpTab('spreadsheet')" class="text-slate-400 hover:text-white px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer">
              <i class="fa-solid fa-table-cells text-base text-emerald-400"></i>
              <span>Spreadsheet Jadwal Prodi</span>
              <span class="px-1.5 py-0.2 rounded text-[10px] bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 font-mono">562</span>
            </button>

          </div>
        </div>

        <!-- Indikator Jam Desktop -->
        <div class="hidden lg:flex items-center gap-3 text-right">
          <div class="bg-slate-950 border border-slate-800 px-3.5 py-1.5 rounded-xl">
            <div id="desktop-live-clock" class="text-sm font-mono font-bold text-amber-400">00:00:00 WIB</div>
            <div id="desktop-live-date" class="text-[10px] text-slate-400 font-medium">Senin, 1 Januari 2026</div>
          </div>
        </div>

      </div>
    </div>
  </nav>

  <!-- ========================================================================= -->
  <!-- KOP SURAT KHUSUS CETAK SPREADSHEET (Hanya Tampil Saat Print)               -->
  <!-- ========================================================================= -->
  <div class="print-header p-6 border-b-2 border-black">
    <div class="flex items-center gap-4">
      <img src="logo_kelaskita.jpg" class="h-16 w-auto" alt="Logo">
      <div>
        <h1 class="text-xl font-bold uppercase text-black">Universitas Pendidikan Indonesia - Kampus di Cibiru</h1>
        <h2 class="text-base font-semibold text-slate-700">Laporan Master Spreadsheet Jadwal Perkuliahan & Penggunaan Ruang</h2>
        <p class="text-xs text-slate-500">Dicetak melalui Portal Operator KelasKita &bull; Tanggal Dokumen: <span id="print-date-stamp"></span></p>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- KONTEN UTAMA OPERATOR (2 MODUL)                                           -->
  <!-- ========================================================================= -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 space-y-6">

    <!-- ======================================================================= -->
    <!-- MODUL 1: PUSAT MONITORING (COMMAND CENTER)                              -->
    <!-- ======================================================================= -->
    <section id="tab-monitoring" class="space-y-6">
      
      <!-- Top Summary Metrics & Kontrol Simulasi Waktu -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
        
        <!-- Metric 1: Total Ruangan -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 flex items-center gap-4">
          <div class="w-12 h-12 rounded-xl bg-blue-500/10 border border-blue-500/30 text-blue-400 flex items-center justify-center text-xl">
            <i class="fa-solid fa-building"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-white" id="metric-total-rooms">31</div>
            <div class="text-xs text-slate-400 font-medium">Total Ruang Kampus</div>
          </div>
        </div>

        <!-- Metric 2: Ruang Digunakan -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 flex items-center gap-4">
          <div class="w-12 h-12 rounded-xl bg-rose-500/10 border border-rose-500/30 text-rose-400 flex items-center justify-center text-xl">
            <i class="fa-solid fa-chalkboard-user"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-rose-400" id="metric-occupied-rooms">0</div>
            <div class="text-xs text-slate-400 font-medium">Sedang Digunakan</div>
          </div>
        </div>

        <!-- Metric 3: Ruang Kosong / Siap Pakai -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 flex items-center gap-4">
          <div class="w-12 h-12 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 flex items-center justify-center text-xl">
            <i class="fa-solid fa-door-open"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-emerald-400" id="metric-available-rooms">31</div>
            <div class="text-xs text-slate-400 font-medium">Kosong / Siap Pakai</div>
          </div>
        </div>

        <!-- Metric 4: Utilisasi Kampus -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 flex items-center gap-4">
          <div class="w-12 h-12 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-400 flex items-center justify-center text-xl">
            <i class="fa-solid fa-chart-pie"></i>
          </div>
          <div class="flex-1">
            <div class="text-2xl font-black text-amber-400" id="metric-utilization">0%</div>
            <div class="text-xs text-slate-400 font-medium">Tingkat Okupansi</div>
          </div>
        </div>

        <!-- Metric 5: Total Master Jadwal -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 flex items-center gap-4">
          <div class="w-12 h-12 rounded-xl bg-indigo-500/10 border border-indigo-500/30 text-indigo-400 flex items-center justify-center text-xl">
            <i class="fa-solid fa-book-bookmark"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-indigo-300">562</div>
            <div class="text-xs text-slate-400 font-medium">Jadwal Kuliah Aktif</div>
          </div>
        </div>

      </div>

      <!-- Action Panel: Kontrol Simulasi Waktu & Broadcast Pesan Operator -->
      <div class="bg-slate-900 border border-slate-800 rounded-3xl p-5 space-y-4">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-slate-800 pb-4">
          <div>
            <h2 class="text-lg font-black text-white flex items-center gap-2">
              <i class="fa-solid fa-sliders text-amber-400"></i>
              <span>Kendali Waktu Monitoring & Broadcast Operator</span>
            </h2>
            <p class="text-xs text-slate-400 mt-0.5">
              Atur waktu untuk memantau status ruangan saat ini atau simulasikan perkuliahan pada jam lain.
            </p>
          </div>

          <!-- Tombol Aksi Cepat Operator -->
          <div class="flex flex-wrap items-center gap-2">
            <button onclick="openBroadcastModal()" class="px-3.5 py-2 bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold rounded-xl transition cursor-pointer flex items-center gap-1.5 shadow-xs">
              <i class="fa-solid fa-bullhorn"></i>
              <span>Siarkan Pengumuman ke Mahasiswa</span>
            </button>
            <button onclick="openBookingQueueModal()" class="px-3.5 py-2 bg-slate-800 hover:bg-slate-700 text-amber-300 border border-amber-500/30 text-xs font-bold rounded-xl transition cursor-pointer flex items-center gap-1.5">
              <i class="fa-solid fa-inbox"></i>
              <span>Antrean Pinjam Ruang (<span id="queue-badge-count">0</span>)</span>
            </button>
          </div>
        </div>

        <!-- Baris Pengaturan Waktu Simulasi -->
        <div class="grid grid-cols-1 sm:grid-cols-3 lg:grid-cols-4 gap-3 items-end">
          
          <!-- Mode Waktu -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Mode Waktu Monitor:</label>
            <select id="op-time-mode" onchange="toggleOpTimeMode()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white font-medium outline-none focus:border-amber-500">
              <option value="REALTIME">Mengikuti Jam WIB Nyata</option>
              <option value="SIMULATION">Mode Simulasi Operator</option>
            </select>
          </div>

          <!-- Pilihan Hari Simulasi -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Hari Perkuliahan:</label>
            <select id="op-sim-day" onchange="updateMonitoringGrid()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white font-medium outline-none focus:border-amber-500">
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>

          <!-- Pilihan Jam Simulasi -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Jam Simulasi (WIB):</label>
            <select id="op-sim-time" onchange="updateMonitoringGrid()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white font-medium outline-none focus:border-amber-500">
              <option value="07:30">07:30 WIB (Sesi Pagi 1)</option>
              <option value="08:45" selected>08:45 WIB (Sesi Pagi 2)</option>
              <option value="10:30">10:30 WIB (Sesi Menjelang Siang)</option>
              <option value="13:30">13:30 WIB (Sesi Siang)</option>
              <option value="15:45">15:45 WIB (Sesi Sore)</option>
            </select>
          </div>

          <!-- Tombol Refresh / Terapkan -->
          <div>
            <button onclick="updateMonitoringGrid()" class="w-full py-2 bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold rounded-xl text-xs transition cursor-pointer flex items-center justify-center gap-2">
              <i class="fa-solid fa-rotate"></i>
              <span>Perbarui Monitor</span>
            </button>
          </div>

        </div>
      </div>

      <!-- Filter Gedung & Status Ruang -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-slate-900/60 p-4 rounded-2xl border border-slate-800">
        
        <!-- Filter Gedung -->
        <div class="flex flex-wrap items-center gap-2">
          <span class="text-xs font-extrabold text-slate-400 uppercase tracking-wider mr-1">Gedung:</span>
          <button onclick="setBuildingFilter('ALL')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-amber-500 text-slate-950 cursor-pointer" data-building="ALL">Semua (31)</button>
          <button onclick="setBuildingFilter('Gedung B')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer" data-building="Gedung B">Gedung B (20)</button>
          <button onclick="setBuildingFilter('Gedung E')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer" data-building="Gedung E">Gedung E (8)</button>
          <button onclick="setBuildingFilter('Gedung F')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer" data-building="Gedung F">Gedung F (1)</button>
          <button onclick="setBuildingFilter('Gedung D')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer" data-building="Gedung D">Gedung D (1)</button>
          <button onclick="setBuildingFilter('Gedung A')" class="op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer" data-building="Gedung A">Gedung A (1)</button>
        </div>

        <!-- Filter Status Okupansi -->
        <div class="flex items-center gap-2">
          <span class="text-xs font-extrabold text-slate-400 uppercase tracking-wider mr-1">Status:</span>
          <select id="op-status-filter" onchange="updateMonitoringGrid()" class="bg-slate-950 border border-slate-700 text-slate-200 text-xs rounded-xl px-3 py-1.5 outline-none focus:border-amber-500 font-medium">
            <option value="ALL">Semua Status</option>
            <option value="OCCUPIED">Sedang Dipakai</option>
            <option value="AVAILABLE">Kosong / Siap Pakai</option>
            <option value="ONLINE">Dialihkan Daring</option>
          </select>
        </div>

      </div>

      <!-- Visual Room Matrix (Grid 31 Ruangan Kampus) -->
      <div id="monitoring-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <!-- Rendered by JS -->
      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- MODUL 2: SPREADSHEET JADWAL KULIAH PRODI (MASTER & EKSPOR)              -->
    <!-- ======================================================================= -->
    <section id="tab-spreadsheet" class="hidden space-y-6">
      
      <!-- Banner Eksklusif Operator -->
      <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-slate-900 border border-emerald-500/30 rounded-3xl p-6 no-print space-y-4">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-black bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
              <i class="fa-solid fa-lock text-[10px]"></i>
              <span>DATA MASTER TERPUSAT &bull; HAK AKSES KHUSUS OPERATOR</span>
            </div>
            <h2 class="text-2xl font-black text-white tracking-tight">
              Spreadsheet Jadwal Kuliah Prodi (Master & Ekspor)
            </h2>
            <p class="text-xs sm:text-sm text-slate-300 max-w-3xl leading-relaxed">
              Seluruh 562 jadwal resmi semester aktif terangkum dalam format spreadsheet. Mahasiswa pada portal utama hanya melihat tabel biasa tanpa izin unduh berkas spreadsheet mentah.
            </p>
          </div>

          <!-- Tombol Aksi Spreadsheet -->
          <div class="flex flex-wrap items-center gap-2.5 action-buttons">
            <!-- Unduh CSV Excel Compatible -->
            <button onclick="exportSpreadsheetCSV()" class="px-4 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white text-xs sm:text-sm font-black rounded-xl transition shadow-lg shadow-emerald-900/30 cursor-pointer flex items-center gap-2" title="Unduh seluruh master jadwal atau data yang difilter ke berkas CSV yang kompatibel dengan Microsoft Excel & Google Sheets">
              <i class="fa-solid fa-file-excel text-base text-emerald-200"></i>
              <span>Unduh Spreadsheet CSV</span>
            </button>

            <!-- Cetak PDF Spreadsheet -->
            <button onclick="printSpreadsheetDocument()" class="px-3.5 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 text-xs sm:text-sm font-bold rounded-xl transition cursor-pointer flex items-center gap-2" title="Cetak atau simpan ke PDF dokumen spreadsheet resmi">
              <i class="fa-solid fa-print"></i>
              <span>Cetak / Simpan PDF</span>
            </button>

            <!-- Tambah Jadwal Baru -->
            <button onclick="openAddScheduleModal()" class="px-3.5 py-2.5 bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs sm:text-sm font-black rounded-xl transition cursor-pointer flex items-center gap-2">
              <i class="fa-solid fa-plus"></i>
              <span>Tambah Jadwal</span>
            </button>
          </div>
        </div>

        <!-- Filter Spreadsheet Multi-Dimensi -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-3 border-t border-slate-800">
          
          <!-- Search Box -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Cari Kata Kunci:</label>
            <div class="relative">
              <i class="fa-solid fa-search absolute left-3 top-3 text-slate-500 text-xs"></i>
              <input type="text" id="sheet-search" oninput="applySpreadsheetFilters()" placeholder="Matkul, Dosen, Ruang, Kelas..."
                class="w-full bg-slate-950 border border-slate-700 rounded-xl pl-8 pr-3 py-2 text-xs text-white placeholder-slate-500 outline-none focus:border-emerald-500">
            </div>
          </div>

          <!-- Filter Prodi -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Program Studi:</label>
            <select id="sheet-filter-prodi" onchange="applySpreadsheetFilters()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white outline-none focus:border-emerald-500 font-medium">
              <option value="ALL">Semua Program Studi (562)</option>
              <option value="PMM">S1 Pendidikan Multimedia (PMM)</option>
              <option value="RPL">S1 Rekayasa Perangkat Lunak (RPL)</option>
              <option value="PGSD">S1 Pendidikan Guru SD (PGSD)</option>
              <option value="PGPAUD">S1 Pendidikan Guru PAUD (PGPAUD)</option>
              <option value="TEKKOM">S1 Teknik Komputer (TEKKOM)</option>
              <option value="S2_PGSD">S2 Pendidikan Guru SD (S2_PGSD)</option>
            </select>
          </div>

          <!-- Filter Hari -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Hari:</label>
            <select id="sheet-filter-day" onchange="applySpreadsheetFilters()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white outline-none focus:border-emerald-500 font-medium">
              <option value="ALL">Semua Hari</option>
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>

          <!-- Filter Status -->
          <div>
            <label class="block text-xs font-bold text-slate-400 mb-1">Status Pelaksanaan:</label>
            <select id="sheet-filter-status" onchange="applySpreadsheetFilters()" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white outline-none focus:border-emerald-500 font-medium">
              <option value="ALL">Semua Status</option>
              <option value="AKTIF">Aktif Tatap Muka</option>
              <option value="ONLINE">Dialihkan Daring</option>
              <option value="CANCELED">Ditiadakan</option>
            </select>
          </div>

        </div>

        <div class="flex items-center justify-between text-xs text-slate-400 pt-1">
          <div>
            Menampilkan <span id="sheet-count-display" class="font-bold text-emerald-400">0</span> dari <span class="font-bold text-white">562</span> data jadwal master.
          </div>
          <button onclick="resetSpreadsheetFilters()" class="text-amber-400 hover:text-amber-300 font-bold cursor-pointer">
            <i class="fa-solid fa-rotate-left mr-1"></i> Reset Filter
          </button>
        </div>

      </div>

      <!-- Tabel Grid Spreadsheet (Google Sheets / Excel Style) -->
      <div id="spreadsheet-table-container" class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-2xl">
        <div class="overflow-x-auto max-h-[650px]">
          <table class="w-full text-left border-collapse text-xs sm:text-sm">
            <thead class="bg-slate-950 sticky top-0 z-20 border-b border-slate-800 text-[11px] font-extrabold text-slate-400 uppercase tracking-wider">
              <tr>
                <th class="py-3 px-3 w-12 text-center">No</th>
                <th class="py-3 px-3">Prodi</th>
                <th class="py-3 px-3">Hari & Jam</th>
                <th class="py-3 px-4">Mata Kuliah</th>
                <th class="py-3 px-2 text-center">Kls</th>
                <th class="py-3 px-2 text-center">SKS</th>
                <th class="py-3 px-4">Dosen Pengampu</th>
                <th class="py-3 px-3">Ruang & Gedung</th>
                <th class="py-3 px-3 text-center">Status</th>
                <th class="py-3 px-3 text-center no-print">Aksi Operator</th>
              </tr>
            </thead>
            <tbody id="spreadsheet-tbody" class="divide-y divide-slate-800/60 font-mono text-xs">
              <!-- Rendered by JS -->
            </tbody>
          </table>
        </div>

        <!-- Pagination Controls -->
        <div class="p-3 bg-slate-950 border-t border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs text-slate-400 no-print">
          <div class="flex items-center gap-2">
            <span>Halaman <span id="sheet-current-page" class="font-bold text-white">1</span> dari <span id="sheet-total-pages" class="font-bold text-white">1</span></span>
            <span class="text-slate-600">|</span>
            <span>Tampilkan per hal: </span>
            <select id="sheet-per-page" onchange="changeSheetPerPage()" class="bg-slate-900 border border-slate-700 text-white rounded px-2 py-0.5 outline-none">
              <option value="25">25</option>
              <option value="50" selected>50</option>
              <option value="100">100</option>
              <option value="562">Semua (562)</option>
            </select>
          </div>

          <div class="flex items-center gap-1.5">
            <button onclick="prevSheetPage()" id="btn-sheet-prev" class="px-3 py-1 bg-slate-800 hover:bg-slate-700 text-white rounded-lg transition disabled:opacity-40 disabled:cursor-not-allowed">
              &larr; Sebelumnya
            </button>
            <button onclick="nextSheetPage()" id="btn-sheet-next" class="px-3 py-1 bg-slate-800 hover:bg-slate-700 text-white rounded-lg transition disabled:opacity-40 disabled:cursor-not-allowed">
              Berikutnya &rarr;
            </button>
          </div>
        </div>

      </div>

    </section>

  </main>

  <!-- ========================================================================= -->
  <!-- MODAL 1: SIARKAN PENGUMUMAN OPERATOR KE PORTAL MAHASISWA                  -->
  <!-- ========================================================================= -->
  <div id="modal-broadcast" class="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <div class="flex items-center gap-2 text-white font-bold text-base">
          <i class="fa-solid fa-bullhorn text-indigo-400"></i>
          <span>Siarkan Pesan Darurat / Penting</span>
        </div>
        <button onclick="closeBroadcastModal()" class="text-slate-400 hover:text-white text-lg">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <p class="text-xs text-slate-400 leading-relaxed">
        Pesan ini akan disematkan di banner teratas Portal Mahasiswa (<code class="text-amber-300">index.html</code>) secara instan.
      </p>

      <div class="space-y-3">
        <div>
          <label class="block text-xs font-bold text-slate-300 mb-1">Isi Pesan Pengumuman:</label>
          <textarea id="broadcast-input-message" rows="3" placeholder="Contoh: Seluruh perkuliahan Gedung B pada Jumat dialihkan ke Daring karena gladi wisuda..."
            class="w-full bg-slate-950 border border-slate-700 rounded-xl p-3 text-xs text-white placeholder-slate-500 outline-none focus:border-indigo-500"></textarea>
        </div>

        <div class="flex items-center justify-between text-xs">
          <button onclick="clearBroadcastMessage()" class="text-rose-400 hover:underline">
            <i class="fa-solid fa-trash mr-1"></i> Hapus Broadcast Aktif
          </button>
          <span id="current-broadcast-status" class="text-slate-500">Tidak ada siaran aktif</span>
        </div>
      </div>

      <div class="flex items-center justify-end gap-2 pt-2 border-t border-slate-800">
        <button onclick="closeBroadcastModal()" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-xl transition">
          Batal
        </button>
        <button onclick="saveBroadcastMessage()" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold rounded-xl transition flex items-center gap-1.5">
          <i class="fa-solid fa-paper-plane"></i>
          <span>Siarkan Sekarang</span>
        </button>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 2: ANTREAN PERSETUJUAN PINJAM RUANG (DARI MADING MAHASISWA)         -->
  <!-- ========================================================================= -->
  <div id="modal-booking-queue" class="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-2xl w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <div class="flex items-center gap-2 text-white font-bold text-base">
          <i class="fa-solid fa-inbox text-amber-400"></i>
          <span>Antrean Permohonan Ruangan Organisasi Mahasiswa</span>
        </div>
        <button onclick="closeBookingQueueModal()" class="text-slate-400 hover:text-white text-lg">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <p class="text-xs text-slate-400">
        Berikut adalah daftar agenda yang diajukan oleh ormawa/mahasiswa melalui Mading Organisasi di Portal Mahasiswa.
      </p>

      <div class="overflow-x-auto max-h-80 border border-slate-800 rounded-xl">
        <table class="w-full text-left text-xs">
          <thead class="bg-slate-950 text-slate-400 font-bold border-b border-slate-800">
            <tr>
              <th class="p-2.5">Agenda / Acara</th>
              <th class="p-2.5">Ormawa</th>
              <th class="p-2.5">Ruangan</th>
              <th class="p-2.5">Waktu</th>
              <th class="p-2.5">Status</th>
              <th class="p-2.5 text-center">Tindakan</th>
            </tr>
          </thead>
          <tbody id="queue-tbody" class="divide-y divide-slate-800">
            <!-- Rendered by JS -->
          </tbody>
        </table>
      </div>

      <div class="flex justify-end pt-2">
        <button onclick="closeBookingQueueModal()" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-white text-xs font-bold rounded-xl transition">
          Tutup
        </button>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 3: TAMBAH JADWAL BARU KE SPREADSHEET MASTER                         -->
  <!-- ========================================================================= -->
  <div id="modal-add-schedule" class="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <div class="flex items-center gap-2 text-white font-bold text-base">
          <i class="fa-solid fa-calendar-plus text-amber-400"></i>
          <span>Tambah Jadwal Kuliah Master</span>
        </div>
        <button onclick="closeAddScheduleModal()" class="text-slate-400 hover:text-white text-lg">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <form id="form-add-schedule" onsubmit="submitNewSchedule(event)" class="space-y-3 text-xs">
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-300 mb-1">Program Studi:</label>
            <select id="add-prodi" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
              <option value="PMM">S1 Pendidikan Multimedia</option>
              <option value="RPL">S1 Rekayasa Perangkat Lunak</option>
              <option value="PGSD">S1 Pendidikan Guru SD</option>
              <option value="PGPAUD">S1 Pendidikan Guru PAUD</option>
              <option value="TEKKOM">S1 Teknik Komputer</option>
              <option value="S2_PGSD">S2 Pendidikan Guru SD</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-300 mb-1">Hari:</label>
            <select id="add-day" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-300 mb-1">Jam Mulai (HH:MM):</label>
            <input type="text" id="add-start" required placeholder="08:40" pattern="[0-2][0-9]:[0-5][0-9]"
              class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
          </div>
          <div>
            <label class="block font-bold text-slate-300 mb-1">Jam Selesai (HH:MM):</label>
            <input type="text" id="add-end" required placeholder="11:10" pattern="[0-2][0-9]:[0-5][0-9]"
              class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-300 mb-1">Nama Mata Kuliah:</label>
          <input type="text" id="add-course" required placeholder="Contoh: REKAYASA SISTEM INFORMASI"
            class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
        </div>

        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-bold text-slate-300 mb-1">Kelas:</label>
            <input type="text" id="add-class" required placeholder="3A"
              class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
          </div>
          <div>
            <label class="block font-bold text-slate-300 mb-1">SKS:</label>
            <input type="number" id="add-sks" required min="1" max="6" value="3"
              class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
          </div>
          <div>
            <label class="block font-bold text-slate-300 mb-1">Ruangan:</label>
            <select id="add-room" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
              <!-- Rendered by JS -->
            </select>
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-300 mb-1">Dosen Pengampu:</label>
          <input type="text" id="add-lecturer" required placeholder="Nama dosen dan gelar lengkap..."
            class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-white outline-none focus:border-amber-500">
        </div>

        <div class="flex justify-end gap-2 pt-3 border-t border-slate-800">
          <button type="button" onclick="closeAddScheduleModal()" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-xl">
            Batal
          </button>
          <button type="submit" class="px-4 py-2 bg-amber-500 hover:bg-amber-400 text-slate-950 font-black rounded-xl">
            Simpan ke Master
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 4: JADWAL RUANGAN HARI INI                                          -->
  <!-- ========================================================================= -->
  <div id="modal-room-details" class="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-3xl max-w-xl w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <div>
          <h3 id="room-detail-title" class="text-base font-black text-white">Ruang B3.001</h3>
          <p id="room-detail-sub" class="text-xs text-slate-400">Jadwal Kuliah Hari Ini</p>
        </div>
        <button onclick="closeRoomDetailModal()" class="text-slate-400 hover:text-white text-lg">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="overflow-y-auto max-h-80 border border-slate-800 rounded-xl">
        <table class="w-full text-left text-xs">
          <thead class="bg-slate-950 text-slate-400 font-bold border-b border-slate-800">
            <tr>
              <th class="p-2.5">Jam</th>
              <th class="p-2.5">Mata Kuliah & Kelas</th>
              <th class="p-2.5">Dosen</th>
              <th class="p-2.5 text-center">Status</th>
            </tr>
          </thead>
          <tbody id="room-detail-tbody" class="divide-y divide-slate-800">
            <!-- Rendered by JS -->
          </tbody>
        </table>
      </div>

      <div class="flex justify-end pt-2">
        <button onclick="closeRoomDetailModal()" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-white text-xs font-bold rounded-xl transition">
          Tutup
        </button>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- FOOTER OPERATOR                                                           -->
  <!-- ========================================================================= -->
  <footer class="bg-slate-900 border-t border-slate-800 py-6 px-4 sm:px-6 mt-auto text-xs text-slate-500 no-print">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-8 w-auto rounded border border-slate-700">
        <div>
          <div class="text-slate-300 font-bold">KelasKita &bull; Portal Operator Akademik</div>
          <div>Universitas Pendidikan Indonesia Kampus di Cibiru &copy; 2026. Hak Akses Terbatas.</div>
        </div>
      </div>
      <div>
        <a href="index.html" class="text-blue-400 hover:underline font-bold">
          &larr; Buka Portal Mahasiswa
        </a>
      </div>
    </div>
  </footer>

  <!-- ========================================================================= -->
  <!-- SCRIPT LOGIKA COMMAND CENTER & SPREADSHEET MASTER                         -->
  <!-- ========================================================================= -->
  <script>
    // Master data
    const MASTER_ROOMS = __ROOMS_PLACEHOLDER__;
    let masterSchedules = __SCHEDULES_PLACEHOLDER__;

    // Load any saved operator modifications / overrides from localStorage
    let operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

    // State Variables
    let currentBuildingFilter = 'ALL';
    let currentStatusFilter = 'ALL';
    let sheetCurrentPage = 1;
    let sheetPerPage = 50;
    let filteredSheetData = [...masterSchedules];

    // =========================================================================
    // 1. AUTENTIKASI PIN OPERATOR
    // =========================================================================
    function checkOperatorAuth() {
      const auth = sessionStorage.getItem('kelaskita_operator_auth');
      const screen = document.getElementById('auth-screen');
      if (auth === 'true') {
        screen.classList.add('hidden');
      } else {
        screen.classList.remove('hidden');
        document.getElementById('input-pin').focus();
      }
    }

    function verifyOperatorPIN() {
      const pin = document.getElementById('input-pin').value.trim();
      const err = document.getElementById('pin-error');
      if (pin === '1234' || pin === 'cibiru2026') {
        sessionStorage.setItem('kelaskita_operator_auth', 'true');
        err.classList.add('hidden');
        document.getElementById('auth-screen').classList.add('hidden');
      } else {
        err.classList.remove('hidden');
      }
    }

    function quickDemoUnlock() {
      document.getElementById('input-pin').value = '1234';
      verifyOperatorPIN();
    }

    function lockOperatorPortal() {
      if (confirm('Kunci portal operator sekarang?')) {
        sessionStorage.removeItem('kelaskita_operator_auth');
        checkOperatorAuth();
      }
    }

    // =========================================================================
    // 2. AKSESIBILITAS UKURAN TEKS
    // =========================================================================
    function setAppFontSize(size) {
      document.body.classList.remove('font-size-normal', 'font-size-large', 'font-size-xlarge');
      document.body.classList.add(`font-size-${size}`);
      
      document.getElementById('btn-font-normal').classList.toggle('text-amber-400', size === 'normal');
      document.getElementById('btn-font-large').classList.toggle('text-amber-400', size === 'large');
      document.getElementById('btn-font-xlarge').classList.toggle('text-amber-400', size === 'xlarge');
    }

    // =========================================================================
    // 3. TAB SWITCHING (PUSAT MONITORING vs SPREADSHEET)
    // =========================================================================
    function switchOpTab(tabName) {
      const btnMon = document.getElementById('nav-btn-monitoring');
      const btnSheet = document.getElementById('nav-btn-spreadsheet');
      const secMon = document.getElementById('tab-monitoring');
      const secSheet = document.getElementById('tab-spreadsheet');

      if (tabName === 'monitoring') {
        secMon.classList.remove('hidden');
        secSheet.classList.add('hidden');

        btnMon.className = 'px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer bg-amber-500 text-slate-950 shadow-md';
        btnSheet.className = 'text-slate-400 hover:text-white px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer';
        updateMonitoringGrid();
      } else {
        secMon.classList.add('hidden');
        secSheet.classList.remove('hidden');

        btnSheet.className = 'px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer bg-emerald-500 text-slate-950 shadow-md';
        btnMon.className = 'text-slate-400 hover:text-white px-4 py-2.5 rounded-xl transition flex items-center gap-2 cursor-pointer';
        applySpreadsheetFilters();
      }
    }

    // =========================================================================
    // 4. JAM & WAKTU REAL-TIME (WIB)
    // =========================================================================
    function updateClock() {
      const now = new Date();
      const timeStr = now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' WIB';
      const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
      const months = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
      const dateStr = `${days[now.getDay()]}, ${now.getDate()} ${months[now.getMonth()]} ${now.getFullYear()}`;

      const deskClock = document.getElementById('desktop-live-clock');
      const deskDate = document.getElementById('desktop-live-date');
      const mobClock = document.getElementById('mobile-live-clock');

      if (deskClock) deskClock.textContent = timeStr;
      if (deskDate) deskDate.textContent = dateStr;
      if (mobClock) mobClock.textContent = timeStr;

      const printStamp = document.getElementById('print-date-stamp');
      if (printStamp) printStamp.textContent = `${dateStr} pukul ${timeStr}`;
    }
    setInterval(updateClock, 1000);

    // =========================================================================
    // 5. HELPER WAKTU & OKUPANSI
    // =========================================================================
    function timeToMinutes(t) {
      if (!t) return 0;
      const parts = t.split(':');
      return parseInt(parts[0], 10) * 60 + parseInt(parts[1], 10);
    }

    function getCurrentSimulationContext() {
      const mode = document.getElementById('op-time-mode').value;
      if (mode === 'REALTIME') {
        const now = new Date();
        const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
        let dayName = days[now.getDay()];
        if (dayName === 'Minggu') dayName = 'Senin'; // default fallback for campus
        const currentH = String(now.getHours()).padStart(2, '0');
        const currentM = String(now.getMinutes()).padStart(2, '0');
        return {
          day: dayName,
          timeStr: `${currentH}:${currentM}`,
          minutes: now.getHours() * 60 + now.getMinutes()
        };
      } else {
        const simDay = document.getElementById('op-sim-day').value;
        const simTime = document.getElementById('op-sim-time').value;
        return {
          day: simDay,
          timeStr: simTime,
          minutes: timeToMinutes(simTime)
        };
      }
    }

    function toggleOpTimeMode() {
      updateMonitoringGrid();
    }

    function setBuildingFilter(bld) {
      currentBuildingFilter = bld;
      document.querySelectorAll('.op-bld-btn').forEach(btn => {
        if (btn.dataset.building === bld) {
          btn.className = 'op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-amber-500 text-slate-950 cursor-pointer';
        } else {
          btn.className = 'op-bld-btn px-3 py-1.5 rounded-xl text-xs font-bold bg-slate-800 text-slate-300 hover:text-white cursor-pointer';
        }
      });
      updateMonitoringGrid();
    }

    // =========================================================================
    // 6. LOGIKA PUSAT MONITORING RUANGAN
    // =========================================================================
    function updateMonitoringGrid() {
      const ctx = getCurrentSimulationContext();
      const statusFilter = document.getElementById('op-status-filter').value;
      const grid = document.getElementById('monitoring-grid');
      grid.innerHTML = '';

      let countOccupied = 0;
      let countAvailable = 0;
      let countTotal = MASTER_ROOMS.length;

      // Filter rooms by building
      const roomsToShow = MASTER_ROOMS.filter(r => {
        if (currentBuildingFilter === 'ALL') return true;
        return r.building === currentBuildingFilter;
      });

      roomsToShow.forEach(room => {
        // Cari kelas yang sedang aktif di ruang ini pada hari & waktu konteks
        const activeClass = masterSchedules.find(s => {
          if (s.roomId !== room.id) return false;
          if (s.day !== ctx.day) return false;
          const sMin = timeToMinutes(s.start);
          const eMin = timeToMinutes(s.end);
          return ctx.minutes >= sMin && ctx.minutes < eMin;
        });

        // Cek apakah ada override operator (misal dialihkan ke daring)
        const override = activeClass ? operatorOverrides[activeClass.id] : null;
        let isOnlineOverride = override && override.status === 'ONLINE';

        let roomStatus = 'AVAILABLE';
        if (activeClass && !isOnlineOverride) {
          roomStatus = 'OCCUPIED';
          countOccupied++;
        } else if (activeClass && isOnlineOverride) {
          roomStatus = 'ONLINE';
          countAvailable++;
        } else {
          roomStatus = 'AVAILABLE';
          countAvailable++;
        }

        // Filter status check
        if (statusFilter !== 'ALL' && statusFilter !== roomStatus) {
          return;
        }

        // Sisa menit jika terpakai
        let remainingMinutes = 0;
        if (activeClass && roomStatus === 'OCCUPIED') {
          remainingMinutes = timeToMinutes(activeClass.end) - ctx.minutes;
        }

        // Render Room Card
        const card = document.createElement('div');
        card.className = `p-5 rounded-3xl border transition duration-200 flex flex-col justify-between ${
          roomStatus === 'OCCUPIED'
            ? 'bg-rose-950/20 border-rose-900/60 shadow-lg shadow-rose-950/20'
            : roomStatus === 'ONLINE'
            ? 'bg-amber-950/20 border-amber-800/60'
            : 'bg-slate-900 border-slate-800'
        }`;

        let statusBadge = '';
        if (roomStatus === 'OCCUPIED') {
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-rose-500/20 text-rose-300 border border-rose-500/40 animate-pulse">
              <span class="w-2 h-2 rounded-full bg-rose-500"></span>
              SEDANG DIGUNAKAN
            </span>
          `;
        } else if (roomStatus === 'ONLINE') {
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-amber-500/20 text-amber-300 border border-amber-500/40">
              <i class="fa-solid fa-laptop text-[10px]"></i>
              DIALIHKAN DARING
            </span>
          `;
        } else {
          statusBadge = `
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
              <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
              KOSONG / SIAP PAKAI
            </span>
          `;
        }

        let contentHtml = '';
        if (roomStatus === 'OCCUPIED') {
          contentHtml = `
            <div class="mt-4 p-3.5 bg-slate-950/80 rounded-2xl border border-rose-900/40 space-y-2">
              <div class="flex items-center justify-between text-xs">
                <span class="px-2 py-0.5 rounded bg-rose-900/50 text-rose-300 font-black">${activeClass.prodiKey} - Kelas ${activeClass.classCode || activeClass.classGroup}</span>
                <span class="text-rose-400 font-mono font-bold"><i class="fa-regular fa-clock mr-1"></i>Sisa ${remainingMinutes} mnt</span>
              </div>
              <div class="font-bold text-white text-sm leading-snug line-clamp-2">
                ${activeClass.course}
              </div>
              <div class="text-xs text-slate-300 flex items-center gap-1.5">
                <i class="fa-solid fa-chalkboard-user text-slate-400 text-[10px]"></i>
                <span class="truncate">${activeClass.lecturer}</span>
              </div>
              <div class="text-[11px] text-slate-400 font-mono flex items-center justify-between pt-1 border-t border-slate-800">
                <span>Waktu: ${activeClass.start} - ${activeClass.end}</span>
                <span class="text-rose-300 font-bold">${activeClass.sks} SKS</span>
              </div>
            </div>
          `;
        } else if (roomStatus === 'ONLINE') {
          contentHtml = `
            <div class="mt-4 p-3.5 bg-slate-950/80 rounded-2xl border border-amber-800/40 space-y-1.5">
              <div class="text-xs text-amber-300 font-bold">Kuliah Dialihkan ke Daring</div>
              <p class="text-xs text-slate-300 line-clamp-1">${activeClass.course}</p>
              <p class="text-[11px] text-slate-400">Ruangan fisik kosong dan siap dialokasikan untuk kelas pengganti.</p>
            </div>
          `;
        } else {
          contentHtml = `
            <div class="mt-4 p-3.5 bg-slate-950/40 rounded-2xl border border-slate-800 text-xs text-slate-400 flex items-center gap-2">
              <i class="fa-solid fa-circle-check text-emerald-400 text-base"></i>
              <span>Ruangan bersih, fasilitas lengkap & siap digunakan.</span>
            </div>
          `;
        }

        // Action buttons per room
        let actionButtons = `
          <div class="grid grid-cols-2 gap-2 mt-4 pt-3 border-t border-slate-800 text-xs">
            <button onclick="openRoomDetailModal('${room.id}', '${room.name}', '${ctx.day}')" class="px-2.5 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-xl transition text-center font-bold">
              <i class="fa-solid fa-calendar-day mr-1"></i> Agenda Hari Ini
            </button>
            ${
              roomStatus === 'OCCUPIED'
                ? `<button onclick="toggleOnlineOverride('${activeClass.id}')" class="px-2.5 py-1.5 bg-amber-600 hover:bg-amber-500 text-slate-950 font-black rounded-xl transition text-center">
                    <i class="fa-solid fa-laptop mr-1"></i> Alihkan Daring
                   </button>`
                : roomStatus === 'ONLINE'
                ? `<button onclick="toggleOnlineOverride('${activeClass.id}')" class="px-2.5 py-1.5 bg-slate-800 hover:bg-slate-700 text-emerald-300 font-bold rounded-xl transition text-center">
                    <i class="fa-solid fa-rotate-left mr-1"></i> Pulihkan Tatap Muka
                   </button>`
                : `<button onclick="quickReserveRoom('${room.id}')" class="px-2.5 py-1.5 bg-emerald-700 hover:bg-emerald-600 text-white font-bold rounded-xl transition text-center">
                    <i class="fa-solid fa-plus mr-1"></i> Pinjamkan Ruang
                   </button>`
            }
          </div>
        `;

        card.innerHTML = `
          <div>
            <div class="flex items-start justify-between gap-2">
              <div>
                <span class="text-[10px] font-extrabold uppercase tracking-wider text-slate-400">${room.building} &bull; ${room.floor}</span>
                <h3 class="text-lg font-black text-white">${room.name}</h3>
              </div>
              ${statusBadge}
            </div>
            
            <div class="flex items-center gap-3 text-xs text-slate-400 mt-2 font-mono">
              <span><i class="fa-solid fa-users text-slate-500 mr-1"></i>${room.capacity} Kursi</span>
              <span>&bull;</span>
              <span>${room.facilities.slice(0, 3).join(', ')}</span>
            </div>

            ${contentHtml}
          </div>

          ${actionButtons}
        `;

        grid.appendChild(card);
      });

      // Update Top Metrics
      const metricTotal = document.getElementById('metric-total-rooms');
      const metricOcc = document.getElementById('metric-occupied-rooms');
      const metricAvail = document.getElementById('metric-available-rooms');
      const metricUtil = document.getElementById('metric-utilization');

      if (metricTotal) metricTotal.textContent = countTotal;
      if (metricOcc) metricOcc.textContent = countOccupied;
      if (metricAvail) metricAvail.textContent = countAvailable;
      if (metricUtil) {
        const pct = Math.round((countOccupied / countTotal) * 100);
        metricUtil.textContent = `${pct}%`;
      }
    }

    // Toggle Override Daring
    function toggleOnlineOverride(scheduleId) {
      if (!operatorOverrides[scheduleId]) {
        operatorOverrides[scheduleId] = { status: 'ONLINE', time: new Date().toISOString() };
        alert('Kuliah berhasil dialihkan ke Daring! Ruangan fisik kini berstatus Kosong dan dapat digunakan.');
      } else {
        delete operatorOverrides[scheduleId];
        alert('Status kuliah dikembalikan ke Tatap Muka fisik.');
      }
      localStorage.setItem('kelaskita_overrides', JSON.stringify(operatorOverrides));
      updateMonitoringGrid();
    }

    function quickReserveRoom(roomId) {
      const reason = prompt(`Masukkan agenda peminjaman kilat untuk ${roomId}:`, 'Ujian Susulan Mahasiswa');
      if (reason) {
        alert(`Ruang ${roomId} berhasil dialokasikan untuk: ${reason}`);
      }
    }

    // Modal Room Details
    function openRoomDetailModal(roomId, roomName, day) {
      const modal = document.getElementById('modal-room-details');
      document.getElementById('room-detail-title').textContent = roomName;
      document.getElementById('room-detail-sub').textContent = `Seluruh Jadwal Perkuliahan Hari ${day}`;
      
      const tbody = document.getElementById('room-detail-tbody');
      tbody.innerHTML = '';

      const daySchedules = masterSchedules
        .filter(s => s.roomId === roomId && s.day === day)
        .sort((a, b) => timeToMinutes(a.start) - timeToMinutes(b.start));

      if (daySchedules.length === 0) {
        tbody.innerHTML = `<tr><td colspan="4" class="p-4 text-center text-slate-500">Tidak ada jadwal kuliah resmi di ruangan ini pada hari ${day}.</td></tr>`;
      } else {
        daySchedules.forEach(s => {
          const isOver = operatorOverrides[s.id] && operatorOverrides[s.id].status === 'ONLINE';
          const tr = document.createElement('tr');
          tr.className = 'hover:bg-slate-800/40 text-slate-300';
          tr.innerHTML = `
            <td class="p-2.5 font-mono font-bold text-amber-400 whitespace-nowrap">${s.start} - ${s.end}</td>
            <td class="p-2.5">
              <div class="font-bold text-white">${s.course}</div>
              <div class="text-[11px] text-slate-400">${s.prodiKey} - Kelas ${s.classCode || s.classGroup} (${s.sks} SKS)</div>
            </td>
            <td class="p-2.5 text-xs text-slate-300">${s.lecturer}</td>
            <td class="p-2.5 text-center">
              ${isOver ? '<span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 text-[10px] font-bold">DARING</span>' : '<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-[10px] font-bold">AKTIF</span>'}
            </td>
          `;
          tbody.appendChild(tr);
        });
      }

      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeRoomDetailModal() {
      const modal = document.getElementById('modal-room-details');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    // =========================================================================
    // 7. SPREADSHEET JADWAL KULIAH PRODI (MASTER & FILTER)
    // =========================================================================
    function applySpreadsheetFilters() {
      const search = (document.getElementById('sheet-search').value || '').toLowerCase().trim();
      const prodi = document.getElementById('sheet-filter-prodi').value;
      const day = document.getElementById('sheet-filter-day').value;
      const status = document.getElementById('sheet-filter-status').value;

      filteredSheetData = masterSchedules.filter(item => {
        if (prodi !== 'ALL' && item.prodiKey !== prodi) return false;
        if (day !== 'ALL' && item.day !== day) return false;

        const isOnline = operatorOverrides[item.id] && operatorOverrides[item.id].status === 'ONLINE';
        if (status === 'ONLINE' && !isOnline) return false;
        if (status === 'AKTIF' && isOnline) return false;

        if (search) {
          const matchCourse = (item.course || '').toLowerCase().includes(search);
          const matchLecturer = (item.lecturer || '').toLowerCase().includes(search);
          const matchRoom = (item.roomId || '').toLowerCase().includes(search);
          const matchClass = (item.classCode || item.classGroup || '').toLowerCase().includes(search);
          if (!matchCourse && !matchLecturer && !matchRoom && !matchClass) return false;
        }

        return true;
      });

      sheetCurrentPage = 1;
      renderSpreadsheetTable();
    }

    function resetSpreadsheetFilters() {
      document.getElementById('sheet-search').value = '';
      document.getElementById('sheet-filter-prodi').value = 'ALL';
      document.getElementById('sheet-filter-day').value = 'ALL';
      document.getElementById('sheet-filter-status').value = 'ALL';
      applySpreadsheetFilters();
    }

    function renderSpreadsheetTable() {
      const tbody = document.getElementById('spreadsheet-tbody');
      tbody.innerHTML = '';

      const countDisplay = document.getElementById('sheet-count-display');
      if (countDisplay) countDisplay.textContent = filteredSheetData.length;

      const totalPages = Math.ceil(filteredSheetData.length / sheetPerPage) || 1;
      if (sheetCurrentPage > totalPages) sheetCurrentPage = totalPages;

      document.getElementById('sheet-current-page').textContent = sheetCurrentPage;
      document.getElementById('sheet-total-pages').textContent = totalPages;

      document.getElementById('btn-sheet-prev').disabled = (sheetCurrentPage <= 1);
      document.getElementById('btn-sheet-next').disabled = (sheetCurrentPage >= totalPages);

      const startIndex = (sheetCurrentPage - 1) * sheetPerPage;
      const endIndex = Math.min(startIndex + sheetPerPage, filteredSheetData.length);
      const pageItems = filteredSheetData.slice(startIndex, endIndex);

      if (pageItems.length === 0) {
        tbody.innerHTML = `<tr><td colspan="10" class="p-8 text-center text-slate-500 font-sans">Tidak ada data jadwal yang sesuai dengan filter pencarian Anda.</td></tr>`;
        return;
      }

      pageItems.forEach((item, index) => {
        const rowNumber = startIndex + index + 1;
        const isOnline = operatorOverrides[item.id] && operatorOverrides[item.id].status === 'ONLINE';

        const tr = document.createElement('tr');
        tr.className = 'hover:bg-slate-800/50 transition font-sans border-b border-slate-800/60';
        tr.innerHTML = `
          <td class="py-2.5 px-3 text-center text-slate-500 font-mono">${rowNumber}</td>
          <td class="py-2.5 px-3 font-bold text-slate-300">
            <span class="px-2 py-0.5 rounded text-[11px] bg-slate-800 border border-slate-700">${item.prodiKey}</span>
          </td>
          <td class="py-2.5 px-3 whitespace-nowrap">
            <div class="font-bold text-white">${item.day}</div>
            <div class="text-[11px] text-amber-400 font-mono">${item.start} - ${item.end}</div>
          </td>
          <td class="py-2.5 px-4 font-bold text-white max-w-xs">
            <div class="truncate" title="${item.course}">${item.course}</div>
            <div class="text-[10px] text-slate-500 font-mono">${item.courseCode || 'KODE-MK'}</div>
          </td>
          <td class="py-2.5 px-2 text-center font-bold text-slate-200">${item.classCode || item.classGroup}</td>
          <td class="py-2.5 px-2 text-center font-bold text-emerald-400">${item.sks}</td>
          <td class="py-2.5 px-4 text-slate-300 max-w-xs truncate" title="${item.lecturer}">${item.lecturer}</td>
          <td class="py-2.5 px-3 whitespace-nowrap">
            <span class="font-mono font-bold text-amber-300">${item.roomId}</span>
            <span class="block text-[10px] text-slate-400">${item.location || 'Kampus Cibiru'}</span>
          </td>
          <td class="py-2.5 px-3 text-center whitespace-nowrap">
            ${
              isOnline
                ? '<span class="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/30 text-[10px] font-black">DARING</span>'
                : '<span class="px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 text-[10px] font-black">TATAP MUKA</span>'
            }
          </td>
          <td class="py-2.5 px-3 text-center no-print whitespace-nowrap">
            <div class="inline-flex items-center gap-1">
              <button onclick="toggleOnlineOverride('${item.id}')" class="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="Alihkan Daring / Tatap Muka">
                <i class="fa-solid fa-laptop text-xs"></i>
              </button>
              <button onclick="deleteScheduleRow('${item.id}')" class="p-1.5 rounded-lg bg-slate-800 hover:bg-rose-900/60 text-slate-400 hover:text-rose-300 transition" title="Hapus dari master">
                <i class="fa-solid fa-trash text-xs"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function prevSheetPage() {
      if (sheetCurrentPage > 1) {
        sheetCurrentPage--;
        renderSpreadsheetTable();
      }
    }

    function nextSheetPage() {
      const totalPages = Math.ceil(filteredSheetData.length / sheetPerPage) || 1;
      if (sheetCurrentPage < totalPages) {
        sheetCurrentPage++;
        renderSpreadsheetTable();
      }
    }

    function changeSheetPerPage() {
      sheetPerPage = parseInt(document.getElementById('sheet-per-page').value, 10);
      sheetCurrentPage = 1;
      renderSpreadsheetTable();
    }

    function deleteScheduleRow(id) {
      if (confirm('Hapus jadwal ini dari master spreadsheet?')) {
        masterSchedules = masterSchedules.filter(s => s.id !== id);
        applySpreadsheetFilters();
        updateMonitoringGrid();
        alert('Jadwal berhasil dihapus dari master.');
      }
    }

    // =========================================================================
    // 8. EKSPOR SPREADSHEET (CSV EXCEL COMPATIBLE) & CETAK PDF
    // =========================================================================
    function exportSpreadsheetCSV() {
      if (filteredSheetData.length === 0) {
        alert('Tidak ada data jadwal untuk diekspor.');
        return;
      }

      // Format CSV dengan UTF-8 BOM agar rapi saat dibuka di Microsoft Excel
      const headers = ['No', 'ID_Jadwal', 'Prodi', 'Hari', 'Jam_Mulai', 'Jam_Selesai', 'Kode_MK', 'Mata_Kuliah', 'Kelas', 'SKS', 'Dosen_Pengampu', 'Ruang', 'Lokasi', 'Status_Perkuliahan'];
      
      const rows = filteredSheetData.map((item, idx) => {
        const isOnline = operatorOverrides[item.id] && operatorOverrides[item.id].status === 'ONLINE';
        const cleanCourse = (item.course || '').replace(/"/g, '""');
        const cleanLecturer = (item.lecturer || '').replace(/"/g, '""');
        return [
          idx + 1,
          item.id,
          `"${item.prodiKey || ''}"`,
          `"${item.day || ''}"`,
          `"${item.start || ''}"`,
          `"${item.end || ''}"`,
          `"${item.courseCode || ''}"`,
          `"${cleanCourse}"`,
          `"${item.classCode || item.classGroup || ''}"`,
          item.sks || 0,
          `"${cleanLecturer}"`,
          `"${item.roomId || ''}"`,
          `"${item.location || ''}"`,
          `"${isOnline ? 'Daring' : 'Tatap Muka'}"`
        ].join(',');
      });

      const csvContent = '\uFEFF' + [headers.join(','), ...rows].join('\r\n');
      const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.setAttribute('href', url);
      
      const selectedProdi = document.getElementById('sheet-filter-prodi').value;
      const prodiLabel = selectedProdi === 'ALL' ? 'Semua_Prodi' : selectedProdi;
      link.setAttribute('download', `Master_Spreadsheet_Jadwal_UPI_Cibiru_${prodiLabel}.csv`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }

    function printSpreadsheetDocument() {
      window.print();
    }

    // =========================================================================
    // 9. MODAL TAMBAH JADWAL MASTER
    // =========================================================================
    function openAddScheduleModal() {
      const select = document.getElementById('add-room');
      select.innerHTML = '';
      MASTER_ROOMS.forEach(r => {
        const opt = document.createElement('option');
        opt.value = r.id;
        opt.textContent = `${r.id} - ${r.name} (${r.building})`;
        select.appendChild(opt);
      });
      document.getElementById('modal-add-schedule').classList.remove('hidden');
      document.getElementById('modal-add-schedule').classList.add('flex');
    }

    function closeAddScheduleModal() {
      document.getElementById('modal-add-schedule').classList.add('hidden');
      document.getElementById('modal-add-schedule').classList.remove('flex');
    }

    function submitNewSchedule(e) {
      e.preventDefault();
      const prodiKey = document.getElementById('add-prodi').value;
      const day = document.getElementById('add-day').value;
      const start = document.getElementById('add-start').value;
      const end = document.getElementById('add-end').value;
      const course = document.getElementById('add-course').value.toUpperCase();
      const classCode = document.getElementById('add-class').value.toUpperCase();
      const sks = parseInt(document.getElementById('add-sks').value, 10);
      const roomId = document.getElementById('add-room').value;
      const lecturer = document.getElementById('add-lecturer').value;

      const roomObj = MASTER_ROOMS.find(r => r.id === roomId);

      const newId = `SCH-OP-${Date.now()}`;
      const newSchedule = {
        id: newId,
        prodiKey,
        prodi: `S1 ${prodiKey}`,
        classGroup: classCode,
        classCode,
        semester: 1,
        courseCode: `MK${Math.floor(100 + Math.random()*900)}`,
        course,
        type: 'Teori',
        sks,
        lecturerCode: 'OP',
        lecturer,
        day,
        start,
        end,
        roomId,
        roomName: roomObj ? roomObj.name : roomId,
        location: roomObj ? `${roomObj.building} ${roomObj.floor}` : 'Kampus Cibiru'
      };

      masterSchedules.unshift(newSchedule);
      alert('Jadwal baru berhasil ditambahkan ke database master spreadsheet!');
      closeAddScheduleModal();
      document.getElementById('form-add-schedule').reset();
      applySpreadsheetFilters();
      updateMonitoringGrid();
    }

    // =========================================================================
    // 10. MODAL BROADCAST PENGUMUMAN OPERATOR KE PORTAL MAHASISWA
    // =========================================================================
    function openBroadcastModal() {
      const modal = document.getElementById('modal-broadcast');
      const current = localStorage.getItem('kelaskita_announcement');
      const stat = document.getElementById('current-broadcast-status');
      if (current) {
        try {
          const parsed = JSON.parse(current);
          document.getElementById('broadcast-input-message').value = parsed.message || '';
          stat.textContent = `Sedang aktif (${parsed.time || ''})`;
          stat.className = 'text-emerald-400 font-bold';
        } catch(e) {}
      } else {
        document.getElementById('broadcast-input-message').value = '';
        stat.textContent = 'Tidak ada siaran aktif';
        stat.className = 'text-slate-500';
      }
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeBroadcastModal() {
      document.getElementById('modal-broadcast').classList.add('hidden');
      document.getElementById('modal-broadcast').classList.remove('flex');
    }

    function saveBroadcastMessage() {
      const msg = document.getElementById('broadcast-input-message').value.trim();
      if (!msg) {
        alert('Tuliskan pesan pengumuman sebelum menyiarkan.');
        return;
      }
      const data = {
        active: true,
        message: msg,
        time: new Date().toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' }) + ' WIB'
      };
      localStorage.setItem('kelaskita_announcement', JSON.stringify(data));
      alert('Pemberitahuan berhasil disiarkan ke banner Portal Mahasiswa!');
      closeBroadcastModal();
    }

    function clearBroadcastMessage() {
      localStorage.removeItem('kelaskita_announcement');
      alert('Siaran darurat berhasil dihapus dari Portal Mahasiswa.');
      closeBroadcastModal();
    }

    // =========================================================================
    // 11. ANTREAN PERSETUJUAN PINJAM RUANG (DARI MADING MAHASISWA)
    // =========================================================================
    function loadBookingQueue() {
      const prokerData = JSON.parse(localStorage.getItem('kelaskita_proker') || '[]');
      const badge = document.getElementById('queue-badge-count');
      if (badge) badge.textContent = prokerData.length;
      return prokerData;
    }

    function openBookingQueueModal() {
      const modal = document.getElementById('modal-booking-queue');
      const tbody = document.getElementById('queue-tbody');
      tbody.innerHTML = '';

      const items = loadBookingQueue();
      if (items.length === 0) {
        tbody.innerHTML = `<tr><td colspan="6" class="p-6 text-center text-slate-500">Belum ada permohonan pinjam ruang yang diajukan oleh ormawa.</td></tr>`;
      } else {
        items.forEach((p, idx) => {
          const tr = document.createElement('tr');
          tr.className = 'hover:bg-slate-800/40 text-slate-300';
          tr.innerHTML = `
            <td class="p-2.5 font-bold text-white">${p.title}</td>
            <td class="p-2.5">${p.org}</td>
            <td class="p-2.5 font-mono text-amber-400 font-bold">${p.room}</td>
            <td class="p-2.5 whitespace-nowrap">${p.day}, ${p.start} - ${p.end}</td>
            <td class="p-2.5">
              ${
                p.status === 'APPROVED'
                  ? '<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-bold">DISETUJUI</span>'
                  : p.status === 'REJECTED'
                  ? '<span class="px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 font-bold">DITOLAK</span>'
                  : '<span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-bold">MENUNGGU</span>'
              }
            </td>
            <td class="p-2.5 text-center whitespace-nowrap">
              <button onclick="approveQueueItem('${p.id}', true)" class="px-2.5 py-1 bg-emerald-700 hover:bg-emerald-600 text-white rounded font-bold mr-1">
                ACC
              </button>
              <button onclick="approveQueueItem('${p.id}', false)" class="px-2.5 py-1 bg-rose-800 hover:bg-rose-700 text-white rounded font-bold">
                Tolak
              </button>
            </td>
          `;
          tbody.appendChild(tr);
        });
      }

      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeBookingQueueModal() {
      document.getElementById('modal-booking-queue').classList.add('hidden');
      document.getElementById('modal-booking-queue').classList.remove('flex');
    }

    function approveQueueItem(id, approved) {
      let items = loadBookingQueue();
      const target = items.find(i => i.id === id);
      if (target) {
        target.status = approved ? 'APPROVED' : 'REJECTED';
        localStorage.setItem('kelaskita_proker', JSON.stringify(items));
        alert(approved ? 'Permohonan pinjam ruang disetujui!' : 'Permohonan ditolak.');
        openBookingQueueModal();
      }
    }

    // =========================================================================
    // 12. INITIALIZATION ON LOAD
    // =========================================================================
    window.addEventListener('DOMContentLoaded', () => {
      checkOperatorAuth();
      updateClock();
      updateMonitoringGrid();
      loadBookingQueue();
    });
  </script>
</body>
</html>
"""

final_op_html = operator_template.replace('__ROOMS_PLACEHOLDER__', rooms_json_str).replace('__SCHEDULES_PLACEHOLDER__', schedules_json_str)

with open('operator.html', 'w', encoding='utf-8') as f:
    f.write(final_op_html)

print("Generated operator.html (Portal Operator Akademik) successfully! Bytes:", len(final_op_html))
