#!/usr/bin/env python3
"""
Example usage scripts for Port Scanner

Run these examples to see different scanning scenarios
"""

import subprocess
import sys

def run_example(description, command):
    """Run an example and show output."""
    print("\n" + "="*70)
    print(f"EXAMPLE: {description}")
    print("="*70)
    print(f"Command: {command}\n")
    subprocess.run(command, shell=True)

def main():
    print("""
╔══════════════════════════════════════════════════════════════════╗
║         PORT SCANNER - EXAMPLE USAGE DEMONSTRATIONS              ║
║                                                                  ║
║ These examples show different ways to use the port scanner      ║
║ with various options and targets.                               ║
╚══════════════════════════════════════════════════════════════════╝
    """)
    
    examples = [
        ("Scan localhost - common web ports",
         "python port_scanner.py -t localhost -p 80,443,8080,3000"),
        
        ("Scan with banner grabbing",
         "python port_scanner.py -t localhost -p 80,443 -b"),
        
        ("Quick scan of common services",
         "python port_scanner.py -t localhost -p 21,22,23,25,80,110,143,443,445,3306"),
        
        ("Verbose scan of port range",
         "python port_scanner.py -t localhost -p 1-1024 -v"),
        
        ("Scan with custom timeout",
         "python port_scanner.py -t localhost -p 1-500 -T 1"),
        
        ("Fast scan with many threads",
         "python port_scanner.py -t localhost -p 1-1000 --threads 200"),
    ]
    
    print("\nAvailable examples:")
    for i, (desc, cmd) in enumerate(examples, 1):
        print(f"{i}. {desc}")
    
    print("\nRun with: python examples.py")
    print("\nOr run individual commands directly:")
    for desc, cmd in examples:
        print(f"\n  # {desc}")
        print(f"  {cmd}")

if __name__ == "__main__":
    main()
