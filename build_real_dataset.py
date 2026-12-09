import zipfile
import xml.etree.ElementTree as ET
import json
import re

xlsx_path = r'C:\Users\Kang Cilord\.gemini\antigravity\brain\0baceae1-d619-4861-9483-52cdeafcd7d6\.user_uploaded\media_1794204271353_ea95386e.xlsx'
NS = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

ROOM_MAPPING = {
    '20.4B.02.002': {'code': 'B2.002', 'name': 'Ruang B2.002', 'loc': 'Gedung B Lantai 2'},
    '20.4B.02.006': {'code': 'B2.006', 'name': 'Ruang B2.006', 'loc': 'Gedung B Lantai 2'},
    '20.4B.02.007': {'code': 'B2.007', 'name': 'Ruang B2.007', 'loc': 'Gedung B Lantai 2'},
    '20.4B.03.000': {'code': 'B3.000', 'name': 'Ruang B3.000', 'loc': 'Gedung B Lantai 3'},
    '20.4B.03.001': {'code': 'B3.001', 'name': 'Ruang B3.001', 'loc': 'Gedung B Lantai 3'},
    '20.4B.03.002': {'code': 'B3.002', 'name': 'Ruang B3.002', 'loc': 'Gedung B Lantai 3'},
    '20.4B.03.006': {'code': 'B3.006', 'name': 'Ruang B3.006', 'loc': 'Gedung B Lantai 3'},
    '20.4B.03.007': {'code': 'B3.007', 'name': 'Ruang B3.007', 'loc': 'Gedung B Lantai 3'},
    '20.4B.04.000': {'code': 'B4.000', 'name': 'Ruang B4.000', 'loc': 'Gedung B Lantai 4'},
    '20.4B.04.001': {'code': 'B4.001', 'name': 'Ruang B4.001', 'loc': 'Gedung B Lantai 4'},
    '20.4B.04.002': {'code': 'B4.002', 'name': 'Ruang B4.002', 'loc': 'Gedung B Lantai 4'},
    '20.4B.04.005': {'code': 'B4.005', 'name': 'Ruang B4.005', 'loc': 'Gedung B Lantai 4'},
    '20.4B.04.006': {'code': 'B4.006', 'name': 'Ruang B4.006', 'loc': 'Gedung B Lantai 4'},
    '20.4B.05.000': {'code': 'B5.000', 'name': 'Ruang B5.000', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.001': {'code': 'B5.001', 'name': 'Ruang B5.001', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.002': {'code': 'B5.002', 'name': 'Ruang B5.002', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.005': {'code': 'B5.005', 'name': 'Ruang B5.005', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.006': {'code': 'B5.006', 'name': 'Ruang B5.006', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.007': {'code': 'B5.007', 'name': 'Ruang B5.007', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.008': {'code': 'B5.008', 'name': 'Ruang B5.008', 'loc': 'Gedung B Lantai 5'},
    '20.4B.05.009': {'code': 'B5.009', 'name': 'Ruang B5.009', 'loc': 'Gedung B Lantai 5'},
    '20.4E.03.000': {'code': 'E3.000', 'name': 'Ruang E3.000', 'loc': 'Gedung E Lantai 3'},
    '20.4E.03.001': {'code': 'E3.001', 'name': 'Ruang E3.001', 'loc': 'Gedung E Lantai 3'},
    '20.4E.03.002': {'code': 'E3.002', 'name': 'Ruang E3.002', 'loc': 'Gedung E Lantai 3'},
    '20.4E.03.003': {'code': 'E3.003', 'name': 'Ruang E3.003', 'loc': 'Gedung E Lantai 3'},
    '20.4E.02.006': {'code': 'E2.006', 'name': 'Labkom RPL', 'loc': 'Gedung E Lantai 2'},
    '20.4E.02.005': {'code': 'E2.005', 'name': 'Labkom iMac RPL', 'loc': 'Gedung E Lantai 2'},
    '20.4E.02.001': {'code': 'E2.001', 'name': 'Labkom PGSD', 'loc': 'Gedung E Lantai 2'},
    '20.4E.01.004': {'code': 'E1.004', 'name': 'Lab Robotika & Jaringan', 'loc': 'Gedung E Lantai 1'},
    '20.4F.01.003': {'code': 'F1.003', 'name': 'Lab IPA', 'loc': 'Gedung F Lantai 1'},
    '20.4D.01.003': {'code': 'D1.003', 'name': 'Lab PGPAUD', 'loc': 'Gedung D Lantai 1'},
    '20.4A.03.011': {'code': 'A3.011', 'name': 'Lab Inovasi & Media', 'loc': 'Gedung A Lantai 3'},
    '20.4A.03.006': {'code': 'A3.006', 'name': 'Lab Multimedia', 'loc': 'Gedung A Lantai 3'},
}

def clean_time(val):
    if not val:
        return ""
    val = str(val).strip().replace(',', '.')
    m = re.match(r'(\d{1,2})[.:](\d{2})', val)
    if m:
        h = int(m.group(1))
        mins = m.group(2)
        return f"{h:02d}:{mins}"
    return val

def clean_day(val):
    if not val:
        return ""
    v = str(val).strip()
    if 'senin' in v.lower(): return 'Senin'
    if 'selasa' in v.lower() or 'seasa' in v.lower(): return 'Selasa'
    if 'rabu' in v.lower(): return 'Rabu'
    if 'kamis' in v.lower(): return 'Kamis'
    if 'jum' in v.lower(): return 'Jumat'
    if 'sabtu' in v.lower(): return 'Sabtu'
    if 'minggu' in v.lower(): return 'Minggu'
    return v.capitalize()

def parse_all():
    with zipfile.ZipFile(xlsx_path) as z:
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            sst_root = ET.fromstring(z.read('xl/sharedStrings.xml'))
            for si in sst_root.findall('ns:si', NS):
                texts = [t.text for t in si.findall('.//ns:t', NS) if t.text]
                shared_strings.append("".join(texts))

        wb_root = ET.fromstring(z.read('xl/workbook.xml'))
        rels_root = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        rel_map = {rel.attrib['Id']: rel.attrib['Target'] for rel in rels_root.findall('.//{http://schemas.openxmlformats.org/package/2006/relationships}Relationship')}

        sheets = {}
        for s in wb_root.findall('.//ns:sheet', NS):
            name = s.attrib['name']
            r_id = s.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']
            t = rel_map[r_id]
            if not t.startswith('xl/'): t = 'xl/' + t
            sheets[name] = t

        prodi_info = {
            'PMM': {'key': 'PMM', 'name': 'S1 Pendidikan Multimedia'},
            'RPL': {'key': 'RPL', 'name': 'S1 Rekayasa Perangkat Lunak'},
            'Tekkom': {'key': 'TEKKOM', 'name': 'S1 Teknik Komputer'},
            'PGSD': {'key': 'PGSD', 'name': 'S1 Pendidikan Guru SD'},
            'PGPAUD': {'key': 'PGPAUD', 'name': 'S1 Pendidikan Guru PAUD'},
            'Magister': {'key': 'S2_PGSD', 'name': 'S2 Pendidikan Guru SD'}
        }

        master_schedules = []
        seen = set()
        item_id = 1

        for sheet_name, p_meta in prodi_info.items():
            if sheet_name not in sheets:
                continue
            root = ET.fromstring(z.read(sheets[sheet_name]))
            
            for r in root.findall('.//ns:row', NS):
                cells = {}
                for c in r.findall('ns:c', NS):
                    ref = c.attrib['r']
                    col = re.match(r'([A-Z]+)', ref).group(1)
                    val_el = c.find('ns:v', NS)
                    t_attr = c.attrib.get('t')
                    if val_el is not None and val_el.text:
                        val = val_el.text
                        if t_attr == 's':
                            val = shared_strings[int(val)]
                        cells[col] = val
                    else:
                        is_inline = c.find('.//ns:t', NS)
                        if is_inline is not None and is_inline.text:
                            cells[col] = is_inline.text
                
                day_raw = cells.get('A', '')
                if not any(day_name in day_raw.lower() for day_name in ['senin', 'selasa', 'seasa', 'rabu', 'kamis', 'jum', 'sabtu']):
                    continue
                
                day = clean_day(day_raw)
                start = clean_time(cells.get('B', ''))
                end = clean_time(cells.get('C', ''))
                class_code = str(cells.get('D', '')).strip()
                room_raw = str(cells.get('E', '')).strip()
                course_code = str(cells.get('F', '')).strip()
                course_name = str(cells.get('G', '')).strip()
                sks = cells.get('H', '')
                try:
                    sks_num = int(float(sks))
                except Exception:
                    sks_num = 2
                
                smt = cells.get('I', '')
                try:
                    smt_num = int(float(smt))
                except Exception:
                    smt_num = 1
                
                lecturer_code = str(cells.get('J', '')).strip()
                lecturer_name = str(cells.get('K', '')).strip()
                
                # Check optional lecturer 2
                lecturer_code_2 = str(cells.get('L', '')).strip()
                lecturer_name_2 = str(cells.get('M', '')).strip()
                full_lecturer = lecturer_name
                if lecturer_name_2 and lecturer_name_2 not in ['', 'None']:
                    full_lecturer += f" & {lecturer_name_2}"

                # Normalize room info
                room_meta = ROOM_MAPPING.get(room_raw)
                if room_meta:
                    room_id = room_meta['code']
                    room_name = room_meta['name']
                    location = room_meta['loc']
                else:
                    room_id = room_raw
                    room_name = f"Ruang {room_raw}"
                    location = "Kampus UPI Cibiru"

                # Deduplication key
                dedup_key = (p_meta['key'], day, start, end, class_code, course_code, room_id)
                if dedup_key in seen:
                    continue
                seen.add(dedup_key)

                # Class group letter (A, B, C, D, E, F)
                class_group_match = re.search(r'([A-Z])(?:\s|$)', class_code)
                class_group = class_group_match.group(1) if class_group_match else 'A'

                master_schedules.append({
                    'id': f"SCH-REAL-{item_id}",
                    'prodiKey': p_meta['key'],
                    'prodi': p_meta['name'],
                    'classGroup': class_group,
                    'classCode': class_code,
                    'semester': smt_num,
                    'courseCode': course_code,
                    'course': course_name,
                    'type': 'Praktikum' if any(w in course_name.lower() for w in ['lab', 'praktik', 'pemrograman', 'komputer', 'animasi', 'grafis', 'game', 'jaringan']) else 'Teori',
                    'sks': sks_num,
                    'lecturerCode': lecturer_code,
                    'lecturer': full_lecturer,
                    'day': day,
                    'start': start,
                    'end': end,
                    'roomId': room_id,
                    'roomName': room_name,
                    'location': location
                })
                item_id += 1

        print(f"Total Master Schedules extracted: {len(master_schedules)}")
        
        # Breakdown by Prodi
        from collections import Counter
        print("By Prodi:", Counter(x['prodiKey'] for x in master_schedules))
        print("By Day:", Counter(x['day'] for x in master_schedules))
        print("By ClassGroup:", Counter(x['classGroup'] for x in master_schedules))

        with open('real_schedules_master.json', 'w', encoding='utf-8') as out:
            json.dump(master_schedules, out, indent=2, ensure_ascii=False)
        print("Saved real_schedules_master.json!")

parse_all()
