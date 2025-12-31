#!/usr/bin/env python3
"""
Project Spectre - Configuration File
Centralized configuration for all settings
"""

import os
from pathlib import Path

# ============================================
# SCAN CONFIGURATION
# ============================================
class ScanConfig:
    """Scan-related configuration"""
    
    # Timeouts
    SCAN_TIMEOUT = 300          # Per-target timeout (seconds)
    HTTP_TIMEOUT = 10           # HTTP request timeout
    DNS_TIMEOUT = 5             # DNS lookup timeout
    SOCKET_TIMEOUT = 5          # Socket connection timeout
    
    # Performance
    MAX_THREADS = 5             # Concurrent enumeration threads
    MAX_WORKERS = 3             # Maximum worker threads
    RATE_LIMIT = 100            # Packets per second (where applicable)
    
    # Stealth
    STEALTH_DELAY_MIN = 2       # Minimum delay between probes (seconds)
    STEALTH_DELAY_MAX = 8       # Maximum delay between probes (seconds)
    DECOY_COUNT_MIN = 3         # Minimum decoy IPs
    DECOY_COUNT_MAX = 7         # Maximum decoy IPs
    
    # Scanning
    CRITICAL_PORTS = [
        21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 
        443, 445, 993, 995, 1723, 3306, 3389, 5432, 5900, 
        5985, 5986, 8080, 8443, 9000, 27017, 28017
    ]
    
    FULL_PORT_SCAN = "1-65535"  # Port range for full scans
    QUICK_PORT_SCAN = "1-1000"  # Port range for quick scans
    
    # Masscan settings
    MASSCAN_RATE = 1000         # Packets per second for Masscan
    MASSCAN_MAX_RETRIES = 2     # Maximum retry attempts
    
    # Nmap settings
    NMAP_TIMING_TEMPLATE = "T2" # Timing template (T0-T5)
    NMAP_VERSION_INTENSITY = 9  # Version detection intensity (0-9)

# ============================================
# PATHS & DIRECTORIES
# ============================================
class PathConfig:
    """Path and directory configuration"""
    
    # Base directories
    BASE_DIR = Path(__file__).parent.absolute()
    
    # Report directories
    REPORT_DIR = BASE_DIR / "spectre_reports"
    LOG_DIR = BASE_DIR / "spectre_logs"
    WORDLIST_DIR = BASE_DIR / "spectre_wordlists"
    
    # Configuration files
    TARGETS_FILE = BASE_DIR / "targets.txt"
    MAIL_CONFIG_FILE = BASE_DIR / "mail.txt"
    RESEARCHERS_FILE = BASE_DIR / "researchers.txt"
    
    # Temporary files
    TEMP_DIR = BASE_DIR / "temp"
    
    # Ensure directories exist
    @staticmethod
    def init_directories():
        """Create necessary directories"""
        directories = [
            PathConfig.REPORT_DIR,
            PathConfig.LOG_DIR,
            PathConfig.WORDLIST_DIR,
            PathConfig.TEMP_DIR
        ]
        
        for directory in directories:
            directory.mkdir(exist_ok=True, parents=True)
        
        # Create default wordlists if they don't exist
        default_wordlists = {
            "common.txt": [
                "admin", "administrator", "login", "wp-admin", "dashboard",
                "test", "backup", "config", "api", "swagger", "graphql",
                "phpmyadmin", "mysql", "sql", "db", "database",
                ".git", ".svn", ".env", "config.php", "phpinfo.php",
                "robots.txt", "sitemap.xml", "crossdomain.xml"
            ],
            "subdomains.txt": [
                "www", "mail", "ftp", "admin", "test", "dev", "staging",
                "api", "secure", "vpn", "webmail", "portal", "cpanel",
                "ns1", "ns2", "smtp", "pop", "imap", "blog", "shop"
            ]
        }
        
        for filename, wordlist in default_wordlists.items():
            wordlist_path = PathConfig.WORDLIST_DIR / filename
            if not wordlist_path.exists():
                with open(wordlist_path, 'w') as f:
                    f.write('\n'.join(wordlist))

