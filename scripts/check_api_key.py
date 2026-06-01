"""
Groq API Key Checker
====================
GROQ_API_KEY sahi hai ya nahi check karta hai.

Usage:
    python scripts/check_api_key.py
"""

import os
import sys

GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def hr(char="━", width=50):
    print(char * width)

def main():
    print()
    hr()
    print("  Groq API Key Checker")
    hr()
    print()

    # Check 1: Key environment mein hai?
    api_key = os.environ.get("GROQ_API_KEY", "").strip()

    if not api_key:
        print(f"  {RED}✗ GROQ_API_KEY set nahi hai!{RESET}")
        print()
        print(f"  {BOLD}Key kaise set karein:{RESET}")
        print()
        print(f"  {YELLOW}Windows PowerShell:{RESET}")
        print('  $env:GROQ_API_KEY="gsk_xxxxxxxxxxxx"')
        print()
        print(f"  {YELLOW}Free key kahan se milegi:{RESET}")
        print("  1. https://console.groq.com par jao")
        print("  2. Google se login karo")
        print("  3. 'API Keys' → 'Create API Key'")
        print("  4. Copy karo aur upar wali command mein paste karo")
        print()
        hr()
        sys.exit(1)

    # Check 2: Format sahi hai?
    print(f"  {GREEN}✓{RESET} Key mili: {api_key[:8]}...{api_key[-4:]}")

    if not api_key.startswith("gsk_"):
        print(f"  {YELLOW}! Key gsk_ se shuru nahi hoti — format check karo{RESET}")
    else:
        print(f"  {GREEN}✓{RESET} Key format sahi hai (gsk_...)")

    # Check 3: Groq connection test
    print()
    print(f"  {BLUE}→{RESET} Groq se connect kar rahe hain...")

    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Say OK"}],
            max_tokens=5
        )
        print(f"  {GREEN}✓ Connection successful!{RESET}")
        print(f"  {GREEN}✓ Model: llama-3.3-70b-versatile — ready!{RESET}")
        print()
        hr()
        print(f"  {GREEN}✓ Sab theek hai! PDF generate kar sakte ho.{RESET}")
        print()
        print("  Ab chalao:")
        print("  python START_HERE.py")

    except ImportError:
        print(f"  {RED}✗ groq library install nahi hai!{RESET}")
        print("  Chalao: python scripts/install_deps.py")

    except Exception as e:
        print(f"  {RED}✗ Connection failed!{RESET}")
        err = str(e)
        if "invalid api key" in err.lower() or "401" in err:
            print(f"  {RED}  API Key galat hai — console.groq.com se nayi key lo{RESET}")
        elif "429" in err:
            print(f"  {YELLOW}  Rate limit — thodi der baad try karo{RESET}")
        else:
            print(f"  Error: {err[:100]}")

    print()
    hr()
    print()


if __name__ == "__main__":
    main()