$ErrorActionPreference = 'Stop'
python -m pip install -e ".[desktop]"
python -m pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name AuthenticatingLion desktop/main.py
Write-Host "Executável criado em dist/AuthenticatingLion.exe"
