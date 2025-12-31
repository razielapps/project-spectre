#!/usr/bin/env python3
"""
███████╗██████╗ ███████╗ ██████╗████████╗██████╗ ███████╗
██╔════╝██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔══██╗██╔════╝
███████╗██████╔╝█████╗  ██║        ██║   ██████╔╝█████╗  
╚════██║██╔═══╝ ██╔══╝  ██║        ██║   ██╔══██╗██╔══╝  
███████║██║     ███████╗╚██████╗   ██║   ██║  ██║███████╗
╚══════╝╚═╝     ╚══════╝ ╚═════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝

PROJECT SPECTRE - Elite Reconnaissance Pipeline
Classification: TACTICAL RECON
Version: SPECTRE-2.1
Author: [REDACTED]

Usage: python3 spectre.py [OPTIONS]
"""

import os
import sys
import time
import json
import socket
import smtplib
import threading
import subprocess
import ipaddress
import argparse
import schedule
from datetime import datetime
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Optional, Tuple
import random
import logging
import dns.resolver
import requests
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
import whois
import ssl
import re
import hashlib
import base64
import xml.etree.ElementTree as ET
import csv
import nmap
import paramiko
from io import StringIO

# Import configuration
try:
    import config
    from config import (
        ScanConfig,
        PathConfig,
        EmailConfig,
        LogConfig,
        ToolConfig,
        MetasploitConfig,
        SecurityConfig,
        MonitoringConfig
    )
except ImportError:
    print("[!] Error: config.py not found!")
    print("[*] Creating default config.py...")
    # Create minimal config if missing
    with open("config.py", "w") as f:
        f.write("""
class ScanConfig:
    SCAN_TIMEOUT = 300
    MAX_THREADS = 5
    STEALTH_DELAY_MIN = 2
    STEALTH_DELAY_MAX = 8
    CRITICAL_PORTS = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 
                      445, 993, 995, 1723, 3306, 3389, 5432, 5900, 
                      5985, 5986, 8080, 8443, 9000, 27017, 28017]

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

PathConfig.init_directories()
""")
    import config
    from config import ScanConfig, PathConfig

# ============================================
# BANNER & HELP TEXT
# ============================================
BANNER = """
███████╗██████╗ ███████╗ ██████╗████████╗██████╗ ███████╗
██╔════╝██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔══██╗██╔════╝
███████╗██████╔╝█████╗  ██║        ██║   ██████╔╝█████╗  
╚════██║██╔═══╝ ██╔══╝  ██║        ██║   ██╔══██╗██╔══╝  
███████║██║     ███████╗╚██████╗   ██║   ██║  ██║███████╗
╚══════╝╚═╝     ╚══════╝ ╚═════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝

PROJECT SPECTRE - Elite Reconnaissance Pipeline v2.1
"""

