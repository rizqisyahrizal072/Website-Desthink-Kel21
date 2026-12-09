import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Status Banner inside section-classes
old_classes_start = '<div id="section-classes" class="hidden flex-1 flex flex-col space-y-6">'
new_classes_start = """<div id="section-classes" class="hidden flex-1 flex flex-col space-y-6">
      
      <!-- BANNER STATUS PENGAJUAN PINJAM RUANG MAHASISWA -->
      <div class="bg-gradient-to-r from-rose-50 to-white rounded-3xl p-5 border border-rose-200 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="flex items-center gap-3.5">
          <div class="w-11 h-11 rounded-2xl bg-rose-100 text-upi-red flex items-center justify-center font-bold text-xl shadow-2xs">
            <i class="fa-solid fa-clipboard-check"></i>
          </div>
          <div>
            <div class="font-black text-slate-900 text-sm sm:text-base">Status Pengajuan Peminjaman Ruang Anda</div>
            <p class="text-xs text-slate-500 font-medium">Lacak persetujuan peminjaman ruangan (ACC) langsung dari Operator Akademik Sarpras.</p>
          </div>
        </div>
        <button onclick="openMyBookingsModal()" class="px-5 py-2.5 rounded-full bg-white border border-rose-300 hover:bg-rose-50 text-upi-red font-bold text-xs transition shadow-2xs flex items-center gap-2 cursor-pointer self-start sm:self-auto">
          <i class="fa-solid fa-ticket text-xs"></i>
          <span>Lihat Pengajuan Saya</span>
          <span id="my-bookings-count-badge" class="px-2 py-0.2 rounded-full bg-upi-red text-white text-[11px] font-mono">0</span>
        </button>
      </div>"""

if 'id="my-bookings-count-badge"' not in content:
    content = content.replace(old_classes_start, new_classes_start, 1)
    print("Added Status Banner to section-classes")

# 2. Upgraded booking-modal
old_modal_pattern = re.compile(r'<!-- Modal 2: Formulir Peminjaman Ruang Mahasiswa.*?<!-- Modal 3: Formulir Pasang Agenda Mading Ormawa -->', re.DOTALL)

