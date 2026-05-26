# -*- coding: utf-8 -*-
"""
START_HERE.py  <-- Yahi file pehle chalao!
Yeh script automatically:
  1. Saari libraries install karegi
  2. PDF generate karegi
  3. Aapko batayegi file kahan save hui
"""

import subprocess
import sys
import os

print("")
print("==========================================")
print("   GLOBAL WARMING PDF PROJECT")
print("   Welcome! Shuru karte hain...")
print("==========================================")
print("")

# Step 1: Libraries install karo
print("Step 1: Libraries check & install ho rahi hain...")
print("")

libs = ["matplotlib", "numpy", "reportlab"]
for lib in libs:
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", lib, "-q"],
        capture_output=True, text=True
    )
    status = "OK" if result.returncode == 0 else "FAILED"
    print(f"  [{status}]  {lib}")

# Step 2: PDF banao
print("")
print("Step 2: PDF ban rahi hai (thoda wait karo)...")
print("")

script_dir  = os.path.dirname(os.path.abspath(__file__))
pdf_script  = os.path.join(script_dir, "global_warming_pdf.py")
output_dir  = os.path.join(script_dir, "OUTPUT")
output_path = os.path.join(output_dir, "global_warming_report.pdf")
os.makedirs(output_dir, exist_ok=True)

result = subprocess.run(
    [sys.executable, pdf_script, "--output", output_path],
    capture_output=True, text=True
)

if result.returncode == 0:
    print("")
    print("==========================================")
    print("   PDF BAN GAYI!")
    print("")
    print("   Yahan milegi:")
    print("   OUTPUT/global_warming_report.pdf")
    print("==========================================")
    print("")
else:
    print("ERROR - Kuch galat hua:")
    print(result.stderr)