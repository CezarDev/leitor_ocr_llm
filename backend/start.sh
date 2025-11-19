#!/bin/bash
echo "Iniciando Backend..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
if [ ! -f .env ]; then
    cp env.example .env
fi
python main.py

