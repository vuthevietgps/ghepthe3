@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting application...
python main.py

pause
