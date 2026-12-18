@echo off
cd /d "%~dp0"
echo App: http://localhost:8000/index.html
where py >nul 2>nul
if %errorlevel%==0 (py -m http.server 8000 --bind 127.0.0.1) else (python -m http.server 8000 --bind 127.0.0.1)
pause
