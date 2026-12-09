import json
import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert Announcement Banner after </nav>
banner_html = """
  <!-- ========================================================================= -->
  <!-- BANNER PENGUMUMAN DARI OPERATOR AKADEMIK (DISIARKAN DARI OPERATOR.HTML)    -->
  <!-- ========================================================================= -->
  <div id="operator-announcement-banner" class="hidden bg-amber-500 text-slate-950 font-bold px-4 py-3 shadow-md border-b-2 border-amber-600 no-print transition duration-300">
    <div class="max-w-7xl mx-auto flex items-center justify-between gap-3 text-xs sm:text-sm">
      <div class="flex items-center gap-2.5">
        <span class="w-2.5 h-2.5 rounded-full bg-slate-950 animate-ping"></span>
        <i class="fa-solid fa-bullhorn text-base"></i>
        <span><strong>PENGUMUMAN RESMI OPERATOR AKADEMIK:</strong> <span id="announcement-text"></span></span>
        <span id="announcement-time" class="text-[11px] bg-slate-950 text-white px-2 py-0.5 rounded-full font-mono ml-1 hidden sm:inline"></span>
      </div>
      <button onclick="document.getElementById('operator-announcement-banner').classList.add('hidden')" class="hover:text-white cursor-pointer text-base p-1" title="Tutup pengumuman">
        <i class="fa-solid fa-xmark"></i>
      </button>
    </div>
  </div>
"""

if 'id="operator-announcement-banner"' not in content:
    content = content.replace('</nav>', '</nav>\n' + banner_html, 1)
    print("Added operator announcement banner")

# 2. Add announcement check & override logic to JavaScript
js_enhancements = """
    // =========================================================================
    // KONEKSI KE OPERATOR: BROADCAST PENGUMUMAN & STATUS OVERRIDE DARING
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
"""

if 'function checkOperatorAnnouncement()' not in content:
    content = content.replace('function renderLivePerkuliahan() {', js_enhancements + '\n    function renderLivePerkuliahan() {', 1)
    print("Added checkOperatorAnnouncement function")

# 3. Add operatorOverrides check in renderLivePerkuliahan
old_render_start = "const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.day === currentDay);"
new_render_start = """const daySchedules = CIBIRU_SCHEDULES_MASTER.filter(s => s.day === currentDay);
      const operatorOverrides = JSON.parse(localStorage.getItem('kelaskita_overrides') || '{}');"""

if 'const operatorOverrides = JSON.parse' not in content:
    content = content.replace(old_render_start, new_render_start, 1)
    print("Added operatorOverrides in renderLivePerkuliahan")

# In checking class active:
old_cancel_check = "const isCancelled = cancelledClasses.includes(cancelKey);"
new_cancel_check = """const isCancelled = cancelledClasses.includes(cancelKey) || (operatorOverrides[sch.id] && operatorOverrides[sch.id].status === 'ONLINE');"""

if 'operatorOverrides[sch.id]' not in content:
    content = content.replace(old_cancel_check, new_cancel_check, 1)
    print("Added override check for cancelled/online classes")

# 4. In DOMContentLoaded, call checkOperatorAnnouncement()
if 'checkOperatorAnnouncement();' not in content:
    content = content.replace('updateClockDisplay();', 'updateClockDisplay();\n      checkOperatorAnnouncement();', 1)
    print("Added checkOperatorAnnouncement call to DOMContentLoaded")

# 5. Dynamic Mading status in renderProker
old_badge = '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800"><i class="fa-solid fa-check-circle mr-1"></i> RESMI</span>'
new_badge = """${
                p.status === 'APPROVED'
                  ? '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800"><i class="fa-solid fa-check-circle mr-1"></i> RESMI DISETUJUI</span>'
                  : p.status === 'REJECTED'
                  ? '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-rose-100 text-rose-800"><i class="fa-solid fa-ban mr-1"></i> DITOLAK</span>'
                  : '<span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-100 text-amber-800"><i class="fa-solid fa-clock mr-1"></i> MENUNGGU ACC</span>'
              }"""

if 'MENUNGGU ACC' not in content:
    content = content.replace(old_badge, new_badge, 1)
    print("Updated proker badge status")

# Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html successfully! Length:", len(content))