upgraded_modal = """<!-- Modal 2: Formulir Peminjaman Ruang Mahasiswa (Upgraded & Cerdas) -->
  <div id="booking-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-xl w-full p-6 shadow-2xl border border-rose-100 space-y-4 max-h-[90vh] overflow-y-auto">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-2xl bg-rose-100 text-upi-red flex items-center justify-center font-bold text-lg shadow-2xs">
            <i class="fa-solid fa-door-open"></i>
          </div>
          <div>
            <h3 class="text-base font-black text-slate-900">Formulir Peminjaman Ruang Kelas</h3>
            <p id="booking-modal-room-subtitle" class="text-xs text-slate-500 font-medium">Ruang B5.000</p>
          </div>
        </div>
        <button onclick="closeBookingModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Real-Time Conflict Checking Notification Box -->
      <div id="booking-conflict-box" class="p-3 rounded-2xl text-xs font-bold transition flex items-center gap-2.5 bg-emerald-50 text-emerald-800 border border-emerald-200">
        <i class="fa-solid fa-circle-check text-emerald-600 text-base"></i>
        <span id="booking-conflict-msg">Ruangan kosong dan siap dipinjam pada jadwal ini.</span>
      </div>

      <form id="booking-form" onsubmit="submitBooking(event)" class="space-y-3.5 text-xs sm:text-sm">
        <input type="hidden" id="booking-room-id" value="">
        
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Nama Pemohon / Penanggung Jawab:</label>
            <input type="text" id="booking-name" required placeholder="Nama lengkap Anda..." class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">NIM Penanggung Jawab:</label>
            <input type="text" id="booking-nim" required placeholder="Contoh: 2301234" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Program Studi:</label>
            <select id="booking-prodi" required class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="S1 Pendidikan Multimedia">S1 Pendidikan Multimedia (PMM)</option>
              <option value="S1 Rekayasa Perangkat Lunak">S1 Rekayasa Perangkat Lunak (RPL)</option>
              <option value="S1 Teknik Komputer">S1 Teknik Komputer (TEKKOM)</option>
              <option value="S1 Pendidikan Guru SD">S1 PGSD</option>
              <option value="S1 Pendidikan Guru PAUD">S1 PGPAUD</option>
              <option value="S2 Pendidikan Guru SD">S2 PGSD</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">No. WhatsApp Aktif:</label>
            <input type="text" id="booking-wa" required placeholder="Contoh: 08123456789" class="w-full px-3.5 py-2 rounded-full border border-rose-200 outline-none focus:border-upi-red">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Kategori Keperluan:</label>
            <select id="booking-category" required class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="Kuliah Pengganti">Kuliah Pengganti Dosen</option>
              <option value="Belajar Kelompok / Mandiri">Belajar Kelompok / Tugas Akhir</option>
              <option value="Ujian Susulan">Ujian Susulan Mahasiswa</option>
              <option value="Rapat Organisasi / Ormawa">Rapat Organisasi Mahasiswa / UKM</option>
              <option value="Seminar / Workshop">Seminar / Pelatihan / Workshop</option>
              <option value="Praktikum Mandiri Lab">Praktikum Mandiri Lab</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jaminan Identitas Fisik:</label>
            <select id="booking-guarantee" required class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
              <option value="KTM Mahasiswa Asli">KTM (Kartu Tanda Mahasiswa) Asli</option>
              <option value="KTP Asli">KTP (Kartu Tanda Penduduk) Asli</option>
              <option value="STNK Kendaraan">STNK Kendaraan Asli</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">Hari:</label>
            <select id="booking-day" onchange="checkBookingConflict()" class="w-full px-3 py-2 rounded-full border border-rose-200 font-bold bg-white text-slate-800 outline-none focus:border-upi-red">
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
            <input type="time" id="booking-start" onchange="checkBookingConflict()" required value="13:00" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">Jam Selesai:</label>
            <input type="time" id="booking-end" onchange="checkBookingConflict()" required value="15:30" class="w-full px-2 py-2 rounded-full border border-rose-200 font-mono outline-none focus:border-upi-red">
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-700 mb-1">Keterangan / Keperluan Detail:</label>
          <textarea id="booking-purpose" required rows="2" placeholder="Tuliskan mata kuliah / agenda spesifik..." class="w-full px-3.5 py-2 rounded-2xl border border-rose-200 outline-none focus:border-upi-red"></textarea>
        </div>

        <div class="flex items-center justify-end gap-2 pt-2 border-t border-rose-100">
          <button type="button" onclick="closeBookingModal()" class="px-4 py-2 font-bold text-slate-600 hover:bg-slate-100 rounded-full transition">Batal</button>
          <button type="submit" id="booking-submit-btn" class="px-5 py-2 bg-upi-red hover:bg-rose-800 text-white font-bold rounded-full transition shadow-md flex items-center gap-1.5 cursor-pointer">
            <i class="fa-solid fa-paper-plane text-xs"></i>
            <span>Kirim Pengajuan</span>
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- Modal 2B: Pelacak Daftar Pengajuan Saya (My Bookings Modal) -->
  <div id="my-bookings-modal" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-2xl w-full p-6 shadow-2xl border border-rose-100 space-y-4 max-h-[90vh] overflow-y-auto">
      <div class="flex items-center justify-between border-b border-rose-100 pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-2xl bg-rose-100 text-upi-red flex items-center justify-center font-bold text-lg shadow-2xs">
            <i class="fa-solid fa-clipboard-list"></i>
          </div>
          <div>
            <h3 class="text-base font-black text-slate-900">Riwayat Pengajuan Peminjaman Ruang Saya</h3>
            <p class="text-xs text-slate-500 font-medium">Status persetujuan langsung dari Operator Akademik Sarpras UPI Cibiru</p>
          </div>
        </div>
        <button onclick="closeMyBookingsModal()" class="text-slate-400 hover:text-slate-600 text-2xl font-bold cursor-pointer">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div id="my-bookings-list" class="space-y-3">
        <!-- Rendered by JS -->
      </div>

      <div class="flex justify-end pt-2 border-t border-rose-100">
        <button onclick="closeMyBookingsModal()" class="px-5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-full text-xs transition">
          Tutup
        </button>
      </div>
    </div>
  </div>

  <!-- Modal 3: Formulir Pasang Agenda Mading Ormawa -->"""

content = old_modal_pattern.sub(upgraded_modal, content)
print("Updated modal components in index.html")

# 3. Update JavaScript logic in index.html
old_js_booking = """function openBookingModalForRoom(roomId, roomName, roomLoc) {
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
    }"""

