#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

RED='\033[1;31m'
GREEN='\033[1;32m'
RESET='\033[0m'

clear

echo -e "${RED}"
echo "========================================"
echo "       DEVX OSINT INTELLIGENCE"
echo "          CYBERFORGE LABS"
echo "========================================"
echo "Created & Powered by Devendra Mulewa"
echo -e "${RESET}"

echo "[+] Checking system dependencies..."

sudo apt update
sudo apt install -y python3 python3-venv figlet

echo "[+] Creating virtual environment..."

python3 -m venv venv

echo "[+] Installing Python dependencies..."

venv/bin/python -m pip install -r requirements.txt

echo -e "${GREEN}"
echo "[+] Installation Successful!"
echo "========================================"
echo "Run the following command:"
echo "venv/bin/python devx.py"
echo "========================================"
echo -e "${RESET}"
