@echo off
echo ===============================
echo   Budget App - Auto Starter
echo ===============================

REM Check if venv folder exists
IF NOT EXIST venv (
    echo Creating virtual environment...
    python -m venv venv
    echo Installing requirements...
    call venv\Scripts\activate
    pip install --upgrade pip
    pip install -r requirements.txt
) ELSE (
    echo Virtual environment already exists.
)

echo Starting Budget App...
call venv\Scripts\activate
streamlit run app_streamlit.py

pause
