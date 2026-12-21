@echo off
if "%~1"=="" (echo Drag an upload.json file onto this icon. & pause & exit /b)
"%~dp0.venv\Scripts\python" "%~dp0yt_upload.py" "%~1"
pause
