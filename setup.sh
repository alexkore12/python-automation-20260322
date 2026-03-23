#!/bin/bash
# Setup script para Python Automation

set -e

echo "📦 Configurando Python Automation..."

# Check Python
python3 --version || { echo "❌ Python 3 requerido"; exit 1; }

# Create venv
[ -d "venv" ] || python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt 2>/dev/null || pip install requests pandas schedule

# Create .env from example
[ -f ".env.example" ] && [ ! -f ".env" ] && cp .env.example .env

echo "✅ Setup completado!"
echo "Run: python3 main.py"