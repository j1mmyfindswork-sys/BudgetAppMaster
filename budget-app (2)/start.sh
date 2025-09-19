#!/bin/bash
echo "==============================="
echo "  Budget App - Auto Starter"
echo "==============================="

# Check if venv exists
if [ ! -d "venv" ]; then
  echo "Creating virtual environment..."
  python3 -m venv venv
  source venv/bin/activate
  echo "Installing requirements..."
  pip install --upgrade pip
  pip install -r requirements.txt
else
  echo "Virtual environment already exists."
  source venv/bin/activate
fi

echo "Starting Budget App..."
streamlit run app_streamlit.py
