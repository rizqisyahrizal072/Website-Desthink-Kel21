@echo off
title Menjalankan Portal Operator KelasKita UPI Kampus di Cibiru...
echo ========================================================
echo    Menjalankan Portal Operator Akademik di Google Chrome
echo    Command Center, Pusat Monitoring & Spreadsheet Master
echo ========================================================
echo.
echo 1. Memastikan server lokal berjalan...
start "" python webkelaskita.py
timeout /t 2 >nul

echo 2. Membuka Portal Operator di Google Chrome...
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" "http://localhost:8000/operator.html"

echo.
echo Selesai! Portal Operator Akademik sudah terbuka.
echo Link: http://localhost:8000/operator.html
echo Silakan login menggunakan akun yang terdaftar.
echo ========================================================
pause