HELP_TEXT = f"""
{BANNER}

USAGE:
  python3 spectre.py [OPTIONS]

OPTIONS:
  General:
    -h, --help           Show this help message and exit
    --version            Show version information

  Operation Modes:
    --one-time           Run a single reconnaissance cycle (default in interactive mode)
    --loop               Run continuous monitoring
    --interval INTERVAL  Monitoring interval in hours (1, 2, 3, 4, 5, 6, 12, 24)
                         Requires --loop option

  Output & Reporting:
    --email              Send reports via email (requires mail.txt and researchers.txt)
    --no-email           Do not send email reports (default)
    --report-dir DIR     Custom directory for reports (default: spectre_reports)
    --log-dir DIR        Custom directory for logs (default: spectre_logs)

  Target Configuration:
    --targets FILE       Custom targets file (default: targets.txt)
    --target TARGET      Single target to scan (IP or domain)
    --file FILE          Alternative to --targets (same function)

  Performance:
    --threads N          Maximum concurrent threads (default: {ScanConfig.MAX_THREADS})
    --timeout SECONDS    Per-target timeout in seconds (default: {ScanConfig.SCAN_TIMEOUT})
    --delay-min SECONDS  Minimum delay between probes (default: {ScanConfig.STEALTH_DELAY_MIN})
    --delay-max SECONDS  Maximum delay between probes (default: {ScanConfig.STEALTH_DELAY_MAX})

  Scanning Options:
    --full-ports         Scan all 65535 ports (slower)
    --quick-ports        Scan only common ports (faster)
    --stealth-level N    Stealth level 1-5 (1=fastest, 5=stealthiest)
    --no-stealth         Disable stealth techniques (not recommended)

  Tool Integration:
    --use-masscan        Force use of Masscan for port scanning
    --use-rustscan       Force use of RustScan for port scanning
    --no-external-tools  Disable external tool integration
    --tool-timeout SEC   Timeout for external tools

  Debug & Verbosity:
    -v, --verbose        Increase verbosity level
    -q, --quiet          Suppress non-essential output
    --debug              Enable debug mode with detailed logging
    --dry-run            Simulate scanning without actual probes

EXAMPLES:
  # Interactive mode (recommended for first-time use)
  sudo python3 spectre.py

  # One-time scan with email reports
  sudo python3 spectre.py --one-time --email

  # Continuous monitoring every 6 hours
  sudo python3 spectre.py --loop --interval 6 --email

  # Scan single target with full ports
  sudo python3 spectre.py --target example.com --full-ports

  # Custom configuration
  sudo python3 spectre.py --targets my_targets.txt --threads 10 --timeout 600

  # Debug mode with verbose output
  sudo python3 spectre.py --one-time --debug -v

CONFIGURATION FILES:
  targets.txt            List of targets (one per line)
  mail.txt              SMTP configuration for email reports
  researchers.txt       List of researcher emails for reports
  config.py             Advanced configuration settings

REQUIREMENTS:
  • Kali Linux or similar penetration testing distribution
  • Python 3.8+
  • Root privileges for raw socket operations
  • External tools (optional but recommended):
    - masscan, rustscan, nuclei, amass, ffuf, shodan-cli

LEGAL NOTICE:
  This tool is for AUTHORIZED SECURITY TESTING ONLY.
  Use only on systems you own or have explicit permission to test.
"""

