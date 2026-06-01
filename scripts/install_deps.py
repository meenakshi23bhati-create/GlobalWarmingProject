"""
Library Installer
=================
Saari required libraries install karta hai.

Usage:
    python scripts/install_deps.py
"""

import sys
import subprocess

GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
RESET  = "\033[0m"

def hr(char="━", width=50):
    print(char * width)

LIBRARIES = [
    ("groq",        "groq",        "Groq AI API — FREE LLaMA model"),
    ("reportlab",   "reportlab",   "PDF banana"),
    ("matplotlib",  "matplotlib",  "Score charts banana"),
]

def main():
    print()
    hr()
    print("  Library Installer")
    hr()
    print()

    all_ok = True
    for lib, pkg, desc in LIBRARIES:
        try:
            __import__(lib)
            print(f"  {GREEN}✓{RESET} {lib:<15} — already installed  ({desc})")
        except ImportError:
            print(f"  {YELLOW}→{RESET} {lib:<15} — install ho raha hai... ({desc})")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", pkg, "-q"],
                capture_output=True
            )
            if result.returncode == 0:
                print(f"  {GREEN}✓{RESET} {lib:<15} — install ho gaya!")
            else:
                print(f"  {RED}✗{RESET} {lib:<15} — install FAILED!")
                print(f"    Error: {result.stderr.decode()[:100]}")
                all_ok = False

    print()
    hr()
    if all_ok:
        print(f"  {GREEN}✓ Sab libraries ready hain!{RESET}")
        print()
        print("  Ab chalao:")
        print("  python START_HERE.py")
    else:
        print(f"  {RED}✗ Kuch libraries install nahi huyi.{RESET}")
        print()
        print("  Manual try karo:")
        print("  pip install groq reportlab matplotlib")
    hr()
    print()


if __name__ == "__main__":
    main()