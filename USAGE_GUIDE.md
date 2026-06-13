# Port Scanner - Usage Guide

Complete guide for using the Port Scanner tool with detailed examples and scenarios.

## Table of Contents
1. [Installation & Setup](#installation--setup)
2. [Basic Usage](#basic-usage)
3. [Advanced Usage](#advanced-usage)
4. [Scanning Scenarios](#scanning-scenarios)
5. [Performance Optimization](#performance-optimization)
6. [Troubleshooting](#troubleshooting)

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Windows, Linux, or macOS
- Network connectivity to target

### Quick Start
```bash
# Clone repository
git clone https://github.com/yourusername/port-scanner.git
cd port-scanner

# Run help
python port_scanner.py -h
```

## Basic Usage

### Scan a Single Port
```bash
python port_scanner.py -t localhost -p 80
```
Output shows if port 80 is open or closed.

### Scan Multiple Specific Ports
```bash
python port_scanner.py -t 192.168.1.1 -p 80,443,8080,3000
```
Scans the 4 specified ports.

### Scan a Port Range
```bash
python port_scanner.py -t example.com -p 1-1000
```
Scans ports 1 through 1000.

## Advanced Usage

### Enable Banner Grabbing
```bash
python port_scanner.py -t localhost -p 80,443 -b
```
Attempts to read service banners to identify services and versions.

### Verbose Mode (Show All Details)
```bash
python port_scanner.py -t localhost -p 1-1024 -v
```
Shows open, closed, AND filtered ports.

### Customize Timeout (for slow networks)
```bash
python port_scanner.py -t slowhost.com -p 1-1000 -T 3
```
Sets 3-second timeout instead of default 2 seconds.

### Increase Threads (for faster scanning)
```bash
python port_scanner.py -t localhost -p 1-65535 --threads 300
```
Uses 300 threads instead of default 100 for faster scanning.

### Combine Multiple Options
```bash
python port_scanner.py -t example.com -p 1-10000 -b -v --threads 200 -T 1.5
```

## Scanning Scenarios

### Scenario 1: Web Server Assessment
**Goal**: Find all web-related services on a server
```bash
python port_scanner.py -t webserver.local -p 80,443,8080,8443,3000,3001,5000,8000 -b
```
**Why**: 
- Checks common HTTP/HTTPS ports
- Banner grabbing helps identify web servers (Apache, Nginx, etc.)
- Custom ports for development servers

**What to look for**:
- Check if multiple web servers are running
- Identify service versions for vulnerability research

### Scenario 2: Quick Security Audit
**Goal**: Scan common service ports
```bash
python port_scanner.py -t target.com -p 21,22,23,25,53,80,110,143,443,445,3306,3389
```
**Why**: These are the most commonly exploited services
- FTP (21), SSH (22), SMTP (25)
- HTTP (80), HTTPS (443)
- SMB (445), MySQL (3306)
- RDP (3389)

### Scenario 3: Full Network Sweep
**Goal**: Comprehensive scan of well-known ports
```bash
python port_scanner.py -t 192.168.1.1 -p 1-10000 --threads 250 -v
```
**Why**: 
- Threads 250 for faster scanning
- Verbose mode shows firewall filtering
- Covers most service ports below 10000

**Expected time**: ~30-60 seconds depending on network

### Scenario 4: Development Environment
**Goal**: Verify services on local machine
```bash
python port_scanner.py -t localhost -p 3000,3001,5000,5432,8000,8080,8443,27017,6379 -b
```
**Why**: Common ports for:
- Node.js (3000, 3001)
- Flask/Django (5000, 8000)
- PostgreSQL (5432)
- MongoDB (27017)
- Redis (6379)

### Scenario 5: Stealth Scan (Slow but less detectable)
**Goal**: Minimal network noise
```bash
python port_scanner.py -t target.com -p 1-1000 --threads 10 -T 3
```
**Why**:
- Fewer threads = less network load
- Longer timeout = less aggressive
- **Note**: Slower but more courteous

## Performance Optimization

### For Fast Local Network Scanning
```bash
python port_scanner.py -t 192.168.1.1 -p 1-1000 --threads 300 -T 0.5
```
- High threads (300)
- Low timeout (0.5s)
- **Result**: ~5-10 seconds for 1000 ports

### For Slow Internet Scanning
```bash
python port_scanner.py -t slowhost.com -p 1-1000 --threads 50 -T 5
```
- Moderate threads (50)
- High timeout (5s)
- **Result**: ~30-60 seconds for 1000 ports

### For Balanced Scanning (Recommended)
```bash
python port_scanner.py -t target.com -p 1-5000 --threads 100 -T 2
```
- Default threads (100)
- Default timeout (2s)
- **Result**: ~20-40 seconds for 5000 ports

## Troubleshooting

### Problem: "Cannot resolve hostname"
```bash
# Wrong hostname
python port_scanner.py -t wronghost.invalid -p 80

# Solution: Verify hostname
ping example.com

# Try with IP address
python port_scanner.py -t 93.184.216.34 -p 80
```

### Problem: "Permission denied" or "Operation not permitted"
```bash
# Solution on Windows: Run as Administrator
# Right-click command prompt → Run as Administrator
python port_scanner.py -t localhost -p 80

# Solution on Linux/Mac: May need sudo for privileged ports
sudo python port_scanner.py -t localhost -p 1-1024
```

### Problem: All ports showing as filtered
```bash
# This usually means a firewall is blocking
# Solution 1: Try specific ports known to be open
python port_scanner.py -t target.com -p 80,443

# Solution 2: Increase timeout
python port_scanner.py -t target.com -p 1-1000 -T 5

# Solution 3: Verify target is reachable
ping target.com
```

### Problem: Scan is too slow
```bash
# Current command taking too long
python port_scanner.py -t target.com -p 1-10000 --threads 100

# Solution: Increase threads and reduce timeout
python port_scanner.py -t target.com -p 1-10000 --threads 250 -T 1
```

### Problem: No open ports found but I know some are open
```bash
# Firewall may be rate-limiting
# Solution: Reduce thread count
python port_scanner.py -t target.com -p 80,443 --threads 20

# Or try slower scan
python port_scanner.py -t target.com -p 80,443 -T 3
```

## Understanding Output

### Results Table
```
[+] OPEN PORTS (3)
----------------------------------------------------------------------
Port       Service              Status         
----------------------------------------------------------------------
22         SSH                  OPEN           
80         HTTP                 OPEN           
443        HTTPS                OPEN           
```
**Green/Open**: Services actively listening and accessible

### Log File
The `port_scan.log` file contains:
```
2026-06-13 10:30:45,900 - INFO - [OPEN] Port 22/SSH
2026-06-13 10:30:46,200 - INFO - [OPEN] Port 80/HTTP
2026-06-13 10:30:46,500 - INFO - [OPEN] Port 443/HTTPS
```
Useful for:
- Historical records
- Automated parsing
- Compliance documentation

## Best Practices

1. **Always get permission** - Only scan systems you own or have written permission to test
2. **Document scans** - Keep logs of what, when, and why you scanned
3. **Test responsibly** - Use appropriate timeouts to avoid network disruption
4. **Start small** - Test with known ports before full range scans
5. **Monitor resources** - High thread counts use CPU/memory

## Common Commands Reference

```bash
# Help
python port_scanner.py -h

# Localhost web ports
python port_scanner.py -t localhost -p 80,443,8080

# Quick scan
python port_scanner.py -t 192.168.1.1 -p 1-1000

# Comprehensive scan with banner
python port_scanner.py -t example.com -p 1-10000 -b

# Fast scan
python port_scanner.py -t target.com -p 1-65535 --threads 250 -T 0.5

# Verbose scan
python port_scanner.py -t target.com -p 1-5000 -v

# Slow/stealthy scan
python port_scanner.py -t target.com -p 1-1000 --threads 10 -T 5
```

---

**Remember**: Always use this tool ethically and legally!
