---
name: universal-pdf-generator-groq
description: >
  Use this skill to generate a professional, multi-page PDF report on ANY topic
  using Python (Groq LLaMA + reportlab + matplotlib). FREE to use — no paid API needed.
  The system generates content, scores it out of 10, auto-retries if score < 7,
  and produces a dark-themed PDF with score chart and LLM feedback.
  Trigger when user asks for: any topic PDF, AI-generated report, scored PDF,
  auto-improving PDF, quality-checked document, free AI PDF.
---

# Universal AI PDF Generator (Groq) — Skill Guide

## Overview

Yeh skill **kisi bhi topic** par professional PDF banati hai — bilkul FREE:
- **Groq API** (LLaMA 3.3 70B) se content generate hota hai
- LLM content ko **10 mein se marks deta hai**
- Score < 7 → content **auto-improve + retry** (max 3 attempts)
- Score >= 7 → dark-themed, multi-page **PDF ready**
- Attempts ka **score chart + table** PDF mein hota hai

---

## Libraries Required

```bash
pip install groq reportlab matplotlib
```

| Library      | Kaam                                    |
|--------------|-----------------------------------------|
| `groq`       | FREE LLaMA 3.3 70B API                  |
| `reportlab`  | Professional PDF banana                 |
| `matplotlib` | Score progress chart banana             |

---

## Free API Setup

```
1. https://console.groq.com par jao
2. Google se login karo
3. "API Keys" → "Create API Key" → copy karo (gsk_...)
4. PowerShell mein set karo:
   $env:GROQ_API_KEY="gsk_xxxxxxxxxxxx"
```

---

## File Structure

```
GlobalWarmingProject/
├── Pdf_generator .py    ← Main script (yahi chalao)
├── SKILL.md             ← Yeh file
└── OUTPUT/              ← PDF yahan banega (auto-create)
    └── <topic>_report.pdf
```

---

## Flow / Architecture

```
START
  │
  ▼
[User] Topic input deta hai
  │
  ▼
[Step 1] generate_content(topic, feedback)
  │   Groq LLaMA 3.3 70B se 600+ words report
  │   7 sections: Intro, History, Concepts, Facts,
  │               Applications, Current Status, Conclusion
  │
  ▼
[Step 2] score_content(topic, content)
  │   LLaMA hi content judge karta hai
  │   Returns: {"score": 1-10, "feedback": "...",
  │             "strengths": [...], "improvements": [...]}
  │
  ▼
[Step 3] Score Check
  │   score >= 7? → PDF banana shuru
  │   score < 7?  → feedback ke saath retry (max 3)
  │
  ▼
[Step 4] build_pdf(topic, content, score, attempts)
  │   Page 1+: Title, Score badge, Content (auto-flow)
  │   Last Page: Score chart + Table + LLM Feedback
  │
  ▼
OUTPUT: OUTPUT/<topic>_report.pdf
```

---

## Terminal Output (Kya dikhega)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Topic: Black Holes
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Pass Score  : 7/10
  Max Attempts: 3
  Model       : llama-3.3-70b-versatile  (FREE)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  [1/3] Content generate ho raha hai...
  [1/3] Scoring ho rahi hai...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Attempt 1  —  Score: 9/10  ✓ PASS
  Feedback: Well-structured with excellent depth...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Score 9/10 — Pass! PDF ban rahi hai...

════════════════════════════════════════════════════════
  PDF READY   : OUTPUT/Black_Holes_report.pdf
  Final Score : 9/10
  Attempts    : 1
════════════════════════════════════════════════════════
```

---

## PDF Structure

```
PAGE 1+  (auto-flow — no forced page breaks)
├── Topic Title (orange, bold, center)
├── AI-Generated Report | Date
├── Total Attempts | Model
├── Quality Score: X/10 PASS/FAIL (green/red)
├── Horizontal Rule
└── Content sections (auto pages tak flow):
    ├── Introduction
    ├── Background & History
    ├── Key Concepts
    ├── Important Facts & Data
    ├── Real-World Applications
    ├── Current Status & Recent Developments
    └── Conclusion

LAST PAGE  (Quality Analysis)
├── "Quality Analysis" heading
├── Score Bar Chart (green=pass, red=fail, yellow=pass line)
├── Attempts Table (Attempt | Score | Status | Feedback)
├── LLM Evaluation
│   ├── Strengths (green bullets)
│   └── Areas for Improvement (yellow bullets)
└── Footer (Groq API credit)
```

---

## Key Code Patterns

### Pattern 1 — Content auto-flow (no forced PageBreak)
```python
# Content pages mein automatically flow karta hai
for h, p in sections:
    add_section(h, p)   # ReportLab khud page todta hai

# Sirf Quality Analysis ke liye forced break
story.append(PageBreak())
story.append(Paragraph("Quality Analysis", S["section"]))
```

### Pattern 2 — Sentence-based paragraph splitting
```python
def add_section(h, p):
    all_sentences = []
    for line in lines:
        parts = re.split(r'(?<=[.!?])\s+', line)
        all_sentences.extend(parts)
    # 3 sentences = 1 paragraph
    for i in range(0, len(all_sentences), 3):
        chunk = ' '.join(all_sentences[i:i+3])
        story.append(Paragraph(chunk, body_style))
```

### Pattern 3 — Score retry loop
```python
for attempt in range(1, MAX_ATTEMPTS + 1):
    content  = generate_content(client, topic, prev_feedback)
    result   = score_content(client, topic, content)
    score    = result["score"]

    if score >= PASS_SCORE:   # 7
        build_pdf(...)
        break
    else:
        prev_feedback = result["feedback"]  # Next attempt ko pass karo
```

### Pattern 4 — Dark background on every page
```python
def draw_bg(canvas, doc):
    canvas.setFillColor(colors.HexColor("#0d1117"))
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
```

---

## CONFIG (Script ke top mein)

```python
MAX_ATTEMPTS = 3       # Kitni baar retry
PASS_SCORE   = 7       # Minimum passing score
MODEL        = "llama-3.3-70b-versatile"  # Groq FREE model
OUTPUT_DIR   = "OUTPUT"  # PDF save location
```

---

## Usage Commands

```powershell
# Interactive mode
python "Pdf_generator .py"

# Direct topic
python "Pdf_generator .py" --topic "Black Holes"

# Custom pass score
python "Pdf_generator .py" --topic "Mughal Empire" --pass-score 8

# Max attempts badlo
python "Pdf_generator .py" --topic "AI" --max-attempts 5
```

---

## Topic Ideas

| Category    | Topics                                          |
|-------------|-------------------------------------------------|
| Science     | Black Holes, Quantum Physics, DNA, Climate      |
| History     | Mughal Empire, WW2, Ancient Egypt               |
| Technology  | Artificial Intelligence, Blockchain, EVs        |
| Health      | Human Brain, Cancer Research, Yoga              |
| Finance     | Stock Market, Cryptocurrency, Startups          |

---

## Common Issues & Fixes

| Problem | Fix |
|---------|-----|
| `GROQ_API_KEY not set` | `$env:GROQ_API_KEY="gsk_..."` |
| `ModuleNotFoundError` | `pip install groq reportlab matplotlib` |
| Score always < 7 | `--pass-score 6` ya `--max-attempts 5` |
| PDF blank space | Content auto-flows, forced PageBreak sirf Quality Analysis ke liye |

---

## Dependencies

```
Python 3.8+
├── groq >= 0.5
├── reportlab >= 3.6
└── matplotlib >= 3.5
```

*Free API: https://console.groq.com | Model: LLaMA 3.3 70B Versatile*