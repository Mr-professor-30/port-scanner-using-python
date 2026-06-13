# Getting Started with Port Scanner

Quick start guide to get the port scanner up and running in minutes.

## 5-Minute Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/port-scanner.git
cd port-scanner
```

### Step 2: Verify Python Installation
```bash
python --version
# Should output Python 3.7 or higher
```

### Step 3: Test Installation
```bash
python port_scanner.py -h
```
You should see the help menu.

## Your First Scan

### Scan Your Local Machine
```bash
python port_scanner.py -t localhost -p 80,443,8080
```

Expected output:
```
Port Scanner started
[OPEN] Port 80/HTTP (if you have a web server)
[CLOSED] Port 80 (if no web server)
```

### Scan Common Services
```bash
python port_scanner.py -t localhost -p 21,22,80,443,3306,5432
```

This scans:
- 21 (FTP)
- 22 (SSH)
- 80 (HTTP)
- 443 (HTTPS)
- 3306 (MySQL)
- 5432 (PostgreSQL)

## Common Scenarios

### Scenario 1: Web Server Check
```bash
# Check if web server is running
python port_scanner.py -t localhost -p 80,443,8080 -b

# -b enables banner grabbing to see web server type
```

### Scenario 2: Database Server Check
```bash
# Check if database is accessible
python port_scanner.py -t 192.168.1.10 -p 3306,5432,27017
```

### Scenario 3: Full Port Range Scan
```bash
# Scan first 1024 ports (well-known ports)
python port_scanner.py -t example.com -p 1-1024 --threads 150
```

## Understanding Results

### Open Port Example
```
[OPEN] Port 80/HTTP
```
✅ Service is running and accessible on that port

### Closed Port Example
```
[CLOSED] Port 8080
```
❌ No service running, but port is reachable

### Filtered Port Example
```
[FILTERED] Port 443
```
🔒 Firewall is blocking access to this port

## Viewing Results

### In Terminal
Results are displayed immediately after scan completes.

### In Log File
Open `port_scan.log` to see detailed scan history:
```bash
# View last 50 lines
tail -50 port_scan.log

# Search for specific port
grep "Port 80" port_scan.log
```

## Performance Guide

### Fast Scan (Local Network)
```bash
python port_scanner.py -t 192.168.1.1 -p 1-1000 --threads 200 -T 0.5
# ~10 seconds for 1000 ports
```

### Standard Scan (Recommended)
```bash
python port_scanner.py -t target.com -p 1-1000 --threads 100 -T 2
# ~20 seconds for 1000 ports
```

### Slow/Stealthy Scan
```bash
python port_scanner.py -t target.com -p 1-1000 --threads 20 -T 3
# ~2 minutes for 1000 ports
```

## Troubleshooting

### Issue: "Cannot resolve hostname"
```bash
# Check internet connection
ping google.com

# Try using IP address instead
python port_scanner.py -t 8.8.8.8 -p 80
```

### Issue: Nothing appears to be open
```bash
# This is normal! Try scanning external website
python port_scanner.py -t google.com -p 80,443
```

### Issue: Slow scanning
```bash
# Increase threads for faster scanning
python port_scanner.py -t target.com -p 1-1000 --threads 250
```

### Issue: "Permission denied"
On Windows:
- Right-click Command Prompt
- Select "Run as Administrator"

On Linux/Mac:
```bash
sudo python port_scanner.py -t localhost -p 1-1024
```

## Next Steps

1. **Read the full README**: `README.md`
2. **Detailed usage guide**: `USAGE_GUIDE.md`
3. **View examples**: `examples.py`
4. **Customize the code**: Look in `port_scanner.py`

## Command Reference

```bash
# Basic syntax
python port_scanner.py -t TARGET -p PORTS [OPTIONS]

# Minimal example
python port_scanner.py -t localhost -p 80

# With all options
python port_scanner.py -t example.com -p 1-1000 -T 2 --threads 100 -b -v

# Options:
# -t, --target      Target IP or hostname (REQUIRED)
# -p, --ports       Ports to scan (REQUIRED)
# -T, --timeout     Connection timeout in seconds
# --threads         Number of parallel threads
# -b, --banner      Grab service banners
# -v, --verbose     Show all port states
# -h, --help        Show help message
```

## Learning Resources

This project teaches:
- **Python networking** - Socket programming
- **Concurrency** - Multi-threading basics
- **Security** - Network reconnaissance
- **CLI design** - Argument parsing
- **Logging** - Application logging

## Safety Reminder

⚠️ **Only scan systems you own or have explicit permission to test!**

Unauthorized port scanning may be illegal in your jurisdiction.

---

Ready to start? Run your first scan:
```bash
python port_scanner.py -t localhost -p 80
```
