@echo off
chcp 65001 >nul
set "VAULT_PATH=%~dp0docs"
echo Dang mo Obsidian...
echo Neu Obsidian hien hop thoai chon Vault lan dau, chon "Open folder as vault" va tro toi:
echo   %VAULT_PATH%
echo.
if exist "%LOCALAPPDATA%\Programs\obsidian\Obsidian.exe" (
    start "" "%LOCALAPPDATA%\Programs\obsidian\Obsidian.exe" "obsidian://open?path=D%3A%2FHUYEN-HOC%2FTL-Thanh%20Hung%20Le%2F01_OBSIDIAN_MKDOCS_MANH_PHAI%2Fdocs"
) else (
    start "" "obsidian://open?path=D%3A%2FHUYEN-HOC%2FTL-Thanh%20Hung%20Le%2F01_OBSIDIAN_MKDOCS_MANH_PHAI%2Fdocs"
)
