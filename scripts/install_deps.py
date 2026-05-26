"""
install_deps.py
===============
Yeh script automatically check karti hai ki saari libraries install hain ya nahi.
Agar nahi hain toh install kar deti hai.

Kaise chalao:
    python scripts/install_deps.py
"""

import subprocess
import sys

REQUIRED = [
    ("matplotlib", "matplotlib"),
    ("numpy",      "numpy"),
    ("reportlab",  "reportlab"),
]

def check_and_install():
    print("=" * 45)
    print("  Global Warming PDF — Dependency Checker")
    print("=" * 45)

    all_ok = True

    for import_name, pip_name in REQUIRED:
        try:
            __import__(import_name)
            print(f"  ✅  {pip_name:15s}  — already installed")
        except ImportError:
            print(f"  ⬇️   {pip_name:15s}  — installing...")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", pip_name,
                 "--break-system-packages", "-q"],
                capture_output=True, text=True
            )
            if result.returncode == 0:
                print(f"  ✅  {pip_name:15s}  — installed!")
            else:
                print(f"  ❌  {pip_name:15s}  — FAILED: {result.stderr.strip()}")
                all_ok = False

    print("=" * 45)
    if all_ok:
        print("  🎉  Sab ready hai! PDF bana sakte ho.")
    else:
        print("  ⚠️   Kuch libraries install nahi huiN. Check karo.")
    print("=" * 45)

if __name__ == "__main__":
    check_and_install()
