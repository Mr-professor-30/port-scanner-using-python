# Port Scanner Project - Installation & Setup

Complete setup guide for your Port Scanner cybersecurity project.

## 🚀 System Requirements

- **Python**: 3.7, 3.8, 3.9, 3.10, 3.11, 3.12+
- **Operating System**: Windows, macOS, or Linux
- **Dependencies**: NONE! (Uses only Python standard library)
- **Storage**: ~2 MB
- **RAM**: ~30 MB during scanning

## ⬇️ Install Python

### Windows

**Option 1: Windows Store (Recommended)**
1. Open Microsoft Store
2. Search "Python 3.11" or "Python 3.12"
3. Click Install
4. Accept default settings
5. Wait for installation to complete

**Option 2: Official Website**
1. Visit https://www.python.org/downloads/
2. Click "Download Python 3.11" (or latest)
3. Run installer
4. ✅ **CHECK**: "Add Python to PATH" (Important!)
5. Click "Install Now"
6. Wait for completion

**Verify Installation:**
```cmd
python --version
# Output should be: Python 3.11.x (or similar)
```

### macOS

**Using Homebrew (Recommended):**
```bash
# Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python3

# Verify
python3 --version
```

**Using Official Website:**
1. Visit https://www.python.org/downloads/macos/
2. Download macOS installer
3. Run installer
4. Follow prompts
5. Verify: `python3 --version`

### Linux

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip
python3 --version
```

**Fedora/CentOS:**
```bash
sudo dnf install python3
python3 --version
```

**Arch:**
```bash
sudo pacman -S python
python --version
```

## 📁 Set Up the Project

### Step 1: Get the Code

**Option A: Clone from GitHub**
```bash
git clone https://github.com/yourusername/port-scanner.git
cd port-scanner
```

**Option B: Manual Download**
1. Download ZIP from GitHub
2. Extract to desired location
3. Navigate to folder in terminal

### Step 2: Verify Files

Check that all files are present:
```bash
cd port-scanner
ls -la
# or on Windows
dir
```

You should see:
- port_scanner.py
- README.md
- USAGE_GUIDE.md
- requirements.txt
- And other documentation files

## ✅ Verify Installation

Run the help command:

**Windows:**
```cmd
python port_scanner.py -h
```

**macOS/Linux:**
```bash
python3 port_scanner.py -h
```

You should see the help menu with all options listed.

## 🎯 First Scan

### Quick Test (Recommended)

Scan your local machine for common web ports:

**Windows:**
```cmd
python port_scanner.py -t localhost -p 80,443,8080
```

**macOS/Linux:**
```bash
python3 port_scanner.py -t localhost -p 80,443,8080
```

**Expected Output:**
```
====================================================================
                   PORT SCAN RESULTS
====================================================================
Target: localhost (127.0.0.1)
Scan Date: 2026-06-13 14:30:45
====================================================================

[+] OPEN PORTS (0-3)
----------------------------------------------------------------------
No services running (this is normal!)

[*] CLOSED PORTS (897)
----------------------------------------------------------------------
Total closed ports: 3

====================================================================
Total ports scanned: 3
Scan completed in 0.05 seconds
====================================================================
```

## 🔧 Setup Issues & Fixes

### Issue: "python: command not found" (macOS/Linux)

**Solution:**
```bash
# Use python3 instead of python
python3 port_scanner.py -h
```

Or create alias:
```bash
alias python=python3
# Now you can use: python port_scanner.py -h
```

### Issue: "Python was not found" (Windows)

**Solution 1: Add Python to PATH**
- Download Python from python.org
- During installation: ✅ CHECK "Add Python to PATH"
- Restart your terminal

**Solution 2: Use Full Path**
```cmd
C:\Users\YourUsername\AppData\Local\Programs\Python\Python311\python.exe port_scanner.py -h
```

**Solution 3: Use Windows Store Version**
```cmd
# Should work directly if installed from Store
python port_scanner.py -h
```

### Issue: "Permission denied" (Linux/macOS)

**Solution:**
```bash
chmod +x port_scanner.py
python3 port_scanner.py -h
```

## 🖥️ Running on Different Systems

### Windows - Standard Command Prompt
```cmd
cd C:\Users\YourUsername\Desktop\Port Scanner (Python)
python port_scanner.py -t localhost -p 80
```

### Windows - PowerShell
```powershell
cd "C:\Users\YourUsername\Desktop\Port Scanner (Python)"
python port_scanner.py -t localhost -p 80
```

### Windows - Using quickstart.bat
```cmd
cd "C:\Users\YourUsername\Desktop\Port Scanner (Python)"
quickstart.bat
# Then select option from menu
```

### macOS/Linux - Terminal
```bash
cd ~/Desktop/Port\ Scanner\ \(Python\)
python3 port_scanner.py -t localhost -p 80
```

### macOS/Linux - With Alias
```bash
# Add to ~/.bashrc or ~/.zshrc
alias port-scanner="python3 /path/to/port_scanner.py"

