# Port Scanner - Cybersecurity Project

A professional, multi-threaded port scanner written in Python for network reconnaissance and security testing. This tool is designed for cybersecurity professionals and interns to learn about network scanning, threading, and security concepts.

## Features

✅ **Multi-threaded Scanning** - Fast parallel port scanning using configurable worker threads  
✅ **Banner Grabbing** - Identify services running on open ports  
✅ **Flexible Port Specification** - Scan ranges (1-1000) or individual ports (80,443,8080)  
✅ **Comprehensive Logging** - Detailed logs saved to `port_scan.log`  
✅ **Service Identification** - Built-in common service port mapping  
✅ **Timeout Control** - Adjustable socket timeout for different network conditions  
✅ **Verbose Mode** - Detailed output including filtered and closed ports  
✅ **Clean Output** - Formatted results table with port statistics  

## Installation

### Requirements
- Python 3.7+
- No external dependencies required (uses only standard library)

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/port-scanner.git
cd port-scanner

# No installation needed - just run!
python port_scanner.py -h
```

## Usage

### Basic Scan
```bash
# Scan ports 1-1000 on a target
python port_scanner.py -t 192.168.1.1 -p 1-1000
```

### With Banner Grabbing
```bash
# Grab service banners from open ports
python port_scanner.py -t example.com -p 80,443,8080 -b
```

### Advanced Usage
```bash
# Custom timeout and threads for slower networks
python port_scanner.py -t 10.0.0.1 -p 1-65535 -T 1 --threads 200 -v

# Verbose mode with detailed output
python port_scanner.py -t localhost -p 1-10000 -v
```

### Command Line Options
```
-t, --target       Target IP address or hostname (REQUIRED)
-p, --ports        Ports to scan - range or list (REQUIRED)
                   Examples: "1-1000" or "80,443,8080"
-T, --timeout      Socket timeout in seconds (default: 2)
--threads          Number of worker threads (default: 100)
-b, --banner       Enable banner grabbing for open ports
-v, --verbose      Enable verbose output
-h, --help         Show help message
```

## Examples

### Example 1: Scan localhost web services
```bash
python port_scanner.py -t localhost -p 80,443,8080,3000 -b
```

### Example 2: Quick scan of common services
```bash
python port_scanner.py -t 192.168.1.1 -p 21,22,23,25,80,110,143,443,445,3306,3389
```

### Example 3: Full network sweep with verbose logging
```bash
python port_scanner.py -t example.com -p 1-10000 --threads 150 -v
```

## Output

The scanner produces formatted results showing:
- **OPEN PORTS** - Services accessible on the target
- **CLOSED PORTS** - Ports that explicitly reject connections
- **FILTERED PORTS** - Ports blocked by firewall

Example output:
```
======================================================================
                      PORT SCAN RESULTS
======================================================================
Target: 192.168.1.1 (192.168.1.1)
Scan Date: 2026-06-13 10:30:45
======================================================================

[+] OPEN PORTS (3)
----------------------------------------------------------------------
Port       Service              Status         
----------------------------------------------------------------------
22         SSH                  OPEN           
80         HTTP                 OPEN           
443        HTTPS                OPEN           

[*] CLOSED PORTS (997)
----------------------------------------------------------------------
Total closed ports: 997

[!] FILTERED PORTS (0)
----------------------------------------------------------------------

======================================================================
Total ports scanned: 1000
Scan completed in 12.34 seconds
======================================================================
```

## Results Logging

All scan results are automatically saved to `port_scan.log` with timestamps:
```
2026-06-13 10:30:45,123 - INFO - Target resolved: 192.168.1.1 -> 192.168.1.1
2026-06-13 10:30:45,125 - INFO - Port Scanner started at 2026-06-13 10:30:45
2026-06-13 10:30:45,900 - INFO - [OPEN] Port 22/SSH
2026-06-13 10:30:46,200 - INFO - [OPEN] Port 80/HTTP
```

## Common Service Ports

The scanner recognizes these common ports:
- 21 (FTP), 22 (SSH), 23 (Telnet), 25 (SMTP)
- 53 (DNS), 80 (HTTP), 110 (POP3), 143 (IMAP)
- 443 (HTTPS), 445 (SMB), 3306 (MySQL)
- 3389 (RDP), 5432 (PostgreSQL), 5900 (VNC)
- 8080 (HTTP-Alt), 8443 (HTTPS-Alt)

## Performance Tips

- **Increase threads** for faster scanning: `--threads 200`
- **Reduce timeout** for responsive networks: `-T 1`
- **Use port ranges** instead of full scan: `-p 1-1024` instead of `-p 1-65535`
- **Filter results** with verbose mode: `-v` to see all port states

## Technical Details

### Threading Model
- Implements thread pool pattern for concurrent scanning
- Configurable worker threads (default: 100)
- Each thread independently scans assigned ports
- Lock-protected shared results collection

### Port State Detection
- **OPEN**: Connection successful (return code 0)
- **CLOSED**: Connection refused (return code non-zero)
- **FILTERED**: Timeout or firewall blocking (windows error 10060/11001)

### Banner Grabbing
- Attempts to read service banner from open ports
- Handles connection timeout and encoding errors
- Useful for service version identification

## Security Considerations

### Legal and Ethical
⚠️ **IMPORTANT**: Only use this tool on systems you own or have explicit written permission to test.

- Unauthorized port scanning may violate:
  - Computer Fraud and Abuse Act (CFAA) in the USA
  - Similar laws in other countries
  - Your organization's security policy
  - ISP terms of service

### Best Practices
1. Always get written permission before scanning
2. Document your scanning activities
3. Inform network administrators of testing
4. Use appropriate timeouts to avoid network disruption
5. Review logs for compliance purposes

## Architecture

```
PortScanner (Main Class)
├── __init__()           - Initialize with target, ports, settings
├── _parse_ports()       - Parse port specifications
├── _scan_port()         - Scan individual port
├── _grab_banner()       - Grab service banner
├── _worker()            - Worker thread function
├── scan()               - Execute multi-threaded scan
└── print_results()      - Format and display results
```

## Troubleshooting

### Issue: "Cannot resolve hostname"
- Check target spelling
- Verify internet connectivity
- Check DNS configuration

### Issue: No open ports found
- Target may not have services running
- Ports may be filtered by firewall
- Check firewall rules on target system

### Issue: Slow scanning
- Increase threads: `--threads 200`
- Reduce timeout: `-T 1`
- Reduce port range

### Issue: Permission denied
- You may need to run as administrator on Windows
- Check firewall settings

## Future Enhancements

Potential features for future versions:
- [ ] OS detection
- [ ] UDP port scanning
- [ ] Service version detection
- [ ] Export results to CSV/JSON
- [ ] Scan multiple targets
- [ ] Web interface dashboard
- [ ] Vulnerability database integration
- [ ] Shodan API integration

## Learning Outcomes

This project helps you understand:
- **Networking** - Socket programming, TCP/IP protocols
- **Concurrency** - Multi-threading, thread synchronization
- **Security** - Network reconnaissance, vulnerability assessment
- **Python** - Standard library, CLI applications, logging

## Author

Created for cybersecurity internship project. 

## License

MIT License - See LICENSE file for details

---

**Disclaimer**: This tool is provided for educational purposes. Users are responsible for ensuring their use complies with all applicable laws and regulations. Unauthorized access to computer systems is illegal.
