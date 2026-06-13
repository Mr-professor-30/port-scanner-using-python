# Port Scanner - FAQ

Frequently asked questions about the Port Scanner project.

## General Questions

### Q: Is this tool legal to use?
**A:** Yes, if you use it ethically:
- ✅ Scan systems you own
- ✅ Scan systems with written permission
- ✅ For authorized security testing
- ❌ DO NOT scan systems without permission
- ❌ Unauthorized scanning is illegal

See [SECURITY.md](SECURITY.md) for details.

### Q: Why would I use this instead of Nmap?
**A:** Good question! This tool is better for:
- **Learning** - Simpler code, easier to understand
- **Educational projects** - Perfect for internships
- **No dependencies** - Pure Python, nothing to install
- **Customization** - Easy to modify and extend
- **Pure Python** - Good for Python learning

For production enterprise scanning, Nmap is more feature-rich.

### Q: Do I need administrator privileges?
**A:** It depends:
- **Windows**: Usually not, unless scanning ports < 1024
- **Linux/Mac**: Need sudo for ports < 1024
- **Both**: Can run as regular user for ports > 1024

### Q: What's the difference between open, closed, and filtered?
**A:**
- **OPEN** - Service is listening on the port, accepting connections
- **CLOSED** - Port is reachable but no service is listening
- **FILTERED** - Port is blocked by firewall, cannot determine state

### Q: How many threads should I use?
**A:** It depends on your network:
- **Local network**: 200-300 threads
- **Internet**: 50-100 threads
- **Slow connection**: 20-50 threads
- **Stealth scanning**: 10-20 threads

Start with defaults (100) and adjust based on results.

---

## Installation & Setup

### Q: Do I need to install any packages?
**A:** No! The project uses only Python standard library:
- socket - networking
- threading - multi-threading
- argparse - CLI
- logging - logging

Just download and run!

### Q: Which Python versions are supported?
**A:** Python 3.7 and higher. Check with:
```bash
python --version
```

### Q: Can I run this on Windows, Mac, and Linux?
**A:** Yes! The tool is cross-platform and works on:
- ✅ Windows
- ✅ macOS
- ✅ Linux

### Q: How do I install it?
**A:** Super simple:
```bash
git clone https://github.com/yourusername/port-scanner.git
cd port-scanner
python port_scanner.py -h
```

That's it!

---

## Usage Questions

### Q: What does "Cannot resolve hostname" mean?
**A:** The tool cannot find the IP address for that hostname.

Solutions:
```bash
# Check spelling
python port_scanner.py -t locahost -p 80  # Wrong!
python port_scanner.py -t localhost -p 80  # Correct

# Try IP address instead
python port_scanner.py -t 127.0.0.1 -p 80

# Check internet connection
ping google.com
```

### Q: How do I scan just one port?
**A:** Simple - provide just that port:
```bash
python port_scanner.py -t localhost -p 80
```

### Q: How do I scan multiple specific ports?
**A:** Separate them with commas:
```bash
python port_scanner.py -t localhost -p 80,443,8080,3000
```

### Q: How do I scan a range of ports?
**A:** Use hyphen format:
```bash
# Scan ports 1 to 1000
python port_scanner.py -t localhost -p 1-1000

# Scan ports 8000 to 9000
python port_scanner.py -t localhost -p 8000-9000
```

### Q: What's banner grabbing?
**A:** It attempts to read the service banner/greeting from open ports.

Example:
```
Without banner grabbing:
[OPEN] Port 80/HTTP

With banner grabbing (-b):
[OPEN] Port 80/HTTP -> Apache/2.4.41 (Ubuntu)
```

Use it with `-b` flag:
```bash
python port_scanner.py -t localhost -p 80,443 -b
```

### Q: Can I scan external websites like google.com?
**A:** Yes, but:
- ✅ Google allows port scanning research
- ✅ Scanning main ports like 80, 443 is normal
- ❌ Don't be malicious or aggressive
- ❌ Don't scan 1:65535 on external sites

Example:
```bash
python port_scanner.py -t google.com -p 80,443
```

### Q: How do I view the results?
**A:** Results display in two places:

1. **Terminal** - Immediate output with summary
2. **Log file** - Detailed log in `port_scan.log`

View log:
```bash
cat port_scan.log
```

---

## Performance Questions

### Q: My scan is too slow. How do I speed it up?
**A:** Increase threads and reduce timeout:
```bash
# Current (slow)
python port_scanner.py -t target.com -p 1-10000

# Faster
python port_scanner.py -t target.com -p 1-10000 --threads 200 -T 1
```

### Q: My scan is causing network issues. How do I slow it down?
**A:** Reduce threads and increase timeout:
```bash
# Slower, more courteous scan
python port_scanner.py -t target.com -p 1-1000 --threads 20 -T 3
```

### Q: How long will a full port scan (1-65535) take?
**A:**
- **Local network, fast**: ~2-5 minutes
- **Local network, normal**: ~10-15 minutes
- **Internet, normal**: ~30-60 minutes

Depends on network speed and thread count.

