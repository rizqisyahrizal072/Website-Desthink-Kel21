@echo off
title Menjalankan KelasKita UPI Kampus di Cibiru...
echo ========================================================
echo    Menjalankan KelasKita UPI Cibiru di Google Chrome
echo    Portal Terpadu Jadwal, Data Real & Ruang Kelas
echo ========================================================
echo.
echo 1. Memulai server lokal KelasKita...
start "" python webkelaskita.py
timeout /t 2 >nul

echo 2. Membuka Portal Mahasiswa di Google Chrome...
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" "http://localhost:8000/index.html"

echo.
echo ========================================================
echo Selesai! Web KelasKita sudah terbuka di Google Chrome.
echo.
echo - Portal Mahasiswa : http://localhost:8000/index.html
echo - Portal Operator  : http://localhost:8000/operator.html
echo - Halaman Login    : http://localhost:8000/login.html
echo ========================================================
timeout /t 5 >nul
