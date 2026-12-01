@echo off
title Fe3O4@SiO2-HA Dashboard - Safa
echo ========================================================
echo   جاري تشغيل لوحة التحكم الخاصة بالباحثة: صفا...
echo ========================================================
pip install -r requirements.txt
echo.
python -m streamlit run gui_app.py
pause
