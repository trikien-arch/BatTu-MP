@echo off
chcp 65001 >nul
set NO_MKDOCS_2_WARNING=1
cd /d "%~dp0"
echo =====================================================================
echo   DONG BO KHO OBSIDIAN + MKDOCS LEN GITHUB (trikien-arch/BatTu-MP)
echo =====================================================================
echo.
python -X utf8 sync_github.py
echo.
pause
