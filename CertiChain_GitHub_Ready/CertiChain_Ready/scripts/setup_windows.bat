@echo off
cd /d "%~dp0.."
echo [1/4] Creating Python virtual environment...
if not exist .venv python -m venv .venv
call .venv\Scripts\activate
echo [2/4] Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo [3/4] Creating .env from defaults...
if not exist .env copy .env.example .env >nul
if not exist database mkdir database
if not exist storage\certificates mkdir storage\certificates
if not exist storage\qr mkdir storage\qr
echo [4/4] Initializing SQLite...
python -c "from backend.database import init_db; init_db(); print('Database ready')"
echo Setup complete. Start Ganache, then run deploy_windows.bat.
pause
