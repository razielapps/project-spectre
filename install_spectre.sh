#!/bin/bash
echo "[+] Installing Project Spectre dependencies..."

# System updates
sudo apt update && sudo apt upgrade -y

# Essential tools
sudo apt install -y python3 python3-pip git wget curl nmap masscan

# Install RustScan
echo "[+] Installing RustScan..."
wget -q https://github.com/RustScan/RustScan/releases/download/2.0.1/rustscan_2.0.1_amd64.deb
sudo dpkg -i rustscan_2.0.1_amd64.deb 2>/dev/null || true
sudo apt install -f -y
rm -f rustscan_2.0.1_amd64.deb

# Python dependencies
echo "[+] Installing Python dependencies..."
pip3 install requests beautifulsoup4 python-nmap dnspython whois schedule argparse

# Create directory structure
echo "[+] Creating directory structure..."
mkdir -p spectre_reports spectre_logs spectre_wordlists

# Create default configuration
echo "[+] Creating default configuration files..."

# config.py
if [ ! -f config.py ]; then
    cat > config.py << 'EOF'
#!/usr/bin/env python3
"""
Project Spectre - Configuration File
"""

import os
from pathlib import Path

class ScanConfig:
    SCAN_TIMEOUT = 300
    MAX_THREADS = 5
    STEALTH_DELAY_MIN = 2
    STEALTH_DELAY_MAX = 8
    DECOY_COUNT_MIN = 3
    DECOY_COUNT_MAX = 7
    CRITICAL_PORTS = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 
                      443, 445, 993, 995, 1723, 3306, 3389, 5432, 5900, 
                      5985, 5986, 8080, 8443, 9000, 27017, 28017]
    FULL_PORT_SCAN = "1-65535"
    QUICK_PORT_SCAN = "1-1000"
    MASSCAN_RATE = 1000
    NMAP_TIMING_TEMPLATE = "T2"

class PathConfig:
    BASE_DIR = Path(__file__).parent.absolute()
    REPORT_DIR = BASE_DIR / "spectre_reports"
    LOG_DIR = BASE_DIR / "spectre_logs"
    WORDLIST_DIR = BASE_DIR / "spectre_wordlists"
    TARGETS_FILE = BASE_DIR / "targets.txt"
    MAIL_CONFIG_FILE = BASE_DIR / "mail.txt"
    RESEARCHERS_FILE = BASE_DIR / "researchers.txt"
    
    @staticmethod
    def init_directories():
        for directory in [PathConfig.REPORT_DIR, PathConfig.LOG_DIR, PathConfig.WORDLIST_DIR]:
            directory.mkdir(exist_ok=True, parents=True)

class EmailConfig:
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    EMAIL_SUBJECT_PREFIX = "[SPECTRE] Reconnaissance Report - "

class SecurityConfig:
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0'
    ]
    TOR_PROXIES = ["socks5://127.0.0.1:9050"]
    DNS_SERVERS = ['1.1.1.1', '8.8.8.8']

class MonitoringConfig:
    AVAILABLE_INTERVALS = [0.5, 1, 2, 3, 4, 5, 6, 12, 24]
    INTERVAL_NAMES = {
        0.5: "30 minutes", 1: "1 hour", 2: "2 hours", 3: "3 hours",
        4: "4 hours", 5: "5 hours", 6: "6 hours", 12: "12 hours", 24: "24 hours"
    }
    DEFAULT_INTERVAL = 24

# Initialize directories
PathConfig.init_directories()
EOF
    echo "Created config.py"
fi

# targets.txt
if [ ! -f targets.txt ]; then
    cat > targets.txt << 'EOF'
# Add targets (IPs or domains) one per line
# example.com
# 192.168.1.1
scanme.nmap.org  # Public test server
EOF
    echo "Created targets.txt"
fi

# mail.txt
if [ ! -f mail.txt ]; then
    cat > mail.txt << 'EOF'
# SMTP Configuration
smtp_server=smtp.gmail.com
smtp_port=587
username=your_email@gmail.com
password=your_app_password
from_email=your_email@gmail.com
EOF
    echo "Created mail.txt (configure before use)"
fi

# researchers.txt
if [ ! -f researchers.txt ]; then
    cat > researchers.txt << 'EOF'
# Add researcher emails (one per line)
# researcher1@example.com
# researcher2@example.com
EOF
    echo "Created researchers.txt"
fi

# Download wordlists
echo "[+] Downloading wordlists..."
cd spectre_wordlists
wget -q https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/common.txt -O common.txt 2>/dev/null || true
wget -q https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/DNS/subdomains-top1million-110000.txt -O subdomains.txt 2>/dev/null || true

# Create default wordlists if download failed
if [ ! -s common.txt ]; then
    cat > common.txt << 'EOF'
admin
login
wp-admin
test
api
.git
.env
config.php
phpinfo.php
robots.txt
EOF
fi

if [ ! -s subdomains.txt ]; then
    cat > subdomains.txt << 'EOF'
www
mail
ftp
admin
test
api
secure
vpn
webmail
portal
EOF
fi

cd ..

# Make script executable
chmod +x spectre.py

echo ""
echo "[+] Installation complete!"
echo ""
echo "QUICK START:"
echo "1. Edit targets.txt with your targets"
echo "2. Run: sudo python3 spectre.py --help"
echo "3. Run interactive mode: sudo python3 spectre.py"
echo ""
echo "RECOMMENDED EXTERNAL TOOLS (optional):"
echo "  go, nuclei, ffuf, amass, subfinder, shodan-cli"
echo ""