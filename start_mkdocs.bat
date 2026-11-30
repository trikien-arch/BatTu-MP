@echo off
chcp 65001 >nul
set NO_MKDOCS_2_WARNING=1
cd /d "%~dp0"
echo =====================================================================
echo   KHOI CHAY MKDOCS MATERIAL — KHO NGHIEN CUU MANH PHAI BAT TU
echo   Dia chi truy cap: http://127.0.0.1:8000
echo   Nhan Ctrl + C trong cua so nay de dung server.
echo =====================================================================
start "" /b cmd /c "timeout /t 3 /nobreak >nul && start http://127.0.0.1:8000"
python -m mkdocs serve -a 127.0.0.1:8000
pause
