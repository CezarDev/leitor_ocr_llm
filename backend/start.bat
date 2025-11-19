@echo off
echo Iniciando Backend...
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
if not exist .env copy env.example .env
python main.py
pause