# ============================================
# ARGUMENT PARSER
# ============================================
def create_argument_parser():
    """Create argument parser with all options"""
    
    parser = argparse.ArgumentParser(
        description="Project Spectre - Elite Reconnaissance Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        add_help=False  # We'll handle help manually
    )
    
    # Operation modes
    mode_group = parser.add_argument_group('Operation Modes')
    mode_group.add_argument(
        '--one-time',
        action='store_true',
        help='Run a single reconnaissance cycle'
    )
    mode_group.add_argument(
        '--loop',
        action='store_true',
        help='Run continuous monitoring'
    )
    mode_group.add_argument(
        '--interval',
        type=float,
        choices=MonitoringConfig.AVAILABLE_INTERVALS,
        default=MonitoringConfig.DEFAULT_INTERVAL,
        help=f'Monitoring interval in hours (default: {MonitoringConfig.DEFAULT_INTERVAL})'
    )
    
    # Output & Reporting
    output_group = parser.add_argument_group('Output & Reporting')
    output_group.add_argument(
        '--email',
        action='store_true',
        help='Send reports via email'
    )
    output_group.add_argument(
        '--no-email',
        action='store_true',
        help='Do not send email reports'
    )
    output_group.add_argument(
        '--report-dir',
        type=str,
        default=str(PathConfig.REPORT_DIR),
        help='Custom directory for reports'
    )
    output_group.add_argument(
        '--log-dir',
        type=str,
        default=str(PathConfig.LOG_DIR),
        help='Custom directory for logs'
    )
    
    # Target Configuration
    target_group = parser.add_argument_group('Target Configuration')
    target_group.add_argument(
        '--targets',
        type=str,
        default=str(PathConfig.TARGETS_FILE),
        help='Targets file (default: targets.txt)'
    )
    target_group.add_argument(
        '--target',
        type=str,
        help='Single target to scan (IP or domain)'
    )
    target_group.add_argument(
        '--file',
        type=str,
        dest='targets',  # Alias for --targets
        help='Alias for --targets'
    )
    
    # Performance
    perf_group = parser.add_argument_group('Performance')
    perf_group.add_argument(
        '--threads',
        type=int,
        default=ScanConfig.MAX_THREADS,
        help=f'Maximum concurrent threads (default: {ScanConfig.MAX_THREADS})'
    )
    perf_group.add_argument(
        '--timeout',
        type=int,
        default=ScanConfig.SCAN_TIMEOUT,
        help=f'Per-target timeout in seconds (default: {ScanConfig.SCAN_TIMEOUT})'
    )
    perf_group.add_argument(
        '--delay-min',
        type=float,
        default=ScanConfig.STEALTH_DELAY_MIN,
        help=f'Minimum delay between probes (default: {ScanConfig.STEALTH_DELAY_MIN})'
    )
    perf_group.add_argument(
        '--delay-max',
        type=float,
        default=ScanConfig.STEALTH_DELAY_MAX,
        help=f'Maximum delay between probes (default: {ScanConfig.STEALTH_DELAY_MAX})'
    )
    
    # Scanning Options
    scan_group = parser.add_argument_group('Scanning Options')
    scan_group.add_argument(
        '--full-ports',
        action='store_true',
        help='Scan all 65535 ports'
    )
    scan_group.add_argument(
        '--quick-ports',
        action='store_true',
        help='Scan only common ports'
    )
    scan_group.add_argument(
        '--stealth-level',
        type=int,
        choices=[1, 2, 3, 4, 5],
        default=3,
        help='Stealth level 1-5 (1=fastest, 5=stealthiest)'
    )
    scan_group.add_argument(
        '--no-stealth',
        action='store_true',
        help='Disable stealth techniques'
    )
    
    # Tool Integration
    tool_group = parser.add_argument_group('Tool Integration')
    tool_group.add_argument(
        '--use-masscan',
        action='store_true',
        help='Force use of Masscan for port scanning'
    )
    tool_group.add_argument(
        '--use-rustscan',
        action='store_true',
        help='Force use of RustScan for port scanning'
    )
    tool_group.add_argument(
        '--no-external-tools',
        action='store_true',
        help='Disable external tool integration'
    )
    tool_group.add_argument(
        '--tool-timeout',
        type=int,
        default=300,
        help='Timeout for external tools in seconds'
    )
    
    # Debug & Verbosity
    debug_group = parser.add_argument_group('Debug & Verbosity')
    debug_group.add_argument(
        '-v', '--verbose',
        action='count',
        default=0,
        help='Increase verbosity level'
    )
    debug_group.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='Suppress non-essential output'
    )
    debug_group.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug mode'
    )
    debug_group.add_argument(
        '--dry-run',
        action='store_true',
        help='Simulate scanning without actual probes'
    )
    
    # Information
    info_group = parser.add_argument_group('Information')
    info_group.add_argument(
        '-h', '--help',
        action='store_true',
        help='Show this help message and exit'
    )
    info_group.add_argument(
        '--version',
        action='store_true',
        help='Show version information'
    )
    
    return parser

# ============================================
# UPDATED EXTERNAL TOOLS CLASS (Using Config)
# ============================================
class ExternalTools:
    """Interface with external tools using config.py settings"""
    
    def __init__(self, config):
        self.config = config
        self.available_tools = self.detect_tools()
    
    def detect_tools(self):
        """Detect available external tools"""
        available = {}
        
        for tool, default_path in ToolConfig.TOOL_PATHS.items():
            # Check default path
            if default_path and os.path.exists(default_path):
                available[tool] = default_path
            else:
                # Search in PATH
                try:
                    result = subprocess.run(
                        ['which', tool],
                        capture_output=True,
                        text=True
                    )
                    if result.returncode == 0:
                        available[tool] = result.stdout.strip()
                except:
                    pass
        
        return available
    
    def is_installed(self, tool):
        """Check if tool is installed"""
        return tool in self.available_tools
    
    def get_tool_path(self, tool):
        """Get path to tool"""
        return self.available_tools.get(tool)
    
    def get_timeout(self, tool):
        """Get timeout for tool"""
        return ToolConfig.TOOL_TIMEOUTS.get(tool, self.config.SCAN_TIMEOUT)
    
    def check_tools(self):
        """Check for required external tools"""
        required = {
            'masscan': 'Ultra-fast port scanner',
            'rustscan': 'Modern Rust-based scanner',
            'amass': 'Attack surface mapping',
            'subfinder': 'Subdomain discovery',
            'nuclei': 'Vulnerability scanner',
            'ffuf': 'Web fuzzer'
        }
        
        missing = []
        for tool, desc in required.items():
            if not self.is_installed(tool):
                missing.append((tool, desc))
        
        return missing
    
    def masscan_scan(self, target, ports=None, rate=None):
        """Use Masscan for ultra-fast scanning"""
        if ports is None:
            ports = ScanConfig.FULL_PORT_SCAN
        if rate is None:
            rate = ScanConfig.MASSCAN_RATE
        
        try:
            output_file = f"/tmp/masscan_{hashlib.md5(target.encode()).hexdigest()[:8]}.xml"
            cmd = f"sudo {self.get_tool_path('masscan')} -p{ports} --rate={rate} "
            cmd += f"--open-only -oX {output_file} {target}"
            
            process = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=self.get_timeout('masscan')
            )
            
            if os.path.exists(output_file):
                with open(output_file, 'r') as f:
                    return f.read()
                os.remove(output_file)
            
            return process.stdout
        except Exception as e:
            return f"Masscan error: {str(e)}"
    
    # ... (other tool methods updated to use config)

