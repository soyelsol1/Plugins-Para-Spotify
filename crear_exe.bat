@echo off
cd /d "%~dp0"
python -m pip install --upgrade pyinstaller
python -m PyInstaller --onefile --noconsole --clean ^
  --name "Plugins para Spotify" ^
  --icon "icono.ico" ^
  --add-data "Instalar-Spicetify.hta;." ^
  --add-data "icono.ico;." ^
  launcher.py
echo.
echo Listo. El programa esta en la carpeta dist\Plugins para Spotify.exe
pause
