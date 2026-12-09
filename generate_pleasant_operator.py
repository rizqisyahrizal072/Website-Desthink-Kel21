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
            'upi-dark': '#6b0000',
            'rose-soft': '#faf5f6',
            'rose-pill': '#ffe4e8'
          }
        }
      }
    }
  </script>

  <style>
    /* Styling scrollbar halus */
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #faf5f6; }
    ::-webkit-scrollbar-thumb { background: #fca5a5; border-radius: 9999px; }
    ::-webkit-scrollbar-thumb:hover { background: #ef4444; }

    /* Ukuran font dinamis */
    .font-size-normal { font-size: 100%; }
    .font-size-large { font-size: 112.5%; }
    .font-size-xlarge { font-size: 125%; }

    /* Cetak spreadsheet landscape resmi */
    @media print {
      body { background: white !important; color: black !important; font-size: 9pt !important; }
      header, nav, #accessibility-bar, .no-print, #auth-screen, .action-buttons { display: none !important; }
      #tab-spreadsheet { display: block !important; }
      #spreadsheet-table-container { max-height: none !important; overflow: visible !important; }
      table { border-collapse: collapse !important; width: 100% !important; }
      th, td { border: 1px solid #94a3b8 !important; padding: 4px 6px !important; color: black !important; }
      .print-header { display: block !important; }
    }
    .print-header { display: none; }
  </style>
</head>
<body class="bg-[#faf5f6] text-slate-800 min-h-screen flex flex-col font-sans font-size-normal selection:bg-rose-500 selection:text-white">

  <!-- ========================================================================= -->
  <!-- 0. GERBANG AUTENTIKASI PIN OPERATOR (MODAL KEAMANAN SIMPEL)               -->
  <!-- ========================================================================= -->
  <div id="auth-screen" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-md flex items-center justify-center p-4">
    <div class="bg-white border border-rose-100 rounded-3xl max-w-md w-full p-8 shadow-2xl space-y-6 text-center">
      <div class="w-16 h-16 rounded-full bg-rose-50 border border-rose-200 text-upi-red mx-auto flex items-center justify-center text-3xl shadow-sm">
        <i class="fa-solid fa-shield-halved"></i>
      </div>
      <div>
        <h2 class="text-2xl font-black text-slate-900 tracking-tight">Portal Operator Akademik</h2>
        <p class="text-xs text-slate-500 mt-1">UPI Kampus di Cibiru &bull; Verifikasi Hak Akses Staf</p>
      </div>

      <div class="bg-rose-50/70 p-3.5 rounded-2xl border border-rose-200 text-left space-y-1">
        <div class="flex items-center gap-2 text-xs font-bold text-upi-red uppercase tracking-wider">
          <i class="fa-solid fa-lock"></i> Akses Khusus Staf & Operator
        </div>
        <p class="text-xs text-slate-600 leading-relaxed">
          Kelola matriks 31 ruang, persetujuan permohonan pinjam kelas mahasiswa, dan unduh master spreadsheet.
        </p>
      </div>

      <!-- Input PIN -->
      <div class="space-y-2">
        <label for="input-pin" class="block text-xs font-bold text-slate-600 text-left">
          Masukkan PIN Keamanan Operator:
        </label>
        <input type="password" id="input-pin" maxlength="6" placeholder="Ketik 4 digit PIN..."
          class="w-full bg-white border-2 border-rose-200 focus:border-upi-red rounded-full px-4 py-3 text-center text-xl font-mono tracking-widest text-slate-900 outline-none transition"
          onkeypress="if(event.key==='Enter') verifyOperatorPIN()">
        <div id="pin-error" class="hidden text-xs font-bold text-rose-600 text-center">
          <i class="fa-solid fa-circle-exclamation"></i> PIN salah! Gunakan PIN default: 1234
        </div>
      </div>

      <div class="space-y-2 pt-1">
        <button onclick="verifyOperatorPIN()" class="w-full py-3 bg-upi-red hover:bg-rose-800 text-white font-bold rounded-full text-xs sm:text-sm transition shadow-md cursor-pointer flex items-center justify-center gap-2">
          <i class="fa-solid fa-unlock-keyhole"></i>
          <span>Buka Portal Operator</span>
        </button>

        <button onclick="quickDemoUnlock()" class="w-full py-2.5 bg-rose-50 hover:bg-rose-100 text-upi-red font-bold rounded-full text-xs transition border border-rose-200 cursor-pointer flex items-center justify-center gap-1.5" title="Gunakan PIN default 1234">
          <i class="fa-solid fa-key"></i>
          <span>Akses Cepat Pengujian (Default PIN: 1234)</span>
        </button>

        <a href="index.html" class="inline-block text-xs text-slate-500 hover:text-upi-red font-bold transition pt-2">
          &larr; Kembali ke Portal Mahasiswa
        </a>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 1. TOP BAR AKSESIBILITAS & IDENTITAS PETUGAS                               -->
  <!-- ========================================================================= -->
  <div id="accessibility-bar" class="bg-white/80 backdrop-blur-md border-b border-rose-100 text-slate-600 text-xs py-1.5 px-4 sm:px-6 no-print">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      
      <!-- Petugas Operator Aktif -->
      <div class="flex items-center gap-2">
        <span class="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-full text-[11px] font-black bg-emerald-50 text-emerald-800 border border-emerald-200">
          <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          OPERATOR TERVERIFIKASI
        </span>
        <span class="text-slate-300 hidden sm:inline">|</span>
        <span class="text-slate-700 font-bold hidden sm:inline">
          <i class="fa-solid fa-user-tie text-upi-red mr-1"></i> Budi Santoso, S.Kom (Sub-Bagian Sarpras & Akademik)
        </span>
      </div>

      <!-- Aksesibilitas & Navigasi Balik -->
      <div class="flex items-center gap-3">
        <!-- Ukuran Teks -->
        <div class="flex items-center gap-1 bg-rose-50 px-2 py-0.5 rounded-full border border-rose-200">
          <span class="text-[10px] uppercase font-bold text-slate-500 mr-1">Teks:</span>
          <button onclick="setAppFontSize('normal')" id="btn-font-normal" class="px-2 py-0.5 rounded-full font-black text-upi-red hover:bg-rose-200 transition" title="Ukuran Normal">A</button>
          <button onclick="setAppFontSize('large')" id="btn-font-large" class="px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 transition text-sm" title="Ukuran Lebih Besar">A+</button>
          <button onclick="setAppFontSize('xlarge')" id="btn-font-xlarge" class="px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 transition text-base" title="Ukuran Sangat Besar">A++</button>
        </div>

        <!-- Tombol Kembali ke Portal Mahasiswa -->
        <a href="index.html" class="inline-flex items-center gap-1.5 px-3.5 py-1 bg-rose-50 hover:bg-rose-100 text-upi-red border border-rose-200 font-bold rounded-full transition shadow-2xs">
          <i class="fa-solid fa-arrow-left"></i>
          <span>Portal Mahasiswa</span>
        </a>

        <!-- Logout / Kunci Portal -->
        <button onclick="lockOperatorPortal()" class="px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-full transition cursor-pointer" title="Kunci portal operator">
          <i class="fa-solid fa-lock text-xs"></i>
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- 2. NAVBAR UTAMA OPERATOR (2 TAB BESAR & SIMPEL)                           -->
  <!-- ========================================================================= -->
  <header class="sticky top-2 z-40 max-w-7xl mx-auto px-4 sm:px-6 w-full no-print pt-2">
    <nav class="bg-white/95 backdrop-blur-md border border-rose-100 rounded-full px-5 py-3 shadow-[0_8px_30px_rgb(153,0,0,0.06)] flex flex-col md:flex-row items-center justify-between gap-3">
      
      <!-- Logo & Judul Operator -->
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-full bg-rose-50 border border-rose-200 p-1 flex items-center justify-center overflow-hidden">
          <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-full w-full object-contain rounded-full">
        </div>
        <div>
          <div class="flex items-center gap-2">
            <span class="font-black text-slate-900 text-base">KelasKita</span>
            <span class="px-2 py-0.2 rounded-full text-[10px] font-black bg-upi-red text-white uppercase">Operator</span>
          </div>
          <p class="text-[11px] text-slate-500 font-medium">Pusat Kontrol Ruangan & Persetujuan Peminjaman</p>
        </div>
      </div>

      <!-- 2 Tab Utama Operator (Simpel & Jelas) -->
      <div class="flex items-center gap-1 bg-rose-50/70 p-1 rounded-full border border-rose-100 text-xs sm:text-sm font-bold shadow-inner">
        <!-- Tab 1: Pusat Kontrol & Persetujuan -->
        <button id="nav-btn-control" onclick="switchOpTab('control')" class="px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer bg-upi-red text-white shadow-md">
          <i class="fa-solid fa-sliders"></i>
          <span>Pusat Kontrol & Persetujuan</span>
          <span id="tab-badge-pending" class="px-2 py-0.2 rounded-full text-[10px] bg-white text-upi-red font-black">0</span>
        </button>

        <!-- Tab 2: Master Spreadsheet & Unduh Data -->
        <button id="nav-btn-sheet" onclick="switchOpTab('sheet')" class="px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer text-slate-600 hover:text-upi-red">
          <i class="fa-solid fa-table-cells text-emerald-600"></i>
          <span>Master Spreadsheet & Unduh</span>
          <span class="px-1.5 py-0.2 rounded-full text-[10px] bg-rose-200/60 text-slate-700 font-mono">562</span>
        </button>
      </div>

      <!-- Jam Digital WIB -->
      <div class="hidden lg:flex items-center gap-2 text-right">
        <div class="text-right">
          <div id="op-live-clock" class="text-sm font-mono font-black text-upi-red">00:00:00 WIB</div>
          <div id="op-live-date" class="text-[11px] text-slate-500 font-medium">Senin, 1 Januari 2026</div>
        </div>
      </div>

    </nav>
  </header>

  <!-- ========================================================================= -->
  <!-- KOP SURAT KHUSUS CETAK SPREADSHEET (PRINT ONLY)                           -->
  <!-- ========================================================================= -->
  <div class="print-header p-6 border-b-2 border-black">
    <div class="flex items-center gap-4">
      <img src="logo_kelaskita.jpg" class="h-14 w-auto rounded" alt="Logo">
      <div>
        <h1 class="text-lg font-bold uppercase text-black">Universitas Pendidikan Indonesia - Kampus di Cibiru</h1>
        <h2 class="text-sm font-semibold text-slate-700">Laporan Master Jadwal Perkuliahan & Penggunaan Ruang Semester Aktif</h2>
        <p class="text-xs text-slate-500">Dicetak melalui Portal Operator KelasKita &bull; Dokumen Resmi Akademik</p>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- KONTEN UTAMA OPERATOR (2 TAB BESAR)                                       -->
  <!-- ========================================================================= -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 space-y-6">

    <!-- ======================================================================= -->
    <!-- TAB 1: PUSAT KONTROL & PERSETUJUAN PEMINJAMAN RUANG                     -->
    <!-- ======================================================================= -->
    <section id="section-control" class="space-y-6">
      
      <!-- 4 Metrik Ringkas & Bersih -->
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
        
        <!-- Metrik 1: Ruang Siap Pakai -->
        <div class="bg-white rounded-3xl p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] flex items-center gap-4">
          <div class="w-12 h-12 rounded-2xl bg-emerald-50 text-emerald-600 flex items-center justify-center text-xl shadow-2xs">
            <i class="fa-solid fa-door-open"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-slate-900" id="metric-avail-rooms">24</div>
            <div class="text-xs text-slate-500 font-bold">Ruang Siap Pakai</div>
          </div>
        </div>

        <!-- Metrik 2: Ruang Sedang Digunakan -->
        <div class="bg-white rounded-3xl p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] flex items-center gap-4">
          <div class="w-12 h-12 rounded-2xl bg-rose-50 text-upi-red flex items-center justify-center text-xl shadow-2xs">
            <i class="fa-solid fa-chalkboard-user"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-upi-red" id="metric-occupied-rooms">7</div>
            <div class="text-xs text-slate-500 font-bold">Sedang Digunakan</div>
          </div>
        </div>

        <!-- Metrik 3: Pengajuan Masuk Butuh ACC -->
        <div class="bg-white rounded-3xl p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] flex items-center gap-4">
          <div class="w-12 h-12 rounded-2xl bg-amber-50 text-amber-600 flex items-center justify-center text-xl shadow-2xs">
            <i class="fa-solid fa-clipboard-question"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-amber-600" id="metric-pending-bookings">0</div>
            <div class="text-xs text-slate-500 font-bold">Pengajuan Butuh ACC</div>
          </div>
        </div>

        <!-- Metrik 4: Total Ruang Kampus -->
        <div class="bg-white rounded-3xl p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] flex items-center gap-4">
          <div class="w-12 h-12 rounded-2xl bg-slate-100 text-slate-700 flex items-center justify-center text-xl shadow-2xs">
            <i class="fa-solid fa-building-columns"></i>
          </div>
          <div>
            <div class="text-2xl font-black text-slate-900">31</div>
            <div class="text-xs text-slate-500 font-bold">Total Ruangan Kampus</div>
          </div>
        </div>

      </div>

      <!-- KOTAK BROADCAST PENGUMUMAN CEPAT KE MAHASISWA -->
      <div class="bg-white rounded-3xl p-5 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] space-y-3">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2 text-slate-900 font-bold text-sm">
            <i class="fa-solid fa-bullhorn text-upi-red"></i>
            <span>Broadcast Pengumuman Darurat ke Portal Mahasiswa</span>
          </div>
          <span id="broadcast-status-badge" class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-slate-100 text-slate-600">
            Tidak ada siaran aktif
          </span>
        </div>
        <div class="flex flex-col sm:flex-row gap-2">
          <input type="text" id="quick-broadcast-input" placeholder="Ketik pengumuman penting (misal: Lift Gedung B sedang perbaikan, perkuliahan Jumat daring...)"
            class="flex-1 bg-rose-50/60 border border-rose-200 rounded-full px-4 py-2.5 text-xs text-slate-800 outline-none focus:border-upi-red font-medium">
          <button onclick="publishQuickBroadcast()" class="px-5 py-2.5 rounded-full bg-upi-red hover:bg-rose-800 text-white font-bold text-xs transition shadow-xs cursor-pointer flex items-center justify-center gap-1.5 whitespace-nowrap">
            <i class="fa-solid fa-paper-plane"></i>
            <span>Siarkan ke Mahasiswa</span>
          </button>
          <button onclick="clearQuickBroadcast()" class="px-4 py-2.5 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 font-bold text-xs transition cursor-pointer whitespace-nowrap">
            Hapus Siaran
          </button>
        </div>
      </div>

      <!-- ===================================================================== -->
      <!-- ANTREAN PERSETUJUAN PINJAM RUANG MAHASISWA (LANGSUNG DI HALAMAN!)     -->
      <!-- ===================================================================== -->
      <div class="bg-white rounded-3xl p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] space-y-4">
        
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-rose-100 pb-4">
          <div class="space-y-0.5">
            <div class="flex items-center gap-2">
              <h2 class="text-lg font-black text-slate-900">Antrean Persetujuan Peminjaman Ruang</h2>
              <span id="booking-badge-count-live" class="px-2.5 py-0.5 rounded-full bg-rose-100 text-upi-red font-bold text-xs">
                0 Permohonan
              </span>
            </div>
            <p class="text-xs text-slate-500">
              Daftar permohonan pinjam ruang yang diajukan mahasiswa lewat tab Cari Ruang Kelas. Klik ACC untuk menyetujui.
            </p>
          </div>

          <!-- Filter Status Pengajuan -->
          <div class="flex items-center gap-1 bg-rose-50 p-1 rounded-full border border-rose-100 text-xs font-bold">
            <button onclick="filterOperatorBookings('ALL')" class="op-book-filter px-3 py-1 rounded-full bg-white text-upi-red shadow-xs" data-status="ALL">Semua</button>
            <button onclick="filterOperatorBookings('PENDING')" class="op-book-filter px-3 py-1 rounded-full text-slate-600 hover:text-upi-red" data-status="PENDING">Butuh ACC</button>
            <button onclick="filterOperatorBookings('APPROVED')" class="op-book-filter px-3 py-1 rounded-full text-slate-600 hover:text-upi-red" data-status="APPROVED">Disetujui</button>
            <button onclick="filterOperatorBookings('REJECTED')" class="op-book-filter px-3 py-1 rounded-full text-slate-600 hover:text-upi-red" data-status="REJECTED">Ditolak</button>
          </div>
        </div>

        <!-- Daftar Pengajuan Ruang Grid/Table -->
        <div id="operator-bookings-container" class="space-y-3">
          <!-- Rendered by JS -->
        </div>

      </div>

      <!-- ===================================================================== -->
      <!-- MONITORING 31 RUANGAN KAMPUS (SIMPEL & ENSIKLOPEDIS)                  -->
      <!-- ===================================================================== -->
      <div class="bg-white rounded-3xl p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] space-y-4">
        
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-rose-100 pb-4">
          <div>
            <h2 class="text-lg font-black text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-satellite-dish text-upi-red"></i>
              <span>Status 31 Ruangan Kampus Saat Ini</span>
            </h2>
            <p class="text-xs text-slate-500">
              Pantau okupansi kelas secara live. Gunakan tombol 'Alihkan Daring' jika dosen mengajar secara daring.
            </p>
          </div>

          <!-- Mode Waktu Simulasi Cepat -->
          <div class="flex items-center gap-2 text-xs">
            <select id="op-sim-day" onchange="renderOperatorRooms()" class="bg-rose-50 border border-rose-200 rounded-full px-3 py-1.5 font-bold text-slate-800 outline-none">
              <option value="REALTIME">Jam Nyata WIB</option>
              <option value="Senin">Simulasi: Senin</option>
              <option value="Selasa">Simulasi: Selasa</option>
              <option value="Rabu">Simulasi: Rabu</option>
              <option value="Kamis">Simulasi: Kamis</option>
              <option value="Jumat">Simulasi: Jumat</option>
              <option value="Sabtu">Simulasi: Sabtu</option>
            </select>
            <select id="op-sim-time" onchange="renderOperatorRooms()" class="bg-rose-50 border border-rose-200 rounded-full px-3 py-1.5 font-bold text-slate-800 outline-none">
              <option value="08:45">Sesi 08:45 WIB</option>
              <option value="10:30">Sesi 10:30 WIB</option>
              <option value="13:30">Sesi 13:30 WIB</option>
              <option value="15:45">Sesi 15:45 WIB</option>
            </select>
          </div>
        </div>

        <!-- Filter Gedung & Status -->
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-1.5 text-xs font-bold">
            <span class="text-slate-400 mr-1">Gedung:</span>
            <button onclick="setOperatorBuildingFilter('ALL')" class="op-bld-btn px-3 py-1 rounded-full bg-upi-red text-white" data-bld="ALL">Semua (31)</button>
            <button onclick="setOperatorBuildingFilter('Gedung B')" class="op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100" data-bld="Gedung B">Gedung B (20)</button>
            <button onclick="setOperatorBuildingFilter('Gedung E')" class="op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100" data-bld="Gedung E">Gedung E (8)</button>
            <button onclick="setOperatorBuildingFilter('Gedung F')" class="op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100" data-bld="Gedung F">Gedung F (1)</button>
            <button onclick="setOperatorBuildingFilter('Gedung D')" class="op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100" data-bld="Gedung D">Gedung D (1)</button>
            <button onclick="setOperatorBuildingFilter('Gedung A')" class="op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100" data-bld="Gedung A">Gedung A (1)</button>
          </div>

          <div class="flex items-center gap-1.5 text-xs font-bold">
            <span class="text-slate-400 mr-1">Status:</span>
            <select id="op-room-status-filter" onchange="renderOperatorRooms()" class="bg-rose-50 border border-rose-200 rounded-full px-3 py-1 font-bold text-slate-800 outline-none">
              <option value="ALL">Semua Status</option>
              <option value="AVAILABLE">Kosong Siap Pakai</option>
              <option value="OCCUPIED">Sedang Digunakan</option>
              <option value="ONLINE">Dialihkan Daring</option>
            </select>
          </div>
        </div>

        <!-- Grid Ruangan Operator (Simpel & Lapang) -->
        <div id="operator-rooms-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pt-2">
          <!-- Rendered by JS -->
        </div>

      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- TAB 2: MASTER SPREADSHEET & UNDUH DATA (EXCEL COMPATIBLE)               -->
    <!-- ======================================================================= -->
    <section id="section-sheet" class="hidden space-y-6">
      
      <!-- Banner Aksi Spreadsheet -->
      <div class="bg-white rounded-3xl p-6 border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] space-y-4">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="inline-flex items-center gap-2 px-3 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-800 border border-emerald-200">
              <i class="fa-solid fa-file-excel"></i>
              <span>MASTER SPREADSHEET JADWAL KULIAH RESMI</span>
            </div>
            <h2 class="text-2xl font-black text-slate-900 tracking-tight">
              Spreadsheet Master Jadwal (562 Kelas)
            </h2>
            <p class="text-xs sm:text-sm text-slate-500 max-w-2xl">
              Seluruh jadwal perkuliahan aktif 6 prodi UPI Cibiru terangkum dalam lembar kerja spreadsheet. Unduh berkas CSV yang kompatibel 100% dengan Microsoft Excel & Google Sheets.
            </p>
          </div>

          <!-- Tombol Aksi Utama -->
          <div class="flex flex-wrap items-center gap-2 action-buttons">
            <!-- Unduh CSV Excel Compatible -->
            <button onclick="exportSpreadsheetCSV()" class="px-5 py-2.5 rounded-full bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs sm:text-sm transition shadow-md flex items-center gap-2 cursor-pointer" title="Unduh data dalam format CSV yang rapi langsung terbuka di Excel">
              <i class="fa-solid fa-file-excel text-base"></i>
              <span>Unduh Spreadsheet CSV</span>
            </button>

            <!-- Cetak PDF -->
            <button onclick="window.print()" class="px-4 py-2.5 rounded-full bg-white border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs sm:text-sm transition cursor-pointer flex items-center gap-2">
              <i class="fa-solid fa-print"></i>
              <span>Cetak / PDF</span>
            </button>

            <!-- Tambah Jadwal Baru -->
            <button onclick="openAddScheduleModal()" class="px-4 py-2.5 rounded-full bg-rose-50 hover:bg-rose-100 text-upi-red font-bold text-xs sm:text-sm border border-rose-200 transition cursor-pointer flex items-center gap-1.5">
              <i class="fa-solid fa-plus"></i>
              <span>Tambah Jadwal</span>
            </button>
          </div>
        </div>

        <!-- Filter Spreadsheet -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-4 border-t border-rose-100 items-center">
          
          <!-- Filter Prodi -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Filter Program Studi:</label>
            <select id="op-sheet-prodi" onchange="renderSpreadsheetTable()" class="w-full bg-rose-50/60 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Program Studi (562)</option>
              <option value="PMM">S1 Pendidikan Multimedia (PMM)</option>
              <option value="RPL">S1 Rekayasa Perangkat Lunak (RPL)</option>
              <option value="PGSD">S1 Pendidikan Guru SD (PGSD)</option>
              <option value="PGPAUD">S1 Pendidikan Guru PAUD (PGPAUD)</option>
              <option value="TEKKOM">S1 Teknik Komputer (TEKKOM)</option>
              <option value="S2_PGSD">S2 Pendidikan Guru SD</option>
            </select>
          </div>

          <!-- Filter Hari -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Hari Perkuliahan:</label>
            <select id="op-sheet-day" onchange="renderSpreadsheetTable()" class="w-full bg-rose-50/60 border border-rose-200 rounded-full px-4 py-2 text-xs font-bold text-slate-800 outline-none focus:border-upi-red">
              <option value="ALL">Semua Hari</option>
              <option value="Senin">Senin</option>
              <option value="Selasa">Selasa</option>
              <option value="Rabu">Rabu</option>
              <option value="Kamis">Kamis</option>
              <option value="Jumat">Jumat</option>
              <option value="Sabtu">Sabtu</option>
            </select>
          </div>

          <!-- Search Box -->
          <div>
            <label class="block text-xs font-bold text-slate-600 mb-1">Pencarian Kata Kunci:</label>
            <div class="relative">
              <i class="fa-solid fa-search absolute left-3.5 top-2.5 text-slate-400 text-xs"></i>
              <input type="text" id="op-sheet-search" oninput="renderSpreadsheetTable()" placeholder="Cari matkul, dosen, ruang, kelas..."
                class="w-full bg-rose-50/60 border border-rose-200 rounded-full pl-9 pr-4 py-2 text-xs font-medium text-slate-800 placeholder-slate-400 outline-none focus:border-upi-red">
            </div>
          </div>

        </div>

        <div class="flex items-center justify-between text-xs text-slate-500 pt-1">
          <div>Menampilkan <strong id="op-sheet-count" class="text-upi-red font-mono">0</strong> jadwal dari 562 jadwal master.</div>
          <button onclick="resetSpreadsheetFilters()" class="text-upi-red hover:underline font-bold cursor-pointer">Reset Filter</button>
        </div>

      </div>

      <!-- Data Grid Tabel Spreadsheet -->
      <div id="spreadsheet-table-container" class="bg-white rounded-3xl border border-rose-100 shadow-[0_4px_20px_rgb(153,0,0,0.03)] overflow-hidden">
        <div class="overflow-x-auto max-h-[600px]">
          <table class="w-full text-left text-xs border-collapse">
            <thead class="bg-rose-50/80 sticky top-0 z-20 border-b border-rose-200 text-slate-700 text-[11px] font-black uppercase tracking-wider">
              <tr>
                <th class="py-3 px-3 text-center w-12">No</th>
                <th class="py-3 px-3">Prodi</th>
                <th class="py-3 px-3">Hari & Jam</th>
                <th class="py-3 px-4">Mata Kuliah</th>
                <th class="py-3 px-2 text-center">Kelas</th>
                <th class="py-3 px-2 text-center">SKS</th>
                <th class="py-3 px-4">Dosen Pengampu</th>
                <th class="py-3 px-3">Ruang Kelas</th>
                <th class="py-3 px-3 text-center">Status</th>
                <th class="py-3 px-3 text-center no-print">Aksi</th>
              </tr>
            </thead>
            <tbody id="op-sheet-tbody" class="divide-y divide-rose-50">
              <!-- Rendered by JS -->
            </tbody>
          </table>
        </div>

        <!-- Pagination Controls -->
        <div class="p-3 bg-white border-t border-rose-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs text-slate-600 no-print">
          <div>
            Halaman <strong id="op-sheet-curr-page" class="text-slate-900">1</strong> dari <strong id="op-sheet-total-page" class="text-slate-900">1</strong>
          </div>
          <div class="flex items-center gap-1.5">
            <button onclick="prevSheetPage()" id="btn-sheet-prev" class="px-3 py-1.5 rounded-full border border-rose-200 hover:bg-rose-50 text-slate-700 font-bold disabled:opacity-40 disabled:cursor-not-allowed transition">
              &larr; Sebelumnya
            </button>
            <button onclick="nextSheetPage()" id="btn-sheet-next" class="px-3 py-1.5 rounded-full border border-rose-200 hover:bg-rose-50 text-slate-700 font-bold disabled:opacity-40 disabled:cursor-not-allowed transition">
              Berikutnya &rarr;
            </button>
          </div>
        </div>
      </div>

    </section>

  </main>

  <!-- ========================================================================= -->
  <!-- MODAL: TAMBAH JADWAL MASTER BARU                                          -->
  <!-- ========================================================================= -->
  <div id="modal-add-sched" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-rose-100 space-y-4">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <h3 class="font-black text-slate-900 text-base">Tambah Jadwal Kuliah Master</h3>
        <button onclick="closeAddScheduleModal()" class="text-slate-400 hover:text-slate-600 text-xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <form id="form-add-sched" onsubmit="submitNewSchedule(event)" class="space-y-3 text-xs">
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Program Studi:</label>
            <select id="add-prodi" required class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 text-slate-800 font-bold outline-none">
              <option value="PMM">S1 Pendidikan Multimedia</option>
              <option value="RPL">S1 Rekayasa Perangkat Lunak</option>
              <option value="TEKKOM">S1 Teknik Komputer</option>
              <option value="PGSD">S1 PGSD</option>
              <option value="PGPAUD">S1 PGPAUD</option>
              <option value="S2_PGSD">S2 PGSD</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="add-day" required class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 text-slate-800 font-bold outline-none">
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
            <label class="block font-bold text-slate-700 mb-1">Jam Mulai (HH:MM):</label>
            <input type="text" id="add-start" required placeholder="08:40" pattern="[0-2][0-9]:[0-5][0-9]"
              class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 font-mono text-slate-800 outline-none">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jam Selesai (HH:MM):</label>
            <input type="text" id="add-end" required placeholder="11:10" pattern="[0-2][0-9]:[0-5][0-9]"
              class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 font-mono text-slate-800 outline-none">
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-700 mb-1">Nama Mata Kuliah:</label>
          <input type="text" id="add-course" required placeholder="Contoh: REKAYASA PERANGKAT LUNAK LANJUT"
            class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3.5 py-2 font-bold text-slate-800 outline-none">
        </div>

        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Kelas:</label>
            <input type="text" id="add-class" required placeholder="3A"
              class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 font-bold text-slate-800 outline-none">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">SKS:</label>
            <input type="number" id="add-sks" required min="1" max="6" value="3"
              class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 font-bold text-slate-800 outline-none">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Ruangan:</label>
            <select id="add-room" required class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3 py-2 font-bold text-slate-800 outline-none">
              <!-- Rendered by JS -->
            </select>
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-700 mb-1">Dosen Pengampu:</label>
          <input type="text" id="add-lecturer" required placeholder="Nama dosen dan gelar lengkap..."
            class="w-full bg-rose-50/70 border border-rose-200 rounded-full px-3.5 py-2 text-slate-800 outline-none">
        </div>

        <div class="flex justify-end gap-2 pt-3 border-t border-rose-100">
          <button type="button" onclick="closeAddScheduleModal()" class="px-4 py-2 font-bold text-slate-600 hover:bg-slate-100 rounded-full transition">Batal</button>
          <button type="submit" class="px-5 py-2 bg-upi-red hover:bg-rose-800 text-white font-bold rounded-full transition shadow-md">Simpan Jadwal</button>
        </div>
      </form>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL: DETAIL JADWAL RUANG HARI INI                                       -->
  <!-- ========================================================================= -->
  <div id="modal-room-sched" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-rose-100 space-y-4">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div>
          <h3 id="room-sched-title" class="font-black text-slate-900 text-base">Ruang B3.001</h3>
          <p id="room-sched-sub" class="text-xs text-slate-500 font-medium">Jadwal Kuliah Hari Ini</p>
        </div>
        <button onclick="closeRoomScheduleModal()" class="text-slate-400 hover:text-slate-600 text-xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="overflow-y-auto max-h-72 border border-rose-100 rounded-2xl">
        <table class="w-full text-left text-xs border-collapse">
          <thead class="bg-rose-50 text-slate-700 font-bold border-b border-rose-100">
            <tr>
              <th class="p-2.5">Jam</th>
              <th class="p-2.5">Mata Kuliah & Kelas</th>
              <th class="p-2.5">Dosen Pengampu</th>
            </tr>
          </thead>
          <tbody id="room-sched-tbody" class="divide-y divide-rose-50">
            <!-- Rendered by JS -->
          </tbody>
        </table>
      </div>

      <div class="flex justify-end pt-1">
        <button onclick="closeRoomScheduleModal()" class="px-5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-full text-xs transition">Tutup</button>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- FOOTER OPERATOR                                                           -->
  <!-- ========================================================================= -->
  <footer class="bg-white border-t border-rose-100 py-6 px-4 sm:px-6 mt-auto text-xs text-slate-500 no-print">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="w-8 h-8 rounded-full bg-rose-50 border border-rose-200 p-1 flex items-center justify-center overflow-hidden">
          <img src="logo_kelaskita.jpg" alt="KelasKita" class="h-full w-full object-contain rounded-full">
        </div>
        <div>
          <div class="font-black text-slate-900">KelasKita &bull; Portal Operator Akademik</div>
          <div>Universitas Pendidikan Indonesia Kampus di Cibiru &copy; 2026. Hak Akses Terbatas.</div>
        </div>
      </div>
      <div>
        <a href="index.html" class="text-upi-red hover:underline font-bold">
          &larr; Buka Portal Mahasiswa
        </a>
      </div>
    </div>
  </footer>

  <!-- ========================================================================= -->
  <!-- JAVASCRIPT LOGIKA OPERATOR (SIMPEL, ENSIKLOPEDIS & POWERFUL)               -->
  <!-- ========================================================================= -->
  <script>
    // Master data
    const MASTER_ROOMS = __ROOMS_PLACEHOLDER__;
    let masterSchedules = __SCHEDULES_PLACEHOLDER__;

    // Local storage overrides & bookings
    let operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

    // State Variables
    let currentOpBuildingFilter = 'ALL';
    let currentOpBookingFilter = 'ALL';
    let sheetCurrentPage = 1;
    let sheetPerPage = 50;
    let filteredSheetList = [...masterSchedules];

    // =========================================================================
    // 1. PIN SECURITY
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
      if (confirm('Kunci kembali portal operator?')) {
        sessionStorage.removeItem('kelaskita_operator_auth');
        checkOperatorAuth();
      }
    }

    // =========================================================================
    // 2. AKSESIBILITAS FONT
    // =========================================================================
    function setAppFontSize(size) {
      document.body.classList.remove('font-size-normal', 'font-size-large', 'font-size-xlarge');
      document.body.classList.add(`font-size-${size}`);
      document.getElementById('btn-font-normal').className = (size === 'normal') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200';
      document.getElementById('btn-font-large').className = (size === 'large') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200 text-sm' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 text-sm';
      document.getElementById('btn-font-xlarge').className = (size === 'xlarge') ? 'px-2 py-0.5 rounded-full font-black text-upi-red bg-rose-200 text-base' : 'px-2 py-0.5 rounded-full font-black text-slate-700 hover:bg-rose-200 text-base';
    }

    // =========================================================================
    // 3. TAB CONTROLLER (2 TAB SAJA)
    // =========================================================================
    function switchOpTab(tabName) {
      const btnControl = document.getElementById('nav-btn-control');
      const btnSheet = document.getElementById('nav-btn-sheet');
      const secControl = document.getElementById('section-control');
      const secSheet = document.getElementById('section-sheet');

      if (tabName === 'control') {
        secControl.classList.remove('hidden');
        secSheet.classList.add('hidden');
        btnControl.className = 'px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer bg-upi-red text-white shadow-md';
        btnSheet.className = 'px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer text-slate-600 hover:text-upi-red';
        renderOperatorBookings();
        renderOperatorRooms();
      } else {
        secControl.classList.add('hidden');
        secSheet.classList.remove('hidden');
        btnSheet.className = 'px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer bg-upi-red text-white shadow-md';
        btnControl.className = 'px-5 py-2 rounded-full transition flex items-center gap-2 cursor-pointer text-slate-600 hover:text-upi-red';
        renderSpreadsheetTable();
      }
    }

    // =========================================================================
    // 4. JAM & WAKTU WIB REAL-TIME
    // =========================================================================
    function updateOpClock() {
      const now = new Date();
      const timeStr = now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' WIB';
      const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
      const months = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
      const dateStr = `${days[now.getDay()]}, ${now.getDate()} ${months[now.getMonth()]} ${now.getFullYear()}`;

      const clockEl = document.getElementById('op-live-clock');
      const dateEl = document.getElementById('op-live-date');
      if (clockEl) clockEl.textContent = timeStr;
      if (dateEl) dateEl.textContent = dateStr;
    }
    setInterval(updateOpClock, 1000);

    // =========================================================================
    // 5. HELPER WAKTU
    // =========================================================================
    function timeToMinutes(t) {
      if (!t) return 0;
      const parts = t.split(':');
      return parseInt(parts[0], 10) * 60 + parseInt(parts[1], 10);
    }

    function getOperatorCurrentTimeContext() {
      const simDay = document.getElementById('op-sim-day').value;
      const simTime = document.getElementById('op-sim-time').value;

      if (simDay === 'REALTIME') {
        const now = new Date();
        const days = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
        let d = days[now.getDay()];
        if (d === 'Minggu') d = 'Senin';
        const currentH = String(now.getHours()).padStart(2, '0');
        const currentM = String(now.getMinutes()).padStart(2, '0');
        return { day: d, timeStr: `${currentH}:${currentM}`, minutes: now.getHours() * 60 + now.getMinutes() };
      } else {
        return { day: simDay, timeStr: simTime, minutes: timeToMinutes(simTime) };
      }
    }

    // =========================================================================
    // 6. ANTREAN PENGAJUAN PINJAM RUANG MAHASISWA (BOOKING QUEUE)
    // =========================================================================
    function loadBookingsData() {
      return JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');
    }

    function filterOperatorBookings(status) {
      currentOpBookingFilter = status;
      document.querySelectorAll('.op-book-filter').forEach(btn => {
        if (btn.dataset.status === status) {
          btn.className = 'op-book-filter px-3 py-1 rounded-full bg-white text-upi-red shadow-xs';
        } else {
          btn.className = 'op-book-filter px-3 py-1 rounded-full text-slate-600 hover:text-upi-red';
        }
      });
      renderOperatorBookings();
    }

    function renderOperatorBookings() {
      const allBookings = loadBookingsData();
      const container = document.getElementById('operator-bookings-container');
      const badgeCount = document.getElementById('booking-badge-count-live');
      const metricPending = document.getElementById('metric-pending-bookings');
      const tabBadgePending = document.getElementById('tab-badge-pending');

      const pendingCount = allBookings.filter(b => b.status === 'PENDING').length;
      if (badgeCount) badgeCount.textContent = `${allBookings.length} Permohonan`;
      if (metricPending) metricPending.textContent = pendingCount;
      if (tabBadgePending) tabBadgePending.textContent = pendingCount;

      let filtered = allBookings;
      if (currentOpBookingFilter !== 'ALL') {
        filtered = allBookings.filter(b => b.status === currentOpBookingFilter);
      }

      if (!container) return;

      if (filtered.length === 0) {
        container.innerHTML = `
          <div class="p-8 text-center bg-rose-50/40 rounded-2xl border border-rose-100 text-slate-500 space-y-1">
            <i class="fa-solid fa-clipboard-check text-2xl text-emerald-500 mb-1"></i>
            <div class="font-bold text-slate-700 text-xs sm:text-sm">Tidak ada permohonan peminjaman pada filter ini.</div>
            <p class="text-xs text-slate-400">Pengajuan dari mahasiswa di tab Cari Ruang Kelas akan muncul otomatis di sini.</p>
          </div>
        `;
        return;
      }

      let html = '';
      filtered.forEach(item => {
        let badgeHtml = '';
        if (item.status === 'APPROVED') {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-emerald-100 text-emerald-800 border border-emerald-300"><i class="fa-solid fa-check-circle mr-1"></i> DISETUJUI</span>';
        } else if (item.status === 'REJECTED') {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-rose-100 text-rose-800 border border-rose-300"><i class="fa-solid fa-ban mr-1"></i> DITOLAK</span>';
        } else {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300"><i class="fa-solid fa-clock mr-1"></i> MENUNGGU ACC</span>';
        }

        html += `
          <div class="p-4 sm:p-5 rounded-2xl border ${item.status === 'PENDING' ? 'bg-amber-50/30 border-amber-200' : 'bg-white border-rose-100'} shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-4 transition">
            
            <div class="space-y-1.5 flex-1">
              <div class="flex flex-wrap items-center gap-2">
                <span class="font-mono font-bold text-xs text-slate-500">${item.id}</span>
                <span class="px-2 py-0.5 rounded-full bg-rose-100 text-upi-red font-bold text-[11px]">${item.prodi || 'Mahasiswa UPI'}</span>
                ${badgeHtml}
              </div>

              <div class="flex items-center gap-2">
                <h3 class="font-black text-slate-900 text-sm sm:text-base">${item.name} (${item.nim})</h3>
                <span class="text-xs text-slate-400">&bull; WA: <a href="https://wa.me/${item.wa}" target="_blank" class="text-emerald-700 font-bold hover:underline">${item.wa}</a></span>
              </div>

              <div class="text-xs text-slate-600 flex flex-wrap items-center gap-x-4 gap-y-1 font-medium">
                <span><i class="fa-solid fa-door-open text-upi-red mr-1"></i><strong>${item.roomId}</strong></span>
                <span><i class="fa-regular fa-calendar mr-1 text-slate-400"></i>${item.day}, ${item.start} - ${item.end} WIB</span>
                <span><i class="fa-solid fa-id-card mr-1 text-slate-400"></i>Jaminan: <strong>${item.guarantee || 'KTM'}</strong></span>
                <span class="text-slate-500 truncate max-w-md">Keperluan: "${item.purpose || '-'}"</span>
              </div>
            </div>

            <!-- Tombol Aksi 1-Klik Operator -->
            <div class="flex items-center gap-2 self-end md:self-center action-buttons">
              ${
                item.status !== 'APPROVED'
                  ? `<button onclick="updateBookingStatus('${item.id}', 'APPROVED')" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs rounded-full transition shadow-xs flex items-center gap-1.5 cursor-pointer">
                      <i class="fa-solid fa-check"></i>
                      <span>ACC / Setujui</span>
                    </button>`
                  : ''
              }
              ${
                item.status !== 'REJECTED'
                  ? `<button onclick="updateBookingStatus('${item.id}', 'REJECTED')" class="px-3.5 py-2 bg-rose-100 hover:bg-rose-200 text-rose-800 font-bold text-xs rounded-full transition cursor-pointer flex items-center gap-1">
                      <i class="fa-solid fa-ban"></i>
                      <span>Tolak</span>
                    </button>`
                  : ''
              }
              <button onclick="deleteBookingItem('${item.id}')" class="p-2 text-slate-400 hover:text-rose-600 rounded-full transition cursor-pointer" title="Hapus catatan">
                <i class="fa-solid fa-trash-can text-xs"></i>
              </button>
            </div>

          </div>
        `;
      });

      container.innerHTML = html;
    }

    function updateBookingStatus(id, newStatus) {
      let bookings = loadBookingsData();
      const target = bookings.find(b => b.id === id);
      if (target) {
        target.status = newStatus;
        localStorage.setItem('kelaskita_bookings', JSON.stringify(bookings));
        renderOperatorBookings();
        renderOperatorRooms();
        alert(newStatus === 'APPROVED' ? 'Peminjaman disetujui! Mahasiswa dapat mengambil kunci fisik di Sarpras.' : 'Peminjaman ditolak.');
      }
    }

    function deleteBookingItem(id) {
      if (confirm('Hapus permohonan ini?')) {
        let bookings = loadBookingsData();
        bookings = bookings.filter(b => b.id !== id);
        localStorage.setItem('kelaskita_bookings', JSON.stringify(bookings));
        renderOperatorBookings();
      }
    }

    // =========================================================================
    // 7. MONITORING 31 RUANGAN KAMPUS
    // =========================================================================
    function setOperatorBuildingFilter(bld) {
      currentOpBuildingFilter = bld;
      document.querySelectorAll('.op-bld-btn').forEach(btn => {
        if (btn.dataset.bld === bld) {
          btn.className = 'op-bld-btn px-3 py-1 rounded-full bg-upi-red text-white';
        } else {
          btn.className = 'op-bld-btn px-3 py-1 rounded-full bg-rose-50 text-slate-700 hover:bg-rose-100';
        }
      });
      renderOperatorRooms();
    }

    function renderOperatorRooms() {
      const ctx = getOperatorCurrentTimeContext();
      const statusFilter = document.getElementById('op-room-status-filter').value;
      const container = document.getElementById('operator-rooms-grid');

      let countOccupied = 0;
      let countAvailable = 0;

      const roomsToShow = MASTER_ROOMS.filter(r => {
        if (currentOpBuildingFilter === 'ALL') return true;
        return r.building === currentOpBuildingFilter;
      });

      let html = '';
      roomsToShow.forEach(room => {
        // Cek kelas aktif
        const activeClass = masterSchedules.find(s => {
          if (s.roomId !== room.id || s.day !== ctx.day) return false;
          const sMin = timeToMinutes(s.start);
          const eMin = timeToMinutes(s.end);
          return ctx.minutes >= sMin && ctx.minutes < eMin;
        });

        // Cek override
        const override = activeClass ? operatorOverrides[activeClass.id] : null;
        let isOnline = override && override.status === 'ONLINE';

        let roomStatus = 'AVAILABLE';
        if (activeClass && !isOnline) {
          roomStatus = 'OCCUPIED';
          countOccupied++;
        } else if (activeClass && isOnline) {
          roomStatus = 'ONLINE';
          countAvailable++;
        } else {
          countAvailable++;
        }

        if (statusFilter !== 'ALL' && statusFilter !== roomStatus) return;

        let statusBadge = '';
        let contentHtml = '';

        if (roomStatus === 'OCCUPIED') {
          const remain = timeToMinutes(activeClass.end) - ctx.minutes;
          statusBadge = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-rose-100 text-upi-red border border-rose-200 animate-pulse">TERPAKAI</span>';
          contentHtml = `
            <div class="mt-2.5 p-3 bg-rose-50/60 rounded-2xl border border-rose-100 space-y-1 text-xs">
              <div class="flex items-center justify-between">
                <span class="font-bold text-rose-900">${activeClass.prodiKey} - ${activeClass.classCode || activeClass.classGroup}</span>
                <span class="font-mono text-upi-red font-bold">Sisa ${remain} mnt</span>
              </div>
              <div class="font-black text-slate-900 line-clamp-1">${activeClass.course}</div>
              <div class="text-[11px] text-slate-500 truncate">${activeClass.lecturer} (${activeClass.start} - ${activeClass.end})</div>
            </div>
          `;
        } else if (roomStatus === 'ONLINE') {
          statusBadge = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-amber-100 text-amber-800 border border-amber-200">DIALIHKAN DARING</span>';
          contentHtml = `
            <div class="mt-2.5 p-3 bg-amber-50/50 rounded-2xl border border-amber-100 text-xs text-amber-900 space-y-0.5">
              <div class="font-bold">Kelas Daring (Zoom / Spada)</div>
              <div class="text-[11px] text-slate-600">Ruangan fisik kosong & siap dipakai.</div>
            </div>
          `;
        } else {
          statusBadge = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-emerald-50 text-emerald-800 border border-emerald-200">KOSONG</span>';
          contentHtml = `
            <div class="mt-2.5 p-3 bg-emerald-50/40 rounded-2xl border border-emerald-100 text-xs text-emerald-800 flex items-center gap-2">
              <i class="fa-solid fa-circle-check text-emerald-600"></i>
              <span>Siap dialokasikan untuk peminjaman.</span>
            </div>
          `;
        }

        html += `
          <div class="bg-white rounded-2xl p-4 border border-rose-100 shadow-xs flex flex-col justify-between space-y-3">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div>
                  <h3 class="font-black text-slate-900 text-sm sm:text-base">${room.name}</h3>
                  <div class="text-[11px] text-slate-500">${room.building} &bull; ${room.floor} &bull; ${room.capacity} Kursi</div>
                </div>
                ${statusBadge}
              </div>
              ${contentHtml}
            </div>

            <!-- Tombol Aksi Ruangan -->
            <div class="pt-2 border-t border-rose-50 flex items-center justify-between gap-2 text-xs">
              <button onclick="openRoomScheduleModal('${room.id}', '${room.name}', '${ctx.day}')" class="text-slate-600 hover:text-upi-red font-bold cursor-pointer">
                <i class="fa-regular fa-calendar-day mr-1"></i> Jadwal Seharian
              </button>
              ${
                roomStatus === 'OCCUPIED'
                  ? `<button onclick="toggleOnlineOverride('${activeClass.id}')" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-full transition shadow-xs text-[11px]">
                      Alihkan Daring
                     </button>`
                  : roomStatus === 'ONLINE'
                  ? `<button onclick="toggleOnlineOverride('${activeClass.id}')" class="px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-full transition text-[11px]">
                      Pulihkan Fisik
                     </button>`
                  : ''
              }
            </div>
          </div>
        `;
      });

      if (container) container.innerHTML = html;

      // Update Top Metrics
      const mAvail = document.getElementById('metric-avail-rooms');
      const mOcc = document.getElementById('metric-occupied-rooms');
      if (mAvail) mAvail.textContent = countAvailable;
      if (mOcc) mOcc.textContent = countOccupied;
    }

    function toggleOnlineOverride(scheduleId) {
      if (!operatorOverrides[scheduleId]) {
        operatorOverrides[scheduleId] = { status: 'ONLINE', time: new Date().toISOString() };
        alert('Kuliah berhasil dialihkan ke Daring! Ruangan fisik kini kosong.');
      } else {
        delete operatorOverrides[scheduleId];
        alert('Status kuliah dipulihkan ke Tatap Muka fisik.');
      }
      localStorage.setItem('kelaskita_overrides', JSON.stringify(operatorOverrides));
      renderOperatorRooms();
    }

    function openRoomScheduleModal(roomId, roomName, day) {
      document.getElementById('room-sched-title').textContent = roomName;
      document.getElementById('room-sched-sub').textContent = `Jadwal Kuliah Hari ${day}`;
      const tbody = document.getElementById('room-sched-tbody');
      tbody.innerHTML = '';

      const list = masterSchedules
        .filter(s => s.roomId === roomId && s.day === day)
        .sort((a, b) => timeToMinutes(a.start) - timeToMinutes(b.start));

      if (list.length === 0) {
        tbody.innerHTML = `<tr><td colspan="3" class="p-4 text-center text-slate-400">Tidak ada perkuliahan resmi di ruangan ini pada hari ${day}.</td></tr>`;
      } else {
        list.forEach(s => {
          const tr = document.createElement('tr');
          tr.className = 'hover:bg-rose-50/50';
          tr.innerHTML = `
            <td class="p-2.5 font-mono font-bold text-upi-red whitespace-nowrap">${s.start} - ${s.end}</td>
            <td class="p-2.5">
              <div class="font-bold text-slate-900">${s.course}</div>
              <div class="text-[11px] text-slate-500">${s.prodiKey} - Kelas ${s.classCode || s.classGroup} (${s.sks} SKS)</div>
            </td>
            <td class="p-2.5 text-slate-600">${s.lecturer}</td>
          `;
          tbody.appendChild(tr);
        });
      }

      const modal = document.getElementById('modal-room-sched');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeRoomScheduleModal() {
      const modal = document.getElementById('modal-room-sched');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    // =========================================================================
    // 8. QUICK BROADCAST PENGUMUMAN
    // =========================================================================
    function checkCurrentBroadcast() {
      const current = localStorage.getItem('kelaskita_announcement');
      const badge = document.getElementById('broadcast-status-badge');
      const input = document.getElementById('quick-broadcast-input');
      if (current) {
        try {
          const parsed = JSON.parse(current);
          if (badge) {
            badge.textContent = `Aktif (${parsed.time || ''})`;
            badge.className = 'px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800 border border-emerald-300';
          }
          if (input && !input.value) input.value = parsed.message || '';
        } catch(e) {}
      } else {
        if (badge) {
          badge.textContent = 'Tidak ada siaran aktif';
          badge.className = 'px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-slate-100 text-slate-600';
        }
      }
    }

    function publishQuickBroadcast() {
      const msg = document.getElementById('quick-broadcast-input').value.trim();
      if (!msg) {
        alert('Tuliskan teks pengumuman sebelum menyiarkan.');
        return;
      }
      const data = {
        active: true,
        message: msg,
        time: new Date().toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' }) + ' WIB'
      };
      localStorage.setItem('kelaskita_announcement', JSON.stringify(data));
      checkCurrentBroadcast();
      alert('Pengumuman berhasil disiarkan ke banner Portal Mahasiswa!');
    }

    function clearQuickBroadcast() {
      localStorage.removeItem('kelaskita_announcement');
      document.getElementById('quick-broadcast-input').value = '';
      checkCurrentBroadcast();
      alert('Pengumuman di Portal Mahasiswa berhasil dihapus.');
    }

    // =========================================================================
    // 9. SPREADSHEET JADWAL & EKSPOR CSV EXCEL COMPATIBLE
    // =========================================================================
    function renderSpreadsheetTable() {
      const search = (document.getElementById('op-sheet-search').value || '').toLowerCase().trim();
      const prodi = document.getElementById('op-sheet-prodi').value;
      const day = document.getElementById('op-sheet-day').value;

      filteredSheetList = masterSchedules.filter(item => {
        if (prodi !== 'ALL' && item.prodiKey !== prodi) return false;
        if (day !== 'ALL' && item.day !== day) return false;
        if (search) {
          const matchCourse = (item.course || '').toLowerCase().includes(search);
          const matchLecturer = (item.lecturer || '').toLowerCase().includes(search);
          const matchRoom = (item.roomId || '').toLowerCase().includes(search);
          const matchClass = (item.classCode || item.classGroup || '').toLowerCase().includes(search);
          if (!matchCourse && !matchLecturer && !matchRoom && !matchClass) return false;
        }
        return true;
      });

      const countEl = document.getElementById('op-sheet-count');
      if (countEl) countEl.textContent = filteredSheetList.length;

      const totalPages = Math.ceil(filteredSheetList.length / sheetPerPage) || 1;
      if (sheetCurrentPage > totalPages) sheetCurrentPage = totalPages;

      document.getElementById('op-sheet-curr-page').textContent = sheetCurrentPage;
      document.getElementById('op-sheet-total-page').textContent = totalPages;
      document.getElementById('btn-sheet-prev').disabled = (sheetCurrentPage <= 1);
      document.getElementById('btn-sheet-next').disabled = (sheetCurrentPage >= totalPages);

      const startIndex = (sheetCurrentPage - 1) * sheetPerPage;
      const endIndex = Math.min(startIndex + sheetPerPage, filteredSheetList.length);
      const pageItems = filteredSheetList.slice(startIndex, endIndex);

      const tbody = document.getElementById('op-sheet-tbody');
      if (!tbody) return;

      if (pageItems.length === 0) {
        tbody.innerHTML = `<tr><td colspan="10" class="p-8 text-center text-slate-500">Tidak ada jadwal yang sesuai dengan filter.</td></tr>`;
        return;
      }

      let rows = '';
      pageItems.forEach((item, index) => {
        const rowNum = startIndex + index + 1;
        const isOnline = operatorOverrides[item.id] && operatorOverrides[item.id].status === 'ONLINE';

        rows += `
          <tr class="hover:bg-rose-50/50 transition">
            <td class="py-2.5 px-3 text-center text-slate-400 font-mono">${rowNum}</td>
            <td class="py-2.5 px-3 font-bold text-slate-700">
              <span class="px-2 py-0.5 rounded-full text-[10px] bg-rose-100 text-upi-red">${item.prodiKey}</span>
            </td>
            <td class="py-2.5 px-3 whitespace-nowrap">
              <div class="font-bold text-slate-900">${item.day}</div>
              <div class="text-[11px] text-upi-red font-mono">${item.start} - ${item.end}</div>
            </td>
            <td class="py-2.5 px-4 font-bold text-slate-900">
              <div class="line-clamp-1">${item.course}</div>
              <div class="text-[10px] text-slate-400 font-mono">${item.courseCode || 'MK'}</div>
            </td>
            <td class="py-2.5 px-2 text-center font-bold text-slate-800">${item.classCode || item.classGroup}</td>
            <td class="py-2.5 px-2 text-center font-bold text-upi-red">${item.sks}</td>
            <td class="py-2.5 px-4 text-slate-600 truncate max-w-xs">${item.lecturer}</td>
            <td class="py-2.5 px-3 whitespace-nowrap">
              <span class="font-bold font-mono text-slate-900">${item.roomId}</span>
              <span class="block text-[10px] text-slate-400">${item.location || ''}</span>
            </td>
            <td class="py-2.5 px-3 text-center whitespace-nowrap">
              ${
                isOnline
                  ? '<span class="px-2 py-0.5 rounded-full bg-amber-100 text-amber-800 text-[10px] font-bold">DARING</span>'
                  : '<span class="px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-800 text-[10px] font-bold">TATAP MUKA</span>'
              }
            </td>
            <td class="py-2.5 px-3 text-center no-print whitespace-nowrap">
              <div class="inline-flex items-center gap-1">
                <button onclick="toggleOnlineOverride('${item.id}')" class="p-1.5 rounded-full hover:bg-rose-100 text-slate-500 hover:text-upi-red transition" title="Alihkan Daring / Tatap Muka">
                  <i class="fa-solid fa-laptop text-xs"></i>
                </button>
                <button onclick="deleteScheduleRow('${item.id}')" class="p-1.5 rounded-full hover:bg-rose-100 text-slate-400 hover:text-rose-600 transition" title="Hapus jadwal">
                  <i class="fa-solid fa-trash-can text-xs"></i>
                </button>
              </div>
            </td>
          </tr>
        `;
      });

      tbody.innerHTML = rows;
    }

    function resetSpreadsheetFilters() {
      document.getElementById('op-sheet-search').value = '';
      document.getElementById('op-sheet-prodi').value = 'ALL';
      document.getElementById('op-sheet-day').value = 'ALL';
      sheetCurrentPage = 1;
      renderSpreadsheetTable();
    }

    function prevSheetPage() {
      if (sheetCurrentPage > 1) {
        sheetCurrentPage--;
        renderSpreadsheetTable();
      }
    }

    function nextSheetPage() {
      const totalPages = Math.ceil(filteredSheetList.length / sheetPerPage) || 1;
      if (sheetCurrentPage < totalPages) {
        sheetCurrentPage++;
        renderSpreadsheetTable();
      }
    }

    function deleteScheduleRow(id) {
      if (confirm('Hapus jadwal ini dari master?')) {
        masterSchedules = masterSchedules.filter(s => s.id !== id);
        renderSpreadsheetTable();
        renderOperatorRooms();
        alert('Jadwal dihapus.');
      }
    }

    function exportSpreadsheetCSV() {
      if (filteredSheetList.length === 0) {
        alert('Tidak ada data jadwal untuk diekspor.');
        return;
      }

      const headers = ['No', 'ID_Jadwal', 'Prodi', 'Hari', 'Jam_Mulai', 'Jam_Selesai', 'Kode_MK', 'Mata_Kuliah', 'Kelas', 'SKS', 'Dosen_Pengampu', 'Ruang', 'Lokasi', 'Status'];
      const rows = filteredSheetList.map((item, idx) => {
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

      // UTF-8 BOM agar rapi langsung di Excel
      const csvContent = '\uFEFF' + [headers.join(','), ...rows].join('\r\n');
      const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.setAttribute('href', url);
      const selectedProdi = document.getElementById('op-sheet-prodi').value;
      link.setAttribute('download', `Master_Spreadsheet_Jadwal_UPI_Cibiru_${selectedProdi}.csv`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }

    // Modal Tambah Jadwal
    function openAddScheduleModal() {
      const select = document.getElementById('add-room');
      select.innerHTML = '';
      MASTER_ROOMS.forEach(r => {
        const opt = document.createElement('option');
        opt.value = r.id;
        opt.textContent = `${r.id} - ${r.name} (${r.building})`;
        select.appendChild(opt);
      });
      const modal = document.getElementById('modal-add-sched');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeAddScheduleModal() {
      const modal = document.getElementById('modal-add-sched');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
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
      alert('Jadwal baru berhasil ditambahkan!');
      closeAddScheduleModal();
      document.getElementById('form-add-sched').reset();
      renderSpreadsheetTable();
      renderOperatorRooms();
    }

    // =========================================================================
    // INITIALIZATION
    // =========================================================================
    window.addEventListener('DOMContentLoaded', () => {
      checkOperatorAuth();
      updateOpClock();
      checkCurrentBroadcast();
      renderOperatorBookings();
      renderOperatorRooms();
      renderSpreadsheetTable();
    });
  </script>
</body>
</html>
"""

final_op_html = operator_template.replace('__ROOMS_PLACEHOLDER__', rooms_json_str).replace('__SCHEDULES_PLACEHOLDER__', schedules_json_str)

with open('operator.html', 'w', encoding='utf-8') as f:
    f.write(final_op_html)

print("Generated new pleasant simple operator.html! Bytes:", len(final_op_html))
