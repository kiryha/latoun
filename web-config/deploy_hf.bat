@echo off
setlocal
cd /d "%~dp0"
python scripts\deploy_hf.py %*
exit /b %errorlevel%