# ============================================
# UPDATED STEALTH ENGINE (Using Config)
# ============================================
class StealthEngine:
    """Advanced stealth techniques using config.py"""
    
    def __init__(self, config, stealth_level=3):
        self.config = config
        self.stealth_level = stealth_level
        self.scan_history = {}
        self.user_agents = SecurityConfig.USER_AGENTS
        
        # Adjust settings based on stealth level
        self._apply_stealth_level()
    
    def _apply_stealth_level(self):
        """Apply stealth level settings"""
        if self.stealth_level == 1:  # Fast
            self.min_delay = self.config.STEALTH_DELAY_MIN / 4
            self.max_delay = self.config.STEALTH_DELAY_MAX / 4
            self.decoy_count = (1, 2)
        elif self.stealth_level == 2:  # Balanced
            self.min_delay = self.config.STEALTH_DELAY_MIN / 2
            self.max_delay = self.config.STEALTH_DELAY_MAX / 2
            self.decoy_count = (2, 4)
        elif self.stealth_level == 3:  # Standard
            self.min_delay = self.config.STEALTH_DELAY_MIN
            self.max_delay = self.config.STEALTH_DELAY_MAX
            self.decoy_count = (self.config.DECOY_COUNT_MIN, self.config.DECOY_COUNT_MAX)
        elif self.stealth_level == 4:  # Stealthy
            self.min_delay = self.config.STEALTH_DELAY_MIN * 2
            self.max_delay = self.config.STEALTH_DELAY_MAX * 2
            self.decoy_count = (4, 8)
        else:  # Level 5: Maximum stealth
            self.min_delay = self.config.STEALTH_DELAY_MIN * 4
            self.max_delay = self.config.STEALTH_DELAY_MAX * 4
            self.decoy_count = (6, 12)
    
    def random_delay(self, multiplier=1.0):
        """Random delay between requests"""
        delay = random.uniform(self.min_delay * multiplier, self.max_delay * multiplier)
        time.sleep(delay)
        return delay
    
    def get_random_user_agent(self):
        """Get random user agent"""
        return random.choice(self.user_agents)
    
    def get_tor_proxy(self):
        """Get random Tor proxy"""
        return random.choice(SecurityConfig.TOR_PROXIES)
    
    def fragment_packets(self):
        """Enable packet fragmentation based on stealth level"""
        if self.stealth_level >= 4:
            return random.choice(["-f", "--mtu 24", "--data-length 200", "--data-length 300"])
        elif self.stealth_level >= 2:
            return random.choice(["-f", "--data-length 200"])
        else:
            return ""
    
    def decoy_scan(self, target):
        """Use decoy IPs for scanning"""
        if self.stealth_level >= 2:
            decoy_min, decoy_max = self.decoy_count
            decoy_count = random.randint(decoy_min, decoy_max)
            decoys = []
            for _ in range(decoy_count):
                decoys.append(f"{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}")
            
            decoy_str = ",".join(decoys)
            return f"-D {decoy_str}"
        return ""
    
    def randomize_source_port(self):
        """Randomize source port"""
        if self.stealth_level >= 3:
            return f"--source-port {random.randint(1024, 65535)}"
        return ""
    
    def stealth_nmap_scan(self, target, ports=None):
        """Perform stealthy Nmap scan based on stealth level"""
        stealth_options = []
        
        if self.stealth_level >= 1:
            stealth_options.append("-sS")  # SYN scan
        
        if self.stealth_level >= 2:
            stealth_options.append(f"-T{max(1, 6 - self.stealth_level)}")  # Timing template
        
        if self.stealth_level >= 1:
            stealth_options.append("-Pn")  # No ping
        
        if self.stealth_level >= 2:
            stealth_options.append("-n")   # No DNS resolution
        
        if self.stealth_level >= 3:
            stealth_options.append(self.fragment_packets())
        
        if self.stealth_level >= 3:
            stealth_options.append(self.randomize_source_port())
        
        if self.stealth_level >= 2:
            stealth_options.append("--max-retries 1")
        
        if self.stealth_level >= 3:
            stealth_options.append("--max-rate 100")
        
        # Filter out empty options
        stealth_options = [opt for opt in stealth_options if opt]
        
        if ports:
            scan_cmd = f"nmap {' '.join(stealth_options)} -p {ports} {target}"
        else:
            scan_cmd = f"nmap {' '.join(stealth_options)} {target}"
        
        return scan_cmd

