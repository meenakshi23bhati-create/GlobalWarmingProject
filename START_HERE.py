"""
╔══════════════════════════════════════════════════════╗
║         Universal AI PDF Generator — START HERE      ║
║         Groq LLaMA 3.3 70B — FREE & FAST             ║
╚══════════════════════════════════════════════════════╝

Yahi file sabse pehle chalao:
    python START_HERE.py

Yeh automatically:
    ✅ Libraries check + install karegi
    ✅ API Key check karegi
    ✅ Topic poochegi
    ✅ PDF generate karegi
    ✅ Batayegi file kahan save hui
"""

import os
import sys
import subprocess

# ─────────────────────────────────────────
# COLORS FOR TERMINAL
# ─────────────────────────────────────────
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def hr(char="━", width=56):
    print(char * width)

def success(msg): print(f"  {GREEN}✓{RESET} {msg}")
def error(msg):   print(f"  {RED}✗{RESET} {msg}")
def info(msg):    print(f"  {BLUE}→{RESET} {msg}")
def warn(msg):    print(f"  {YELLOW}!{RESET} {msg}")


# ─────────────────────────────────────────
# STEP 1: LIBRARY CHECK + INSTALL
# ─────────────────────────────────────────
def check_and_install_libraries():
    print()
    hr()
    print(f"  {BOLD}Step 1 — Libraries Check{RESET}")
    hr()

    required = {
        "groq":        "groq",
        "reportlab":   "reportlab",
        "matplotlib":  "matplotlib",
    }

    all_ok = True
    for lib, pkg in required.items():
        try:
            __import__(lib)
            success(f"{lib} — already installed")
        except ImportError:
            warn(f"{lib} — install ho raha hai...")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", pkg, "-q"],
                capture_output=True
            )
            if result.returncode == 0:
                success(f"{lib} — install ho gaya!")
            else:
                error(f"{lib} — install failed!")
                all_ok = False

    return all_ok


# ─────────────────────────────────────────
# STEP 2: API KEY CHECK
# ─────────────────────────────────────────
def check_api_key():
    print()
    hr()
    print(f"  {BOLD}Step 2 — Groq API Key Check{RESET}")
    hr()

    api_key = os.environ.get("GROQ_API_KEY", "").strip()

    if not api_key:
        error("GROQ_API_KEY set nahi hai!")
        print()
        print("  Key kaise set karein:")
        print()
        print(f"  {YELLOW}Windows PowerShell:{RESET}")
        print('  $env:GROQ_API_KEY="gsk_xxxxxxxxxxxx"')
        print()
        print(f"  {YELLOW}Free key kahan se milegi:{RESET}")
        print("  1. https://console.groq.com par jao")
        print("  2. Google se login karo")
        print("  3. 'API Keys' → 'Create API Key' → copy karo")
        print()
        return False

    if not api_key.startswith("gsk_"):
        warn("Key ka format sahi nahi lagta (gsk_ se shuru honi chahiye)")
        warn("Phir bhi try karte hain...")

    success(f"API Key mili: {api_key[:8]}...{api_key[-4:]}")

    # Quick connection test
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=5
        )
        success("Groq connection — sahi kaam kar raha hai!")
        return True
    except Exception as e:
        error(f"Connection failed: {str(e)[:80]}")
        return False


# ─────────────────────────────────────────
# STEP 3: TOPIC INPUT
# ─────────────────────────────────────────
def get_topic():
    print()
    hr()
    print(f"  {BOLD}Step 3 — Topic Choose Karo{RESET}")
    hr()
    print()
    print("  Topic examples:")
    print(f"  {BLUE}Science  :{RESET} Black Holes, Quantum Physics, DNA, Climate Change")
    print(f"  {BLUE}History  :{RESET} Mughal Empire, World War 2, Ancient Egypt")
    print(f"  {BLUE}Tech     :{RESET} Artificial Intelligence, Blockchain, Electric Vehicles")
    print(f"  {BLUE}Health   :{RESET} Human Brain, Cancer Research, Yoga")
    print(f"  {BLUE}Finance  :{RESET} Stock Market, Cryptocurrency, Startups")
    print()
    print("  (Ya references/topics_guide.md dekho aur topics ke liye)")
    print()

    while True:
        topic = input(f"  {BOLD}Apna topic likho:{RESET} ").strip()
        if topic:
            return topic
        print("  Topic khaali nahi hona chahiye! Dobara likho.")


# ─────────────────────────────────────────
# STEP 4: SETTINGS
# ─────────────────────────────────────────
def get_settings():
    print()
    hr()
    print(f"  {BOLD}Step 4 — Settings (Enter dabao default ke liye){RESET}")
    hr()
    print()

    # Pass score
    ps = input(f"  Pass score? {YELLOW}[default: 7]{RESET} ").strip()
    pass_score = int(ps) if ps.isdigit() and 1 <= int(ps) <= 10 else 7

    # Max attempts
    ma = input(f"  Max attempts? {YELLOW}[default: 3]{RESET} ").strip()
    max_attempts = int(ma) if ma.isdigit() and 1 <= int(ma) <= 5 else 3

    print()
    info(f"Pass Score   : {pass_score}/10")
    info(f"Max Attempts : {max_attempts}")

    return pass_score, max_attempts


# ─────────────────────────────────────────
# STEP 5: RUN PDF GENERATOR
# ─────────────────────────────────────────
def run_generator(topic, pass_score, max_attempts):
    print()
    hr()
    print(f"  {BOLD}Step 5 — PDF Generate Ho Rahi Hai...{RESET}")
    hr()
    print()

    script = os.path.join(os.path.dirname(__file__), "Pdf_generator .py")
    if not os.path.exists(script):
        error(f"Pdf_generator .py nahi mila!")
        error("Make sure 'Pdf_generator .py' isi folder mein hai.")
        return False

    result = subprocess.run([
        sys.executable, script,
        "--topic", topic,
        "--pass-score", str(pass_score),
        "--max-attempts", str(max_attempts)
    ])

    return result.returncode == 0


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────
def main():
    # Banner
    print()
    print(f"  {BOLD}{'═'*52}{RESET}")
    print(f"  {BOLD}   Universal AI PDF Generator{RESET}")
    print(f"  {BOLD}   Groq LLaMA 3.3 70B — FREE & FAST{RESET}")
    print(f"  {BOLD}{'═'*52}{RESET}")

    # Step 1 — Libraries
    if not check_and_install_libraries():
        error("Libraries install nahi ho payi. scripts/install_deps.py chalao.")
        sys.exit(1)

    # Step 2 — API Key
    if not check_api_key():
        error("API Key sahi nahi hai. scripts/check_api_key.py chalao.")
        sys.exit(1)

    # Step 3 — Topic
    topic = get_topic()

    # Step 4 — Settings
    pass_score, max_attempts = get_settings()

    # Step 5 — Generate
    success_flag = run_generator(topic, pass_score, max_attempts)

    if success_flag:
        print()
        hr("═")
        success(f"PDF ready hai OUTPUT/ folder mein!")
        success(f"Topic: {topic}")
        hr("═")
    else:
        print()
        error("PDF generate nahi ho payi. Error dekho upar.")

    print()


if __name__ == "__main__":
    main()