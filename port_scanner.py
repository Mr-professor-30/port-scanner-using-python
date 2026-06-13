#!/usr/bin/env python3
"""
Port Scanner - A network reconnaissance tool for cybersecurity professionals
Scans target systems for open, closed, and filtered ports using multi-threading.

ETHICAL DISCLAIMER:
This tool should only be used on systems you own or have explicit written permission to test.
Unauthorized port scanning may be illegal and violate computer fraud and abuse laws.
"""

import socket
import threading
import argparse
import sys
import time
from datetime import datetime
import logging
from queue import Queue
from typing import Tuple, List, Dict

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('port_scan.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class PortScanner:
    """Multi-threaded port scanner with banner grabbing capabilities."""
    
    # Common service ports
    COMMON_PORTS = {
        21: 'FTP',
        22: 'SSH',
        23: 'Telnet',
        25: 'SMTP',
        53: 'DNS',
        80: 'HTTP',
        110: 'POP3',
        143: 'IMAP',
        443: 'HTTPS',
        445: 'SMB',
        3306: 'MySQL',
        3389: 'RDP',
        5432: 'PostgreSQL',
        5900: 'VNC',
        8080: 'HTTP-Alt',
        8443: 'HTTPS-Alt',
    }
    
    def __init__(self, target: str, ports: str, timeout: float = 2, 
                 threads: int = 100, banner: bool = False, verbose: bool = False):
        """
        Initialize port scanner.
        
        Args:
            target: Target IP address or hostname
            ports: Port range (e.g., "1-1000" or "80,443,8080")
            timeout: Socket timeout in seconds
            threads: Number of worker threads
            banner: Enable banner grabbing
            verbose: Enable verbose output
        """
        self.target = target
        self.timeout = timeout
        self.threads_count = threads
        self.banner = banner
        self.verbose = verbose
        self.queue = Queue()
        self.open_ports: List[Tuple[int, str]] = []
        self.closed_ports: List[int] = []
        self.filtered_ports: List[int] = []
        self.lock = threading.Lock()
        
        # Parse ports
        self.ports = self._parse_ports(ports)
        
        # Resolve target
        try:
            self.target_ip = socket.gethostbyname(self.target)
            logger.info(f"Target resolved: {self.target} -> {self.target_ip}")
        except socket.gaierror:
            logger.error(f"Cannot resolve hostname: {self.target}")
            sys.exit(1)
    
    def _parse_ports(self, port_string: str) -> List[int]:
        """Parse port specification."""
        ports = []
        
        if '-' in port_string:
            # Range format: "1-1000"
            try:
                start, end = port_string.split('-')
                ports = list(range(int(start), int(end) + 1))
            except ValueError:
                logger.error(f"Invalid port range: {port_string}")
                sys.exit(1)
        elif ',' in port_string:
            # Individual ports: "80,443,8080"
            try:
                ports = [int(p.strip()) for p in port_string.split(',')]
            except ValueError:
                logger.error(f"Invalid port list: {port_string}")
                sys.exit(1)
        else:
            # Single port
            try:
                ports = [int(port_string)]
            except ValueError:
                logger.error(f"Invalid port: {port_string}")
                sys.exit(1)
        
        # Validate port range
        for port in ports:
            if not (0 < port < 65536):
                logger.error(f"Port out of range: {port}")
                sys.exit(1)
        
        return sorted(set(ports))  # Remove duplicates and sort
    
    def _grab_banner(self, port: int) -> str:
        """Attempt to grab service banner from open port."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            sock.connect((self.target_ip, port))
            
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            sock.close()
            
            return banner if banner else "No banner"
        except Exception as e:
            return "Banner grab failed"
    
    def _scan_port(self, port: int) -> None:
        """Scan a single port."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target_ip, port))
            sock.close()
            
            with self.lock:
                if result == 0:
                    # Port is open
                    service = self.COMMON_PORTS.get(port, "Unknown")
                    if self.banner:
                        banner = self._grab_banner(port)
                        banner_info = f" -> {banner}"
                    else:
                        banner_info = ""
                    
                    self.open_ports.append((port, service))
                    logger.info(f"[OPEN] Port {port}/{service}{banner_info}")
                elif result == 11001 or result == 10060:
                    # Filtered (firewall)
                    self.filtered_ports.append(port)
                    if self.verbose:
                        logger.debug(f"[FILTERED] Port {port}")
                else:
                    # Port is closed
                    self.closed_ports.append(port)
                    if self.verbose:
                        logger.debug(f"[CLOSED] Port {port}")
        except socket.timeout:
            with self.lock:
                self.filtered_ports.append(port)
                if self.verbose:
                    logger.debug(f"[FILTERED] Port {port} (timeout)")
        except Exception as e:
            logger.error(f"Error scanning port {port}: {e}")
    
    def _worker(self) -> None:
        """Worker thread function."""
        while not self.queue.empty():
            port = self.queue.get()
            self._scan_port(port)
            self.queue.task_done()
    
    def scan(self) -> Dict:
        """Execute port scan using multi-threading."""
        logger.info("=" * 60)
        logger.info(f"Port Scanner started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info(f"Target: {self.target} ({self.target_ip})")
        logger.info(f"Ports to scan: {len(self.ports)}")
        logger.info(f"Worker threads: {self.threads_count}")
        logger.info("=" * 60)
        
        # Add ports to queue
        for port in self.ports:
            self.queue.put(port)
        
        start_time = time.time()
        
        # Create and start worker threads
        threads = []
        for _ in range(min(self.threads_count, len(self.ports))):
            thread = threading.Thread(target=self._worker, daemon=True)
            thread.start()
            threads.append(thread)
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        elapsed_time = time.time() - start_time
        
        # Generate results summary
        results = {
            'target': self.target_ip,
            'open_ports': self.open_ports,
            'closed_ports': self.closed_ports,
            'filtered_ports': self.filtered_ports,
            'scan_time': elapsed_time
        }
        
        return results
    
    def print_results(self) -> None:
        """Print scan results in a formatted table."""
        print("\n" + "=" * 70)
        print(f"{'PORT SCAN RESULTS':^70}")
        print("=" * 70)
        print(f"Target: {self.target} ({self.target_ip})")
        print(f"Scan Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
        # Open ports
        print(f"\n[+] OPEN PORTS ({len(self.open_ports)})")
        print("-" * 70)
        if self.open_ports:
            print(f"{'Port':<10} {'Service':<20} {'Status':<15}")
            print("-" * 70)
            for port, service in sorted(self.open_ports):
                print(f"{port:<10} {service:<20} {'OPEN':<15}")
        else:
            print("No open ports found.")
        
        # Closed ports
        print(f"\n[*] CLOSED PORTS ({len(self.closed_ports)})")
        print("-" * 70)
        if self.closed_ports and self.verbose:
            print(f"{', '.join(map(str, sorted(self.closed_ports)[:20]))}", end='')
            if len(self.closed_ports) > 20:
                print(f" ... and {len(self.closed_ports) - 20} more")
            else:
                print()
        elif self.closed_ports:
            print(f"Total closed ports: {len(self.closed_ports)}")
        
        # Filtered ports
        print(f"\n[!] FILTERED PORTS ({len(self.filtered_ports)})")
        print("-" * 70)
        if self.filtered_ports and self.verbose:
            print(f"{', '.join(map(str, sorted(self.filtered_ports)[:20]))}", end='')
            if len(self.filtered_ports) > 20:
                print(f" ... and {len(self.filtered_ports) - 20} more")
            else:
                print()
        elif self.filtered_ports:
            print(f"Total filtered ports: {len(self.filtered_ports)}")
        
        print("\n" + "=" * 70)
        print(f"Total ports scanned: {len(self.ports)}")
        print(f"Scan completed in {results['scan_time']:.2f} seconds")
        print("=" * 70)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Professional Port Scanner - Network Reconnaissance Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python port_scanner.py -t 192.168.1.1 -p 1-1000
  python port_scanner.py -t example.com -p 80,443,8080 -b
  python port_scanner.py -t 10.0.0.1 -p 1-65535 -t 1 --threads 200
  python port_scanner.py -t localhost -p 1-10000 -v

ETHICAL DISCLAIMER:
Only scan systems you own or have explicit written permission to test.
Unauthorized port scanning may be illegal in your jurisdiction.
        '''
    )
    
    parser.add_argument('-t', '--target', required=True,
                        help='Target IP address or hostname')
    parser.add_argument('-p', '--ports', required=True,
                        help='Ports to scan (e.g., "1-1000" or "80,443,8080")')
    parser.add_argument('-T', '--timeout', type=float, default=2,
                        help='Socket timeout in seconds (default: 2)')
    parser.add_argument('--threads', type=int, default=100,
                        help='Number of worker threads (default: 100)')
    parser.add_argument('-b', '--banner', action='store_true',
                        help='Enable banner grabbing for open ports')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Enable verbose output')
    
    args = parser.parse_args()
    
    # Print banner
    print("""
╔══════════════════════════════════════════════════════════════╗
║           PORT SCANNER - Cybersecurity Tool v1.0             ║
║                                                              ║
║ ETHICAL USE ONLY: Scan only systems you own or have         ║
║ explicit permission to test. Unauthorized scanning is       ║
║ illegal and unethical.                                       ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    try:
        # Create scanner instance
        scanner = PortScanner(
            target=args.target,
            ports=args.ports,
            timeout=args.timeout,
            threads=args.threads,
            banner=args.banner,
            verbose=args.verbose
        )
        
        # Perform scan
        results = scanner.scan()
        
        # Print results
        scanner.print_results()
        
    except KeyboardInterrupt:
        logger.warning("\nScan interrupted by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