new_js_booking = """// =========================================================================
    // SISTEM PENGAJUAN PINJAM RUANG CERDAS & CEK BENTROK
    // =========================================================================
    let currentBookingRoomObj = null;

    function openBookingModalForRoom(roomId, roomName, roomLoc) {
      document.getElementById('booking-room-id').value = roomId;
      document.getElementById('booking-modal-room-subtitle').textContent = `${roomName} &bull; ${roomLoc}`;
      currentBookingRoomObj = INITIAL_ROOMS.find(r => r.id === roomId) || { id: roomId, name: roomName, building: roomLoc };

      const modal = document.getElementById('booking-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');

      // Pre-check conflict
      checkBookingConflict();
    }

    function closeBookingModal() {
      const modal = document.getElementById('booking-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    function checkBookingConflict() {
      const roomId = document.getElementById('booking-room-id').value;
      const day = document.getElementById('booking-day').value;
      const start = document.getElementById('booking-start').value;
      const end = document.getElementById('booking-end').value;

      const box = document.getElementById('booking-conflict-box');
      const msg = document.getElementById('booking-conflict-msg');
      const submitBtn = document.getElementById('booking-submit-btn');

      if (!roomId || !day || !start || !end) return;

      const sMin = timeToMinutes(start);
      const eMin = timeToMinutes(end);

      if (eMin <= sMin) {
        box.className = 'p-3 rounded-2xl text-xs font-bold transition flex items-center gap-2.5 bg-rose-50 text-rose-800 border border-rose-200';
        msg.innerHTML = '<i class="fa-solid fa-triangle-exclamation mr-1"></i> Jam selesai harus lebih besar dari jam mulai!';
        submitBtn.disabled = true;
        submitBtn.classList.add('opacity-50', 'cursor-not-allowed');
        return;
      }

      // Check conflict with Master 562 Schedules
      const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.roomId === roomId && s.day === day);
      const operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');

      let conflict = null;
      for (const sch of daySchedules) {
        const schStart = timeToMinutes(sch.start);
        const schEnd = timeToMinutes(sch.end);
        const isOnline = operatorOverrides[sch.id] && operatorOverrides[sch.id].status === 'ONLINE';

        // Check time overlap: (StartA < EndB) and (EndA > StartB)
        if (!isOnline && (sMin < schEnd && eMin > schStart)) {
          conflict = sch;
          break;
        }
      }

      if (conflict) {
        box.className = 'p-3 rounded-2xl text-xs font-bold transition flex items-start gap-2.5 bg-rose-50 text-rose-900 border border-rose-300';
        msg.innerHTML = `<div><i class="fa-solid fa-triangle-exclamation text-upi-red mr-1"></i><strong>Jadwal Bentrok!</strong> Ruangan ini digunakan untuk kuliah <em>${conflict.course}</em> (${conflict.lecturer}) pukul ${conflict.start} - ${conflict.end} WIB. Silakan ubah jam atau gunakan ruangan lain.</div>`;
        submitBtn.disabled = true;
        submitBtn.classList.add('opacity-50', 'cursor-not-allowed');
      } else {
        box.className = 'p-3 rounded-2xl text-xs font-bold transition flex items-center gap-2.5 bg-emerald-50 text-emerald-800 border border-emerald-200';
        msg.innerHTML = '<i class="fa-solid fa-circle-check text-emerald-600 text-base"></i> Ruangan kosong dan siap dipinjam pada jadwal ini.';
        submitBtn.disabled = false;
        submitBtn.classList.remove('opacity-50', 'cursor-not-allowed');
      }
    }

    function submitBooking(e) {
      e.preventDefault();
      const roomId = document.getElementById('booking-room-id').value;
      const name = document.getElementById('booking-name').value;
      const nim = document.getElementById('booking-nim').value;
      const prodi = document.getElementById('booking-prodi').value;
      const wa = document.getElementById('booking-wa').value;
      const category = document.getElementById('booking-category').value;
      const day = document.getElementById('booking-day').value;
      const start = document.getElementById('booking-start').value;
      const end = document.getElementById('booking-end').value;
      const guarantee = document.getElementById('booking-guarantee').value;
      const purpose = document.getElementById('booking-purpose').value;

      const ticketNum = `BOOK-${new Date().getFullYear()}${String(new Date().getMonth()+1).padStart(2,'0')}${String(new Date().getDate()).padStart(2,'0')}-${Math.floor(100 + Math.random()*900)}`;

      const newBooking = {
        id: ticketNum,
        roomId, name, nim, prodi, wa, category, day, start, end, guarantee, purpose,
        status: 'PENDING',
        submittedAt: new Date().toISOString()
      };

      bookings.unshift(newBooking);
      localStorage.setItem('kelaskita_bookings', JSON.stringify(bookings));

      updateMyBookingsCount();
      closeBookingModal();
      document.getElementById('booking-form').reset();

      alert(`✅ Pengajuan Peminjaman Ruang Berhasil Dikirim!\\n\\nNomor Tiket: ${ticketNum}\\nRuangan: ${roomId}\\nWaktu: ${day}, ${start} - ${end} WIB\\n\\nStatus saat ini: MENUNGGU PERSETUJUAN (ACC) OPERATOR SARPRAS.\\nSilakan cek status di tombol 'Lihat Pengajuan Saya'.`);
    }

    // Modal Pelacak Pengajuan Mahasiswa
    function openMyBookingsModal() {
      renderMyBookings();
      const modal = document.getElementById('my-bookings-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeMyBookingsModal() {
      const modal = document.getElementById('my-bookings-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    function updateMyBookingsCount() {
      const bList = JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');
      const badge = document.getElementById('my-bookings-count-badge');
      if (badge) badge.textContent = bList.length;
    }

    function renderMyBookings() {
      const bList = JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');
      const container = document.getElementById('my-bookings-list');
      if (!container) return;

      if (bList.length === 0) {
        container.innerHTML = `
          <div class="p-8 text-center bg-rose-50/50 rounded-2xl border border-rose-100 text-slate-500 space-y-2">
            <i class="fa-solid fa-clipboard text-3xl text-rose-300"></i>
            <div class="font-bold text-slate-800 text-sm">Belum Ada Pengajuan Peminjaman Ruang</div>
            <p class="text-xs text-slate-500">Pilih salah satu ruangan kosong di tab Cari Ruang Kelas dan klik tombol 'Pinjam Ruang Ini'.</p>
          </div>
        `;
        return;
      }

      let html = '';
      bList.forEach(item => {
        let badgeHtml = '';
        if (item.status === 'APPROVED') {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-emerald-100 text-emerald-800 border border-emerald-300"><i class="fa-solid fa-check-circle mr-1"></i> DISETUJUI &bull; KUNCI SIAP DIAMBIL</span>';
        } else if (item.status === 'REJECTED') {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-rose-100 text-rose-800 border border-rose-300"><i class="fa-solid fa-ban mr-1"></i> DITOLAK OPERATOR</span>';
        } else {
          badgeHtml = '<span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300"><i class="fa-solid fa-clock mr-1"></i> MENUNGGU ACC OPERATOR</span>';
        }

        html += `
          <div class="p-4 rounded-2xl border ${item.status === 'APPROVED' ? 'bg-emerald-50/20 border-emerald-200' : item.status === 'REJECTED' ? 'bg-rose-50/20 border-rose-200' : 'bg-white border-rose-100'} shadow-2xs space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="font-mono font-bold text-xs text-slate-600">${item.id}</span>
                <span class="px-2 py-0.5 rounded-full bg-rose-50 text-upi-red font-bold text-[10px]">${item.category || 'Peminjaman'}</span>
              </div>
              ${badgeHtml}
            </div>

            <div class="flex items-start justify-between">
              <div>
                <h4 class="font-black text-slate-900 text-sm sm:text-base">${item.roomId}</h4>
                <div class="text-xs text-slate-600 font-medium">Pemohon: ${item.name} (${item.nim}) &bull; ${item.prodi || 'UPI'}</div>
              </div>
              <div class="text-right text-xs font-mono font-bold text-upi-red">
                ${item.day}, ${item.start} - ${item.end} WIB
              </div>
            </div>

            <div class="text-xs text-slate-500 pt-1 border-t border-rose-50 flex items-center justify-between">
              <span>Jaminan: <strong>${item.guarantee || 'KTM'}</strong> | Keperluan: "${item.purpose || '-'}"</span>
              ${
                item.status === 'PENDING'
                  ? `<button onclick="cancelMyBooking('${item.id}')" class="text-rose-600 hover:underline font-bold text-[11px] cursor-pointer">Batalkan</button>`
                  : ''
              }
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
    }

    function cancelMyBooking(id) {
      if (confirm('Batalkan pengajuan peminjaman ruangan ini?')) {
        let bList = JSON.parse(localStorage.getItem('kelaskita_bookings') || '[]');
        bList = bList.filter(b => b.id !== id);
        localStorage.setItem('kelaskita_bookings', JSON.stringify(bList));
        updateMyBookingsCount();
        renderMyBookings();
      }
    }"""

content = content.replace(old_js_booking, new_js_booking, 1)
print("Updated JS booking logic in index.html")

# In DOMContentLoaded, call updateMyBookingsCount
if 'updateMyBookingsCount();' not in content:
    content = content.replace('updateClockDisplay();', 'updateClockDisplay();\n      updateMyBookingsCount();', 1)
    print("Added updateMyBookingsCount to DOMContentLoaded")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("index.html updated successfully! Length:", len(content))
