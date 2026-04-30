@echo off
REM Get the directory where this bat file is located
set "SCRIPT_DIR=%~dp0"

REM Set input and output directories (same level as this bat file)
set "IN_DIR=%SCRIPT_DIR%in"
set "OUT_DIR=%SCRIPT_DIR%out"

REM Run the Python script with the two directory arguments
python "%SCRIPT_DIR%extract.py" "%IN_DIR%" "%OUT_DIR%"

pause