# Then use globally
port-scanner -t localhost -p 80
```

## 📝 Configuration

### Python Version Compatibility

The tool works with:
- ✅ Python 3.7
- ✅ Python 3.8
- ✅ Python 3.9
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12+

Check your version:
```bash
python --version  # Windows
python3 --version # macOS/Linux
```

### No Configuration Files Needed

This tool works immediately without any setup files!

Everything is configured via command-line arguments:
```bash
python port_scanner.py -t TARGET -p PORTS [OPTIONS]
```

## 🚀 Common Setup Commands

### Basic Setup on Windows
```cmd
# 1. Navigate to project folder
cd "C:\Users\YourUsername\Desktop\Port Scanner (Python)"

# 2. Verify Python
python --version

# 3. View help
python port_scanner.py -h

# 4. Run first scan
python port_scanner.py -t localhost -p 80,443
```

### Basic Setup on macOS/Linux
```bash
# 1. Navigate to project folder
cd ~/Desktop/Port\ Scanner\ \(Python\)

# 2. Verify Python
python3 --version

# 3. View help
python3 port_scanner.py -h

# 4. Run first scan
python3 port_scanner.py -t localhost -p 80,443
```

## 📚 Next Steps

After successful installation:

1. **Read Documentation**
   - Start with: `README.md`
   - Then: `GETTING_STARTED.md`

2. **Learn Usage**
   - Check: `USAGE_GUIDE.md`
   - Review: `GITHUB_SHOWCASE.md` for portfolio tips

3. **Understand Ethics**
   - Read: `SECURITY.md` before scanning anything

4. **Try Examples**
   - See: `examples.py` for usage ideas

5. **Explore Code**
   - Read: `port_scanner.py` comments

## ✨ Optimization (Optional)

### Create Windows Shortcut

**Quick way to run scanner:**

1. Right-click desktop → New → Shortcut
2. Paste: `cmd /k cd C:\Users\YourUsername\Desktop\Port Scanner (Python) && python port_scanner.py -h`
3. Name: "Port Scanner Help"
4. Click Finish

### Create Shell Alias (macOS/Linux)

Add to `~/.bash_profile` or `~/.zshrc`:
```bash
alias ps="python3 /path/to/port_scanner.py"
```

Then use globally:
```bash
ps -t localhost -p 80
```

### Create Windows Batch Files

Windows users can use provided `quickstart.bat` for easy menu-driven access.

## 🐛 Troubleshooting

### Still Having Issues?

1. **Check Python Installation**
   ```bash
   python --version
   ```

2. **Check File Location**
   ```bash
   # Make sure you're in project directory
   dir port_scanner.py  # Windows
   ls port_scanner.py   # macOS/Linux
   ```

3. **Check Syntax**
   ```bash
   python -m py_compile port_scanner.py
   # Should complete without error
   ```

4. **Test Socket Library**
   ```bash
   python -c "import socket; print('Socket OK')"
   ```

5. **Run with Verbose Output**
   ```bash
   python port_scanner.py -t localhost -p 80 -v
   ```

## 📋 Pre-Flight Checklist

Before your first real scan:

- [ ] Python 3.7+ installed
- [ ] Python in PATH (can run `python --version`)
- [ ] Project files downloaded/cloned
- [ ] Can view help: `python port_scanner.py -h`
- [ ] Read SECURITY.md for ethical guidelines
- [ ] Have written permission to scan target (if external)
- [ ] Understand firewall implications
- [ ] Know your network environment

## 🎓 Learning Resources

**Python Basics:**
- python.org/docs
- Real Python tutorials

**Networking:**
- Socket programming
- TCP/IP protocols
- Port scanning concepts

**Cybersecurity:**
- OWASP resources
- Network security fundamentals
- Ethical hacking principles

## 📞 Getting Help

1. **Check Documentation**
   - FAQ.md - 50+ common questions
   - USAGE_GUIDE.md - Detailed guide
   - PROJECT_STRUCTURE.md - File overview

2. **Review Code Comments**
   - port_scanner.py has detailed comments

3. **GitHub Issues**
   - Search existing issues
   - Create new issue with details

4. **Communities**
   - Reddit: r/cybersecurity, r/learnprogramming
   - Stack Overflow
   - GitHub Discussions

---

## Ready? Let's Go! 🚀

Once everything is set up, start with:

```bash
python port_scanner.py -t localhost -p 80,443,8080
```

Then explore the documentation files to learn all the features!

**Questions?** Check [FAQ.md](FAQ.md) for 50+ answered questions!

---

**Created**: 2026-06-13  
**Updated**: 2026-06-13  
**Status**: Ready for Cybersecurity Internship Project