# ============================================
# EMAIL CONFIGURATION
# ============================================
class EmailConfig:
    """Email configuration"""
    
    # Default settings (overridden by mail.txt)
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    SMTP_TIMEOUT = 30
    
    # Email content
    EMAIL_SUBJECT_PREFIX = "[SPECTRE] Reconnaissance Report - "
    EMAIL_BODY_PREFIX = "Attached is the reconnaissance report for target: "

# ============================================
# LOGGING CONFIGURATION
# ============================================
class LogConfig:
    """Logging configuration"""
    
    LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    LOG_DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
    
    # Log file settings
    MAX_LOG_SIZE = 10 * 1024 * 1024  # 10 MB
    LOG_BACKUP_COUNT = 5

# ============================================
# TOOL CONFIGURATION
# ============================================
class ToolConfig:
    """External tool configuration"""
    
    # Tool paths (auto-detected)
    TOOL_PATHS = {
        'nmap': '/usr/bin/nmap',
        'masscan': '/usr/bin/masscan',
        'rustscan': '/usr/local/bin/rustscan',
        'whatweb': '/usr/bin/whatweb',
        'nikto': '/usr/bin/nikto',
        'gobuster': '/usr/bin/gobuster',
        'ffuf': None,  # Will be auto-detected
        'nuclei': None,
        'amass': None,
        'subfinder': None,
        'shodan': None,
        'censys': None
    }
    
    # Tool timeouts (seconds)
    TOOL_TIMEOUTS = {
        'masscan': 300,
        'rustscan': 180,
        'nuclei': 120,
        'amass': 600,
        'ffuf': 300,
        'nikto': 300,
        'whatweb': 60
    }

# ============================================
# METASPLOIT CONFIGURATION
# ============================================
class MetasploitConfig:
    """Metasploit integration configuration"""
    
    MSF_PATH = "/usr/share/metasploit-framework/"
    MSF_RPC_HOST = "127.0.0.1"
    MSF_RPC_PORT = 55553
    MSF_RPC_USER = "msf"
    MSF_RPC_PASS = "msf"
    
    # Vulnerability databases
    CVE_DATABASE = "https://cve.mitre.org/data/downloads/allitems.csv"
    EXPLOIT_DB = "https://www.exploit-db.com/"

# ============================================
# SECURITY CONFIGURATION
# ============================================
class SecurityConfig:
    """Security and stealth configuration"""
    
    # User agents for stealth
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:89.0) Gecko/20100101 Firefox/89.0',
        'Mozilla/5.0 (X11; Linux x86_64; rv:89.0) Gecko/20100101 Firefox/89.0',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/91.0.864.59',
    ]
    
    # Tor proxy configuration
    TOR_PROXIES = [
        "socks5://127.0.0.1:9050",
        "socks5://127.0.0.1:9150"
    ]
    
    # DNS servers for randomization
    DNS_SERVERS = [
        '1.1.1.1',        # Cloudflare
        '8.8.8.8',        # Google
        '9.9.9.9',        # Quad9
        '208.67.222.222', # OpenDNS
    ]

# ============================================
# MONITORING CONFIGURATION
# ============================================
class MonitoringConfig:
    """Continuous monitoring configuration"""
    
    # Available intervals (hours)
    AVAILABLE_INTERVALS = [0.5, 1, 2, 3, 4, 5, 6, 12, 24]
    
    # Interval names for display
    INTERVAL_NAMES = {
        0.5: "30 minutes",
        1: "1 hour",
        2: "2 hours",
        3: "3 hours",
        4: "4 hours",
        5: "5 hours",
        6: "6 hours",
        12: "12 hours",
        24: "24 hours"
    }
    
    # Default interval
    DEFAULT_INTERVAL = 24

# ============================================
# Initialize configurations
# ============================================

# Create directories on import
PathConfig.init_directories()

# Export configuration classes
__all__ = [
    'ScanConfig',
    'PathConfig',
    'EmailConfig',
    'LogConfig',
    'ToolConfig',
    'MetasploitConfig',
    'SecurityConfig',
    'MonitoringConfig'
]