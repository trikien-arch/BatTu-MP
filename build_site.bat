@echo off
chcp 65001 >nul
set NO_MKDOCS_2_WARNING=1
cd /d "%~dp0"
echo Dang xuat ban web tinh MkDocs vao thu muc site\ ...
python -m mkdocs build --strict
if %errorlevel% equ 0 (
    echo.
    echo [THANH CONG] Da xuat xong web tinh tai: "%~dp0site\index.html"
) else (
    echo.
    echo [LOI] Qua trinh build gap loi, vui long kiem tra thong bao phia tren.
)
pause
