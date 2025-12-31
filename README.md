
# 🔍 Project Spectre v2.1 - Elite Reconnaissance Pipeline

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-educational-purple)
![Platform](https://img.shields.io/badge/platform-Kali%20Linux-red)
![Status](https://img.shields.io/badge/status-production-green)
![CLI Support](https://img.shields.io/badge/CLI-comprehensive-orange)

**Project Spectre** is an advanced, stealthy reconnaissance pipeline designed for authorized security assessments. This elite tool performs comprehensive deep scanning and enumeration while maintaining operational security through sophisticated evasion techniques. Now with enhanced command-line interface and externalized configuration.

## 📋 Table of Contents
- [✨ Features](#-features)
- [🚀 Quick Start](#-quick-start)
- [🛠️ Installation](#️-installation)
- [⚙️ Configuration](#️-configuration)
- [📖 Usage](#-usage)
- [🔧 Tools Integration](#-tools-integration)
- [📊 Reporting](#-reporting)
- [⚖️ Legal & Ethical Use](#️-legal--ethical-use)
- [📁 Project Structure](#-project-structure)
- [🧪 Testing](#-testing)
- [🔍 Troubleshooting](#-troubleshooting)
- [🔄 Updates](#-updates)

## ✨ Features

### 🔥 **Elite Reconnaissance Capabilities**
- **Multi-phase stealth scanning** with packet fragmentation, decoy IPs, and randomized timing
- **Deep service enumeration** for RDP, SMTP, SSH, HTTP/S, SMB, and 30+ other services
- **Metasploit integration** for vulnerability verification and exploit mapping
- **External tool orchestration** (Masscan, RustScan, Nuclei, Amass, FFUF)
- **Continuous monitoring** with configurable intervals (30min to 24hr)
- **Automated reporting** with email distribution
- **Dynamic target management** with live reloading

### 🎯 **Advanced Stealth Techniques**
- 5-level stealth configuration (1=fastest, 5=stealthiest)
- SYN/ACK/Window/Maimon scan randomization
- Packet fragmentation (`-f`, `--mtu 24`, `--data-length 200`)
- Source port randomization
- Decoy IP address spoofing (3-12 decoys based on stealth level)
- Tor proxy integration
- Rate limiting and intelligent delays
- User agent randomization

### ⚡ **Enhanced Command Line Interface**
- Comprehensive `--help` with examples
- Single argument or file-based target specification
- Flexible operation modes (one-time, continuous)
- Performance tuning options
- Debug and verbosity controls
- Dry-run simulation mode

### 📊 **Professional Reporting**
- Executive summaries with threat scoring
- Detailed vulnerability analysis
- Metasploit exploitation paths
- Actionable remediation recommendations
- Email distribution to research teams
- Multiple output formats (text, soon: JSON, HTML)

## 🚀 Quick Start

### **5-Minute Setup**
```bash
# 1. Clone or download the project
git clone https://github.com/yourusername/project-spectre.git
cd project-spectre

# 2. Run installation script
sudo ./install_spectre.sh

# 3. Configure targets
nano targets.txt  # Add your targets (one per line)

# 4. Run interactive mode
sudo python3 spectre.py
```

### **First Scan Example**
```bash
# Scan a test target (publicly available)
sudo python3 spectre.py --target scanme.nmap.org --one-time

# Or edit targets.txt and run:
sudo python3 spectre.py --one-time
```

## 🛠️ Installation

### **System Requirements**
- **Operating System**: Kali Linux 2023.x or newer (Ubuntu/Debian with manual setup)
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum (4GB recommended for large scans)
- **Storage**: 500MB free space for logs and reports
- **Permissions**: Root access for raw socket operations

### **Automatic Installation**
```bash
# Make installation script executable
chmod +x install_spectre.sh

# Run installation (requires sudo for package installation)
sudo ./install_spectre.sh
```

### **Manual Installation**
```bash
# 1. Install system dependencies
sudo apt update && sudo apt install -y \
    python3 python3-pip git nmap masscan \
    rustscan whatweb nikto golang-go

# 2. Install Python packages
pip3 install requests beautifulsoup4 python-nmap \
    dnspython whois schedule paramiko argparse

# 3. Install Go-based tools (optional)
export GOPATH=$HOME/go
export PATH=$PATH:$GOPATH/bin

go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install -v github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest
go install github.com/ffuf/ffuf@latest

# 4. Create directory structure
mkdir -p spectre_reports spectre_logs spectre_wordlists

# 5. Make script executable
chmod +x spectre.py
```

### **Verification**
```bash
# Check installation
python3 spectre.py --version

# Check external tools
python3 spectre.py --one-time --dry-run
```

## ⚙️ Configuration

### **Configuration Files Structure**
```
project-spectre/
├── config.py              # Main configuration (settings, paths, etc.)
├── targets.txt           # Target list (required)
├── mail.txt             # SMTP configuration (optional)
├── researchers.txt      # Email recipients (optional)
├── spectre_reports/     # Generated reports
├── spectre_logs/        # Operation logs
└── spectre_wordlists/   # Custom wordlists
```

### **1. `config.py` - Main Configuration**
Centralized configuration file with these sections:

```python
# Scan Configuration
class ScanConfig:
    SCAN_TIMEOUT = 300        # Per-target timeout (seconds)
    MAX_THREADS = 5           # Concurrent enumeration threads
    STEALTH_DELAY_MIN = 2     # Minimum delay between probes
    STEALTH_DELAY_MAX = 8     # Maximum delay between probes
    CRITICAL_PORTS = [21, 22, 23, 25, 53, 80, 110, ...]  # Ports for deep scan

# Path Configuration
class PathConfig:
    REPORT_DIR = "spectre_reports"    # Output directory for reports
    LOG_DIR = "spectre_logs"          # Log files directory
    WORDLIST_DIR = "spectre_wordlists"# Wordlists directory

# Security Configuration
class SecurityConfig:
    USER_AGENTS = [...]       # Custom user agents for stealth
    TOR_PROXIES = [...]       # Tor proxy addresses
    DNS_SERVERS = [...]       # DNS servers for randomization
```

### **2. `targets.txt` - Target Specification**
```txt
# Add targets (IPs or domains) one per line
# Comments start with #
example.com
192.168.1.105
target-organization.org
https://webapp.example.com  # URLs are parsed to extract domain
```

**Supported Formats:**
- IP addresses: `192.168.1.1`
- Domains: `example.com`
- URLs: `https://example.com` (domain extracted automatically)

### **3. `mail.txt` - Email Configuration**
```ini
smtp_server=smtp.gmail.com
smtp_port=587
username=your_email@gmail.com
password=your_app_password  # Use app-specific password
from_email=your_email@gmail.com
```

### **4. `researchers.txt` - Report Recipients**
```txt
# Add researcher emails (one per line)
security-team@example.com
researcher1@example.com
researcher2@example.com
```

## 📖 Usage

### **Command Line Interface**
Project Spectre offers a comprehensive CLI with extensive options:

#### **Basic Operations**
```bash
# Show help with all options
python3 spectre.py --help

# Show brief help
python3 spectre.py -h

# Show version
python3 spectre.py --version

# One-time scan with email
sudo python3 spectre.py --one-time --email

# Continuous monitoring every 6 hours
sudo python3 spectre.py --loop --interval 6 --email

# Scan single target with custom settings
sudo python3 spectre.py --target example.com --threads 10 --timeout 600

# Use specific tools
sudo python3 spectre.py --one-time --use-masscan --use-rustscan

# Debug mode
sudo python3 spectre.py --one-time --debug -v

# Dry run (simulation)
sudo python3 spectre.py --one-time --dry-run
```

#### **Performance Tuning**
```bash
# Increase threads for faster scanning
sudo python3 spectre.py --one-time --threads 10

# Adjust timeouts for slow networks
sudo python3 spectre.py --one-time --timeout 600

# Customize stealth delays
sudo python3 spectre.py --one-time --delay-min 1 --delay-max 5

# Set stealth level (1=fastest, 5=stealthiest)
sudo python3 spectre.py --one-time --stealth-level 4
```

#### **Scanning Options**
```bash
# Scan all 65535 ports (comprehensive but slower)
sudo python3 spectre.py --one-time --full-ports

# Scan only common ports (faster)
sudo python3 spectre.py --one-time --quick-ports

# Disable stealth techniques (not recommended)
sudo python3 spectre.py --one-time --no-stealth

# Force specific tools
sudo python3 spectre.py --one-time --use-masscan --use-rustscan

# Disable external tools
sudo python3 spectre.py --one-time --no-external-tools
```

#### **Output & Reporting**
```bash
# Enable email reports
sudo python3 spectre.py --one-time --email

# Disable email reports explicitly
sudo python3 spectre.py --one-time --no-email

# Custom report directory
sudo python3 spectre.py --one-time --report-dir /path/to/reports

# Custom log directory
sudo python3 spectre.py --one-time --log-dir /path/to/logs
```

#### **Debug & Verbosity**
```bash
# Verbose output (multiple levels)
sudo python3 spectre.py --one-time -v      # Level 1
sudo python3 spectre.py --one-time -vv     # Level 2
sudo python3 spectre.py --one-time -vvv    # Level 3

# Debug mode with detailed logging
sudo python3 spectre.py --one-time --debug

# Quiet mode (suppress non-essential output)
sudo python3 spectre.py --one-time --quiet

# Set tool timeout
sudo python3 spectre.py --one-time --tool-timeout 120
```

### **Interactive Mode**
When run without arguments, Spectre enters interactive mode:

```bash
sudo python3 spectre.py
```

**Interactive prompts:**
1. Operation mode selection (one-time or continuous)
2. Email notification preference
3. Monitoring interval (if continuous mode)
4. Confirmation before scanning

### **Examples**

#### **Example 1: Comprehensive Security Assessment**
```bash
# Full assessment with maximum stealth and email reports
sudo python3 spectre.py \
  --targets client_targets.txt \
  --one-time \
  --email \
  --stealth-level 5 \
  --full-ports \
  --threads 8 \
  --timeout 900 \
  --verbose
```

#### **Example 2: Continuous Monitoring**
```bash
# Monitor critical infrastructure every 2 hours
sudo python3 spectre.py \
  --targets critical_servers.txt \
  --loop \
  --interval 2 \
  --email \
  --stealth-level 3 \
  --threads 5 \
  --log-dir /var/log/spectre
```

#### **Example 3: Quick Vulnerability Check**
```bash
# Fast scan for immediate assessment
sudo python3 spectre.py \
  --target vulnerable-app.example.com \
  --one-time \
  --quick-ports \
  --stealth-level 1 \
  --threads 15 \
  --delay-min 0.5 \
  --delay-max 2
```

#### **Example 4: Debugging & Development**
```bash
# Debug mode with maximum verbosity
sudo python3 spectre.py \
  --target test.example.com \
  --one-time \
  --debug \
  -vvv \
  --dry-run  # Add for simulation only
```

### **Exit Codes**
- `0`: Success
- `1`: General error
- `2`: Configuration error
- `3`: Permission error
- `4`: Target validation error
- `130`: Interrupted by user (Ctrl+C)

## 🔧 Tools Integration

### **Integrated Tools Matrix**
| Tool | Purpose | Default | Recommended |
|------|---------|---------|-------------|
| **Nmap** | Port scanning, service detection | ✓ Required | ✓ Essential |
| **Masscan** | Ultra-fast port scanning | ✓ Auto-detected | ✓ Recommended |
| **RustScan** | Modern Rust-based scanner | ✓ Auto-detected | ✓ Recommended |
| **Nuclei** | Vulnerability scanning | ✗ Optional | ✓ Highly Recommended |
| **FFUF** | Web fuzzing | ✗ Optional | ✓ Recommended |
| **Amass** | Attack surface mapping | ✗ Optional | ✓ For external recon |
| **Subfinder** | Subdomain discovery | ✗ Optional | ✓ For external recon |
| **WhatWeb** | Web technology detection | ✓ Auto-detected | ✓ Useful |
| **Nikto** | Web server scanner | ✓ Auto-detected | ✓ Useful |
| **Shodan CLI** | Internet intelligence | ✗ Optional | ✓ For OSINT |
| **Censys CLI** | Attack surface management | ✗ Optional | ✓ For OSINT |

### **Tool Installation Commands**
```bash
# Masscan
sudo apt install masscan

# RustScan
wget https://github.com/RustScan/RustScan/releases/download/2.0.1/rustscan_2.0.1_amd64.deb
sudo dpkg -i rustscan_2.0.1_amd64.deb

# Go tools (if Go is installed)
export GOPATH=$HOME/go
export PATH=$PATH:$GOPATH/bin

go install -v github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest
go install github.com/ffuf/ffuf@latest
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest

# Python tools
pip3 install shodan censys
```

### **Metasploit Integration**
- Automatic CVE to module mapping
- Exploitability assessment
- Requires Metasploit Framework installed
- Simulated execution in educational mode
- Real RPC integration available (advanced)

## 📊 Reporting

### **Report Structure**
Each report includes these sections:

1. **Executive Summary**
   - Target overview
   - Open services count
   - Critical vulnerabilities
   - Threat score assessment

2. **Detailed Findings**
   - Open ports and services
   - Service versions and banners
   - Web technology stack
   - Discovered directories and files

3. **Vulnerability Assessment**
   - CVE mappings
   - Severity ratings (Critical, High, Medium, Low)
   - Exploit availability
   - Proof-of-concept references

4. **Metasploit Analysis**
   - Applicable modules
   - Exploitation paths
   - Post-exploitation opportunities

5. **Recommendations**
   - Immediate actions
   - Configuration hardening
   - Patch management
   - Monitoring suggestions

### **Report Locations**
```bash
# Default report location
spectre_reports/example_com_20240115_143022.txt

# Customizable via config.py or --report-dir
class PathConfig:
    REPORT_DIR = "custom_reports"  # Change in config.py
```

### **Email Reports**
When enabled, reports are:
- Sent to all addresses in `researchers.txt`
- Encrypted via TLS (STARTTLS)
- Embedded in email body (no attachments)
- Formatted for professional presentation
- Timestamped for audit trails

## ⚖️ Legal & Ethical Use

### **Authorized Use Cases**
- ✅ Authorized penetration testing engagements
- ✅ Security research in controlled lab environments
- ✅ Educational purposes (like this course project)
- ✅ Testing systems you own or administer
- ✅ Bug bounty programs with explicit scope
- ✅ Internal security assessments with management approval

### **Strictly Prohibited**
- ❌ Unauthorized scanning of any systems
- ❌ Testing systems without explicit written permission
- ❌ Scanning networks you don't own or manage
- ❌ Malicious activities or attacks
- ❌ Violating laws, regulations, or terms of service
- ❌ Data exfiltration or unauthorized access

### **Compliance Requirements**
Users must ensure compliance with:
- **Computer Fraud and Abuse Act (CFAA)**
- **General Data Protection Regulation (GDPR)**
- **Local and international cybersecurity laws**
- **Organizational security policies**
- **Service provider terms of service**

### **Educational Context**
This tool was developed as a **final school project** for an Ethical Hacking course. It demonstrates:
- Advanced reconnaissance methodology
- Tool integration and automation
- Stealth and evasion techniques
- Professional reporting
- Ethical considerations in security testing

## 📁 Project Structure

### **File Organization**
```
project-spectre/
├── spectre.py                 # Main script (2,500+ lines)
├── config.py                  # Centralized configuration
├── install_spectre.sh        # Automated installation
├── README.md                 # This documentation
│
├── targets.txt               # Target specifications
├── mail.txt                  # SMTP configuration
├── researchers.txt           # Email recipients
│
├── spectre_reports/          # Generated reports
│   ├── example_com_20240115_143022.txt
│   └── 192_168_1_105_20240115_143512.txt
│
├── spectre_logs/             # Operation logs
│   ├── spectre_20240115.log
│   └── error_20240115.log
│
├── spectre_wordlists/        # Custom wordlists
│   ├── common.txt
│   ├── subdomains.txt
│   └── api_endpoints.txt
│
└── test_environment/         # Testing utilities
    ├── test_metasploitable.sh
    ├── sample_targets.txt
    └── validate_scan.py
```

### **Key Components**
1. **`spectre.py`** - Main orchestration engine
2. **`config.py`** - All configuration settings
3. **`StealthEngine`** - Advanced evasion techniques
4. **`DeepEnumerator`** - Service-specific enumeration
5. **`ExternalTools`** - External tool integration
6. **`ReportGenerator`** - Professional reporting
7. **`MetasploitIntegration`** - Vulnerability verification

## 🧪 Testing

### **Test Environment Setup**
```bash
# Create test Metasploitable environment
cd test_environment
sudo ./test_metasploitable.sh

# Test with sample targets
sudo python3 spectre.py --targets sample_targets.txt --one-time --dry-run
```

### **Sample Test Configuration**
```bash
# test_targets.txt
scanme.nmap.org           # Public test server
192.168.56.101           # Metasploitable 1
192.168.56.102           # Metasploitable 2
testphp.vulnweb.com      # Public vulnerable test site
```

### **Validation Script**
```python
# test_environment/validate_scan.py
import subprocess
import json

def test_spectre_functionality():
    """Validate Spectre installation and basic functionality"""
    tests = [
        ("Version check", "python3 spectre.py --version"),
        ("Help display", "python3 spectre.py --help"),
        ("Dry run", "python3 spectre.py --target scanme.nmap.org --dry-run")
    ]
    
    for test_name, command in tests:
        print(f"Running: {test_name}")
        result = subprocess.run(command, shell=True, capture_output=True)
        if result.returncode == 0:
            print(f"  ✓ {test_name} passed")
        else:
            print(f"  ✗ {test_name} failed: {result.stderr}")
```

## 🔍 Troubleshooting

### **Common Issues & Solutions**

#### **Issue: Permission Denied Errors**
```bash
Error: "Permission denied" for raw socket operations
```
**Solution:**
```bash
# Run with sudo
sudo python3 spectre.py --one-time

# Or grant specific capabilities
sudo setcap cap_net_raw+ep /usr/bin/python3
```

#### **Issue: Missing Dependencies**
```bash
Error: ModuleNotFoundError: No module named 'dnspython'
```
**Solution:**
```bash
# Re-run installation
sudo ./install_spectre.sh

# Or install manually
pip3 install dnspython whois requests beautifulsoup4
```

#### **Issue: Scan Timeouts**
```bash
Error: Scan timed out after 300 seconds
```
**Solution:**
```bash
# Increase timeout
sudo python3 spectre.py --timeout 600

# Reduce thread count
sudo python3 spectre.py --threads 3

# Use quick scan mode
sudo python3 spectre.py --quick-ports
```

#### **Issue: Email Sending Fails**
```bash
Error: SMTPAuthenticationError: (535, b'5.7.8 Username and Password not accepted')
```
**Solution:**
1. Verify `mail.txt` format
2. Use app-specific passwords for Gmail
3. Check SMTP server settings
4. Test connectivity:
   ```bash
   telnet smtp.gmail.com 587
   ```

#### **Issue: External Tools Not Found**
```bash
Warning: Missing recommended external tools
```
**Solution:**
```bash
# Install missing tools
sudo apt install masscan rustscan

# Or disable external tools
sudo python3 spectre.py --no-external-tools
```

### **Debug Mode**
Enable detailed logging for troubleshooting:
```bash
# Full debug output
sudo python3 spectre.py --debug -vvv --one-time

# Save debug logs
sudo python3 spectre.py --debug 2>&1 | tee debug_output.log
```

### **Log Files**
- **Location:** `spectre_logs/`
- **Format:** `spectre_YYYYMMDD.log`
- **Rotation:** Automatic (10MB max, 5 backups)
- **Levels:** DEBUG, INFO, WARNING, ERROR, CRITICAL

## 🔄 Updates

### **Version History**
- **v2.1** (Current): Enhanced CLI, external config, improved stealth
- **v2.0**: Metasploit integration, advanced enumeration
- **v1.0**: Initial release with basic scanning and reporting

### **Updating from Previous Version**
```bash
# Backup your configuration
cp targets.txt targets.txt.backup
cp mail.txt mail.txt.backup

# Update files
git pull origin main  # If using git
# OR replace spectre.py and config.py manually

# Re-run installation
sudo ./install_spectre.sh

# Restore configuration
cp targets.txt.backup targets.txt
cp mail.txt.backup mail.txt
```

### **Future Development Roadmap**
- [ ] JSON/HTML report formats
- [ ] Web dashboard interface
- [ ] API integration
- [ ] Cloud service enumeration
- [ ] Mobile application testing
- [ ] Automated remediation suggestions
- [ ] Threat intelligence integration

---

**Disclaimer**: This tool is for educational purposes in controlled environments. Always obtain proper authorization before scanning any systems. The developers assume no liability for misuse of this software.

**Remember**: With great power comes great responsibility. Use your skills ethically and legally.

---
*Project Spectre v2.1 - Building the next generation of elite security professionals*
