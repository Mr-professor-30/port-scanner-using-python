# Contributing to Port Scanner

Thank you for your interest in contributing! This document explains how to contribute to the project.

## Code of Conduct

- Be respectful and professional
- Use this tool ethically and legally
- Only test systems you own or have permission to test

## How to Contribute

### 1. Fork the Repository
Click the "Fork" button on GitHub to create your own copy.

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Your Changes
Implement your feature or fix.

### 4. Test Your Changes
```bash
# Test the modified scanner
python port_scanner.py -t localhost -p 80,443,8080
```

### 5. Commit Your Changes
```bash
git commit -m "Add: descriptive message about your change"
```

### 6. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 7. Create a Pull Request
Go to GitHub and create a pull request describing your changes.

## Types of Contributions

### Bug Fixes
- Found a bug? Submit an issue first with details
- Create a fix and test it thoroughly
- Reference the issue in your PR

### New Features
- Discuss major features in an issue first
- Keep the codebase simple and readable
- Add documentation for new features
- Include comments explaining complex logic

### Documentation
- Improve README or guides
- Add code comments
- Fix typos or unclear explanations

### Performance Improvements
- Benchmark before and after
- Ensure changes don't break functionality
- Document performance gains

## Coding Standards

### Python Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Keep functions focused and small
- Add docstrings to classes and functions

Example:
```python
def scan_port(self, port: int) -> None:
    """
    Scan a single port.
    
    Args:
        port: Port number to scan
    """
    # Implementation here
```

### Comments
- Use comments to explain WHY, not WHAT
- Good: `# Retry with longer timeout if network is slow`
- Bad: `# Set timeout to 5`

### Code Organization
- Keep related code together
- Use clear naming conventions
- Avoid deeply nested code

## Feature Ideas

Want to work on something? Here are some ideas:

### Easy (Good for Beginners)
- [ ] Add more service port mappings
- [ ] Improve error messages
- [ ] Add config file support
- [ ] Create progress bar

### Medium (Intermediate)
- [ ] Export results to CSV/JSON
- [ ] Scan multiple targets
- [ ] UDP port scanning
- [ ] Service version detection

### Advanced (Experienced)
- [ ] OS detection
- [ ] Vulnerability database integration
- [ ] Web dashboard interface
- [ ] Shodan API integration
- [ ] Rate limiting/throttling

## Testing

Before submitting a PR:

1. Test with your local machine
```bash
python port_scanner.py -t localhost -p 80,443
```

2. Test with range scanning
```bash
python port_scanner.py -t localhost -p 1-1000
```

3. Test with different options
```bash
python port_scanner.py -t localhost -p 80,443 -b -v
```

4. Check logs are created properly
```bash
cat port_scan.log
```

## Documentation Standards

When adding features, update:
- **README.md** - Feature overview
- **USAGE_GUIDE.md** - How to use new feature
- **Code comments** - Technical details
- **Examples** - Usage examples

## Commit Message Format

```
Type: Brief description

Longer explanation if needed. Reference issues with #123.

Examples of types:
- Add: New feature
- Fix: Bug fix
- Docs: Documentation update
- Refactor: Code restructuring
- Perf: Performance improvement
```

## Questions?

- Check existing issues and PRs
- Read the USAGE_GUIDE.md
- Review the code comments
- Open a new issue with questions

## License

By contributing, you agree your code will be licensed under the MIT License.

---

Happy contributing! 🎉
