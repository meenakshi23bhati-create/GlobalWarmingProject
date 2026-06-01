# 🤖 Universal AI PDF Generator
### Powered by Groq LLaMA 3.3 70B — Completely FREE

---

## 📌 Project Kya Hai?

Yeh ek **AI-powered PDF Generator** hai jo kisi bhi topic par ek professional, dark-themed PDF report banata hai — bilkul free mein!

- ✅ Koi bhi topic likho → AI content banata hai
- ✅ AI khud content ko **10 mein se score** deta hai
- ✅ Score **7 se kam** → automatically improve karke retry
- ✅ Score **7 ya zyada** → professional **PDF ready**!

---

## 📁 Project Structure

```
GlobalWarmingProject/
│
├── START_HERE.py              ← ✅ YAHI PEHLE CHALAO
├── Pdf_generator .py          ← Main PDF engine (AI + Scoring + PDF)
├── README.md                  ← Yeh file
├── SKILL.md                   ← Claude AI ke liye instruction manual
│
├── scripts/
│   ├── install_deps.py        ← Libraries install karo
│   └── check_api_key.py       ← API key test karo
│
├── references/
│   └── topics_guide.md        ← 60+ topic ideas category wise
│
└── OUTPUT/                    ← ✅ PDF yahan save hogi (auto-create)
    └── <topic>_report.pdf
```

---

## 🚀 Kaise Shuru Karein (Step by Step)

### Step 1 — Free API Key Lo

1. [console.groq.com](https://console.groq.com) par jao
2. Google account se login karo
3. **"API Keys"** → **"Create API Key"** → copy karo
4. Key aisi dikhti hai: `gsk_xxxxxxxxxxxxxxxxxxxx`

---

### Step 2 — Libraries Install Karo

```powershell
python scripts/install_deps.py
```

Ya seedha:

```powershell
pip install groq reportlab matplotlib
```

---

### Step 3 — API Key Set Karo

**Windows PowerShell:**
```powershell
$env:GROQ_API_KEY="gsk_xxxxxxxxxxxxxxxxxxxx"
```

**API Key check karo:**
```powershell
python scripts/check_api_key.py
```

---

### Step 4 — PDF Generate Karo

```powershell
python START_HERE.py
```

Yeh automatically:
- ✅ Libraries check + install karega
- ✅ API key verify karega
- ✅ Topic poochega
- ✅ AI se content banayega
- ✅ Score check karega (retry if < 7)
- ✅ PDF save karega OUTPUT/ folder mein

---

## ⚡ Quick Commands

```powershell
# Interactive mode (recommended)
python START_HERE.py

# Seedha topic do
python "Pdf_generator .py" --topic "Black Holes"

# Custom pass score
python "Pdf_generator .py" --topic "Mughal Empire" --pass-score 8

# Zyada retry attempts
python "Pdf_generator .py" --topic "Quantum Physics" --max-attempts 5

# Libraries install
python scripts/install_deps.py

# API key check
python scripts/check_api_key.py
```

---

## 📊 PDF Mein Kya Hoga?

| Page | Content |
|------|---------|
| Page 1 | Title, Date, Quality Score (PASS/FAIL), Introduction |
| Page 2+ | Background & History, Key Concepts, Facts & Data, Applications, Current Status, Conclusion |
| Last Page | Score Chart, Attempts Table, LLM Feedback (Strengths + Improvements) |

---

## 🎯 Quality Scoring System

AI content ko **5 criteria** par judge karta hai (2 points each):

| Criteria | Points |
|----------|--------|
| Accuracy & Factual Correctness | 0–2 |
| Depth & Comprehensiveness | 0–2 |
| Clarity & Writing Quality | 0–2 |
| Structure & Organization | 0–2 |
| Specific Facts, Data & Examples | 0–2 |
| **Total** | **0–10** |

- **Score ≥ 7** → ✅ PASS — PDF ban jaati hai
- **Score < 7** → 🔄 Auto-improve + Retry (max 3 attempts)

---

## 💡 Topic Ideas

| Category | Examples |
|----------|---------|
| 🔭 Science | Black Holes, Quantum Physics, DNA, Solar System |
| 🏛️ History | Mughal Empire, World War 2, Ancient Egypt |
| 💻 Technology | Artificial Intelligence, Blockchain, Electric Vehicles |
| 🏥 Health | Human Brain, Cancer Research, Yoga & Meditation |
| 💰 Finance | Stock Market, Cryptocurrency, Startup Ecosystem |
| 🌍 Environment | Climate Change, Deforestation, Renewable Energy |

> 📖 Aur topics ke liye: `references/topics_guide.md` dekho

---

## ❓ Common Problems & Solutions

| Problem | Solution |
|---------|---------|
| `GROQ_API_KEY not set` | `$env:GROQ_API_KEY="gsk_..."` chalao |
| `ModuleNotFoundError` | `python scripts/install_deps.py` chalao |
| VS Code mein red lines | Sirf warning hai — script chalegi normally |
| Score always < 7 | `--pass-score 6` ya `--max-attempts 5` try karo |
| PDF nahi bani | `OUTPUT/` folder manually banao |
| Rate limit error | Thodi der baad try karo (free tier limit) |

---

## 🛠️ Technologies Used

| Technology | Kaam | Cost |
|------------|------|------|
| Python 3.8+ | Core language | Free |
| Groq API | LLaMA 3.3 70B inference | **Free** (1500 req/day) |
| ReportLab | PDF creatiFree |

---

## 📝 Test Results

| Topic | Score | Attempts | Status |
|-------|-------|---------|--------|
| Black Holes | 9/10 | 1 | ✅ PASS |
| Artificial Intelligence | 8/10 | 1 | ✅ PASS |
| Mughal Empire | 9/10 | 1 | ✅ PASS |
| Quantum Physics | 7/10 | 2 | ✅ PASS |
| Climate Change | 9/10 | 1 | ✅ PASS |

---

## ⚙️ Configuration
on | Free |
| Matplotlib | Score charts | 
`Pdf_generator .py` ke top mein yeh settings change kar sakte ho:

```python
MAX_ATTEMPTS = 3      # Kitni baar retry karna hai
PASS_SCORE   = 7      # Minimum passing score (1-10)
MODEL        = "llama-3.3-70b-versatile"  # Groq model
OUTPUT_DIR   = "OUTPUT"  # PDF save location
```

---

*Made with ❤️ using Python | Groq LLaMA 3.3 70B | ReportLab | Matplotlib*
*Free API: [console.groq.com](https://console.groq.com)*