### Q: Will this scan harm the target system?
**A:** Unlikely if:
- ✅ Using reasonable thread count (100-150)
- ✅ Using reasonable timeout (2-3 seconds)
- ✅ Not scanning intentionally to DoS

It might cause:
- ❌ Network load if using 500+ threads
- ❌ High CPU if scanning many ports
- ❌ Firewall alerts

---

## Technical Questions

### Q: How does the scanner detect open ports?
**A:** It attempts TCP connection to each port:
```
- Connection succeeds → OPEN
- Connection refused → CLOSED
- Connection times out → FILTERED
```

### Q: Why are some ports showing as filtered?
**A:** Usually firewall is blocking:
```bash
# Try from different network
# Or use longer timeout
python port_scanner.py -t target.com -p 80 -T 5
```

### Q: Can I scan UDP ports?
**A:** Not in v1.0. TCP only. UDP support planned for v1.1.

### Q: Can I modify the source code?
**A:** Yes! The license allows it. See [CONTRIBUTING.md](CONTRIBUTING.md).

### Q: How accurate is the service identification?
**A:** Pretty good for common ports:
- ✅ Port 80 = HTTP
- ✅ Port 443 = HTTPS
- ✅ Port 3306 = MySQL

But actual service depends on configuration.

---

## Troubleshooting

### Q: "Permission denied" error
**A:** You need higher privileges.

Windows:
- Right-click Command Prompt
- Select "Run as Administrator"

Linux/Mac:
```bash
sudo python port_scanner.py -t target.com -p 1-1024
```

### Q: "Address already in use" error
**A:** Usually not this tool's fault. Try:
```bash
# Try later
# Or use different port range
# Or use different target
```

### Q: Results showing all ports closed
**A:** This is normal! Most ports are closed unless:
- Running services
- Target is unreachable
- Firewall blocking all

Try known services:
```bash
python port_scanner.py -t google.com -p 80,443
```

### Q: No output after starting scan
**A:** Scanner is working, checking ports. Wait or:
- Try fewer ports
- Use `-v` for verbose output
- Check logs: `tail port_scan.log`

### Q: Getting timeout errors
**A:** Network is slow. Increase timeout:
```bash
python port_scanner.py -t slowhost.com -p 80 -T 5
```

---

## Compliance & Security

### Q: Is this for penetration testing?
**A:** Can be used for that, but:
- ✅ Only with written authorization
- ✅ Only on authorized systems
- ✅ Document all activities
- ✅ Professional tools might be better

### Q: Will this hide my scanning?
**A:** No, and that's intentional:
- ✅ All scans are logged on target
- ✅ Firewalls/IDS will detect
- ✅ This is for authorized use
- ✅ Not a stealth tool

### Q: Can I use this in my company?
**A:** Check with:
- Your IT department
- Security team
- Management
- Legal if scanning external targets

### Q: What if I scan something I shouldn't?
**A:** 
1. Stop immediately
2. Keep evidence
3. Contact legal/compliance
4. Don't repeat offense

See [SECURITY.md](SECURITY.md).

---

## GitHub & Sharing

### Q: Can I fork and modify this?
**A:** Yes! MIT License allows it.

Requirements:
- Include original license
- Credit original author
- Respect others' contributions

### Q: How do I contribute?
**A:** See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Forking process
- Coding standards
- Pull request procedure

### Q: Can I use this in my portfolio?
**A:** Absolutely! Perfect for:
- ✅ Cybersecurity internship projects
- ✅ Portfolio demonstration
- ✅ GitHub showcase
- ✅ Interview projects

Just ensure ethical use in examples.

---

## Feature Requests & Bugs

### Q: How do I request a feature?
**A:** Open a GitHub issue with:
- Description of feature
- Why you need it
- Use cases

### Q: How do I report a bug?
**A:** Open a GitHub issue with:
- What happened
- What should happen
- Steps to reproduce
- Your system info (OS, Python version)

### Q: How long until new features?
**A:** Depends on:
- Community interest
- Author's time
- Complexity of feature

Check [CHANGELOG.md](CHANGELOG.md) for roadmap.

---

## Learning & Development

### Q: Can I learn networking from this project?
**A:** Yes! Great for learning:
- Socket programming
- Multi-threading
- Network protocols
- Security concepts

### Q: How do I modify the code?
**A:** Good practice projects:
- Add more service ports
- Implement UDP scanning
- Add JSON export
- Create progress bar
- Add result caching

### Q: Where do I start if new to Python?
**A:** 
1. Read the code comments
2. Check [CONTRIBUTING.md](CONTRIBUTING.md)
3. Start with small modifications
4. Gradually add features

---

## Still Have Questions?

### Resources
- **README**: [README.md](README.md)
- **Getting Started**: [GETTING_STARTED.md](GETTING_STARTED.md)
- **Usage Guide**: [USAGE_GUIDE.md](USAGE_GUIDE.md)
- **Security Info**: [SECURITY.md](SECURITY.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

### Get Help
- Open an issue on GitHub
- Check existing issues for similar questions
- Read code comments for technical details
- Contact author for clarification

---

**Last Updated**: 2026-06-13

**Have a question not answered here?** Open an issue on GitHub!
