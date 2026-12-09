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

# Build template
with open('template_modern_red.html', 'w', encoding='utf-8') as f:
    pass

print("Script ready to generate new template.")
