@echo off
cd /d "%~dp0"
echo Editor de reels - servidor local en http://localhost:8080
echo Para cerrarlo, cerra esta ventana.
where npx >nul 2>nul
if not errorlevel 1 goto node
where python >nul 2>nul
if not errorlevel 1 goto python
echo No se encontro Node.js ni Python. Instala Node.js desde https://nodejs.org/es y volve a abrir este archivo.
pause
goto :eof

:node
npx --yes http-server -c-1 -p 8080 -o
goto :eof

:python
start "" http://localhost:8080
python -m http.server 8080