# ============================================
# UPDATED MAIN FUNCTION
# ============================================
def main():
    """Main execution with argument parsing"""
    
    # Parse arguments
    parser = create_argument_parser()
    args = parser.parse_args()
    
    # Handle help and version
    if args.help:
        print(HELP_TEXT)
        sys.exit(0)
    
    if args.version:
        print("Project Spectre v2.1")
        print("Elite Reconnaissance Pipeline")
        sys.exit(0)
    
    # Initialize configuration
    config_obj = type('Config', (), {})()
    
    # Update config based on arguments
    config_obj.SCAN_TIMEOUT = args.timeout
    config_obj.MAX_THREADS = args.threads
    config_obj.STEALTH_DELAY_MIN = args.delay_min
    config_obj.STEALTH_DELAY_MAX = args.delay_max
    
    # Adjust ScanConfig based on args
    if args.full_ports:
        ScanConfig.CRITICAL_PORTS = list(range(1, 65536))
    
    if args.quick_ports:
        ScanConfig.CRITICAL_PORTS = list(range(1, 1001))
    
    # Update paths if provided
    if args.report_dir != str(PathConfig.REPORT_DIR):
        PathConfig.REPORT_DIR = Path(args.report_dir)
    
    if args.log_dir != str(PathConfig.LOG_DIR):
        PathConfig.LOG_DIR = Path(args.log_dir)
    
    # Ensure directories exist
    PathConfig.init_directories()
    
    # Set up logging
    log_level = logging.INFO
    if args.debug:
        log_level = logging.DEBUG
    elif args.verbose:
        log_level = logging.DEBUG if args.verbose >= 2 else logging.INFO
    elif args.quiet:
        log_level = logging.WARNING
    
    logging.basicConfig(
        level=log_level,
        format=LogConfig.LOG_FORMAT,
        datefmt=LogConfig.LOG_DATE_FORMAT,
        handlers=[
            logging.FileHandler(PathConfig.LOG_DIR / f"spectre_{datetime.now().strftime('%Y%m%d')}.log"),
            logging.StreamHandler() if not args.quiet else logging.NullHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    
    # Print banner (unless quiet mode)
    if not args.quiet:
        print(BANNER)
    
    # Check for required files
    if not PathConfig.TARGETS_FILE.exists() and not args.target:
        logger.error(f"Targets file not found: {PathConfig.TARGETS_FILE}")
        print(f"\n[*] Create targets.txt or use --target option")
        print(f"[*] Example targets.txt:")
        print("    example.com")
        print("    192.168.1.1")
        sys.exit(1)
    
    # Create scanner instance
    scanner = SpectreScanner(config_obj, args)
    
    # Handle operation modes
    try:
        if args.loop:
            # Continuous monitoring mode
            logger.info(f"Starting continuous monitoring every {args.interval} hours")
            scanner.run_continuous_monitoring(
                interval_hours=args.interval,
                send_email=args.email and not args.no_email
            )
        else:
            # One-time scan (default)
            logger.info("Starting one-time reconnaissance scan")
            scanner.run_one_time_scan(
                send_email=args.email and not args.no_email
            )
    
    except KeyboardInterrupt:
        print("\n\n[*] Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        if args.debug:
            import traceback
            traceback.print_exc()
        sys.exit(1)

# ============================================
# UPDATED SPECTRE SCANNER CLASS
# ============================================
class SpectreScanner:
    """Main scanning engine with config support"""
    
    def __init__(self, config, args):
        self.config = config
        self.args = args
        
        # Initialize components with config
        self.stealth = StealthEngine(config, args.stealth_level if not args.no_stealth else 1)
        self.tools = ExternalTools(config)
        self.msf = MetasploitIntegration()
        self.results = {}
        self.reports = []
        
        # Set up based on arguments
        self._setup_from_args()
    
    def _setup_from_args(self):
        """Setup scanner based on command line arguments"""
        # Check for external tools
        if not self.args.no_external_tools:
            missing_tools = self.tools.check_tools()
            if missing_tools and not self.args.quiet:
                print("\n[!] Missing recommended external tools:")
                for tool, desc in missing_tools:
                    print(f"    - {tool}: {desc}")
                print("\n[!] Some features may be limited.")
                if not self.args.one_time and not self.args.loop:
                    print("[?] Continue anyway? (y/n): ", end="")
                    if input().lower() != 'y':
                        sys.exit(0)
    
    def load_targets(self):
        """Load targets from file or command line"""
        targets = []
        
        # Single target from command line
        if self.args.target:
            targets.append(self.args.target)
        
        # Targets from file
        elif PathConfig.TARGETS_FILE.exists():
            try:
                with open(PathConfig.TARGETS_FILE, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#'):
                            # Validate target
                            try:
                                ipaddress.ip_address(line)
                                targets.append(line)
                            except ValueError:
                                if re.match(r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', line):
                                    targets.append(line)
                                elif re.match(r'^https?://', line):
                                    parsed = urlparse(line)
                                    if parsed.netloc:
                                        targets.append(parsed.netloc)
            except Exception as e:
                logging.error(f"Error loading targets: {e}")
        
        return list(set(targets))  # Remove duplicates
    
    def run_one_time_scan(self, send_email=False):
        """Run one-time comprehensive scan"""
        targets = self.load_targets()
        
        if not targets:
            logging.error("No valid targets found")
            return
        
        print(f"\n[*] Loaded {len(targets)} target(s)")
        
        for target in targets:
            print(f"\n{'='*60}")
            print(f"PROCESSING: {target}")
            print(f"{'='*60}")
            
            try:
                if self.args.dry_run:
                    print(f"[*] Dry run - would scan: {target}")
                    continue
                
                results = self.perform_initial_scan(target)
                report_file = self.generate_report(target, results)
                
                if send_email:
                    self.send_email_report(report_file, target)
                
                print(f"[+] Completed: {target}")
                
            except Exception as e:
                logging.error(f"Error scanning {target}: {e}")
                continue
        
        print("\n" + "=" * 60)
        print("SCAN COMPLETE")
        print("=" * 60)
    
    def run_continuous_monitoring(self, interval_hours, send_email=False):
        """Run continuous monitoring"""
        print(f"\n[*] Starting continuous monitoring every {interval_hours} hours")
        print("[*] Press Ctrl+C to stop\n")
        
        def monitoring_cycle():
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Starting monitoring cycle")
            
            targets = self.load_targets()
            for target in targets:
                try:
                    print(f"  [-] Scanning: {target}")
                    
                    if self.args.dry_run:
                        print(f"  [*] Dry run - would scan: {target}")
                        continue
                    
                    results = self.perform_initial_scan(target)
                    report_file = self.generate_report(target, results)
                    
                    if send_email:
                        self.send_email_report(report_file, target)
                    
                except Exception as e:
                    print(f"  [!] Error: {e}")
                    continue
            
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Cycle complete")
        
        # Run immediately
        monitoring_cycle()
        
        # Schedule future runs
        schedule.every(interval_hours).hours.do(monitoring_cycle)
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("\n\n[*] Monitoring stopped by user")

# ============================================
# RUN MAIN
# ============================================
if __name__ == "__main__":
    # Check for root privileges
    if os.geteuid() != 0:
        print("[!] Warning: Some features require root privileges")
        print("[!] Consider running with 'sudo' for full functionality\n")
    
    main()