---
name: global-warming-pdf
description: >
  Use this skill to generate a professional, multi-page PDF report on Global Warming
  with data-driven graphics, charts, and visualizations using Python (matplotlib +
  reportlab). Trigger this skill whenever the user asks for a climate report, global
  warming PDF, environmental data visualization, CO2 chart PDF, temperature rise
  document, or any PDF that combines scientific charts with written content.
  Also trigger when user says "make a skills PDF", "PDF with graphs", "climate PDF",
  or "global warming document with graphics". This skill handles everything: chart
  generation, dark-themed styling, multi-page layout, tables, and final PDF output.
---

# Global Warming PDF with Graphics — Skill Guide

## Overview

Yeh skill ek **dark-themed, professional PDF report** banati hai jisme:
- 5 data-driven matplotlib charts hain
- ReportLab se multi-page PDF layout hai
- Key facts table hai
- Solutions section hai
- Fully automated — ek Python script se poora PDF taiyaar

---

## Libraries Required

```bash
pip install reportlab matplotlib numpy --break-system-packages
```

| Library | Kaam |
|---|---|
| `matplotlib` | Charts aur graphs banana |
| `reportlab` | PDF create karna (text, images, tables) |
| `numpy` | Data calculations aur trends |
| `io.BytesIO` | Charts ko disk pe save kiye bina memory mein rakhna |

---

## Skill Architecture

```
global-warming-pdf/
├── SKILL.md                  ← Yeh file (instructions)
└── global_warming_pdf.py     ← Main Python script
```

### Flow Diagram

```
START
  │
  ▼
[Step 1] 5 Chart Functions (matplotlib)
  │   chart_temperature_rise()   → Line chart: +1.2°C rise
  │   chart_co2_levels()         → Area chart: 315→423 ppm
  │   chart_sea_level()          → Line chart: +100mm rise
  │   chart_ghg_sources()        → Pie chart: emission sectors
  │   chart_arctic_ice()         → Trend chart: ice decline
  │
  ▼
[Step 2] make_chart(fig) → BytesIO
  │   Har chart ko PNG bytes mein convert karo
  │   Disk pe save nahi, memory mein rakho (fast!)
  │
  ▼
[Step 3] build_pdf(output_path)
  │   ReportLab "story" list banao:
  │   [Title, Subtitle, HR, Section, Body, Image, Caption, Table, ...]
  │   doc.build(story) → PDF file
  │
  ▼
OUTPUT: global_warming_report.pdf (3 pages, dark theme)
```

---

## Key Code Patterns

### Pattern 1 — Chart to Memory (BytesIO)

```python
def make_chart(fig) -> io.BytesIO:
    buf = io.BytesIO()                        # Memory buffer banao
    fig.savefig(buf, format='PNG', dpi=150,   # Figure PNG mein save karo
                bbox_inches='tight',
                facecolor=fig.get_facecolor())
    buf.seek(0)                               # Buffer ki shuruat pe wapas jao
    plt.close(fig)                            # Memory free karo
    return buf                                # Buffer return karo
```

**Kyun BytesIO?** — Disk pe likhne se slow hoga. Memory mein seedha pass karo ReportLab ko.

### Pattern 2 — Dark Theme for Charts

```python
fig, ax = plt.subplots(figsize=(9, 4), facecolor='#0d1117')
ax.set_facecolor('#0d1117')          # Dark background
ax.tick_params(colors='#aaaaaa')    # Grey tick labels
for spine in ax.spines.values():
    spine.set_edgecolor('#333333')  # Dark borders
```

### Pattern 3 — ReportLab Story List

```python
story = []
story.append(Paragraph("Title", title_style))   # Text add karo
story.append(Spacer(1, 0.3*inch))               # Space add karo
story.append(Image(buf, width=16*cm, height=7*cm))  # Chart add karo
story.append(Table(data, style=table_style))    # Table add karo
story.append(PageBreak())                       # Naya page
doc.build(story)                                # PDF banao!
```

### Pattern 4 — Custom Paragraph Styles

```python
title_style = ParagraphStyle(
    'CustomTitle',
    fontSize=26,
    textColor=colors.HexColor('#ff4444'),  # Lal rang
    alignment=TA_CENTER,
    fontName='Helvetica-Bold',
)
```

---

## Charts Explained (Hinglish)

### Chart 1 — Temperature Rise (Line Chart)
```
Data:   1880 se 2023 tak temperature anomaly
X-axis: Year (Saal)
Y-axis: °C anomaly (0 se upar = garam, neeche = thanda)
Color:  Lal = warm years, Neela = cool years
Key:    +1.2°C today visible hai clearly
```

### Chart 2 — CO2 Levels (Area Chart)
```
Data:   1960 se 2023 tak CO2 ppm
X-axis: Year
Y-axis: Parts per million (ppm)
Color:  Orange fill
Key:    420 ppm danger line dotted red mein
```

### Chart 3 — Sea Level (Line + Fill)
```
Data:   1993 se 2023 tak satellite altimetry data
X-axis: Year
Y-axis: mm rise from 1993 baseline
Color:  Blue fill
Key:    ~100mm total rise dikhata hai
```

### Chart 4 — GHG Sources (Pie Chart)
```
Sectors: Energy 34%, Industry 24%, Transport 16%,
         Agriculture 11%, Buildings 6%, Other 9%
Colors:  Alag alag bright colors har sector ke liye
```

### Chart 5 — Arctic Ice (Trend Line)
```
Data:   1979 se 2023 September minimum ice extent
X-axis: Year
Y-axis: Million km²
Key:    Red dashed trend line — clearly -13%/decade
```

---

## PDF Structure (3 Pages)

```
PAGE 1
├── 🌍 Title: GLOBAL WARMING
├── Subtitle + HR line
├── Introduction paragraph
├── Section: Rising Global Temperatures
├── Body text
└── Chart 1 (Temperature) + Caption

PAGE 2
├── Section: CO2 Concentration
├── Body text + Chart 2
├── [PAGE BREAK]
├── Section: Sea Level Rise
├── Body text + Chart 3
├── Section: GHG Sources (Pie)
└── Body text + Chart 4

PAGE 3
├── [PAGE BREAK]
├── Section: Arctic Ice Decline
├── Body text + Chart 5
├── Key Facts Table (6 rows, dark styled)
├── HR line
├── What Can We Do? (6 bullet solutions)
└── Footer (sources, credits)
```

---

## Table Styling

```python
TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#cc2200')),  # Header lal
    ('TEXTCOLOR',  (0,0), (-1,0), colors.white),
    ('ROWBACKGROUNDS', (0,1), (-1,-1),
        [colors.HexColor('#1a1a2e'), colors.HexColor('#16213e')]),  # Zebra rows
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#333355')),
])
```

---

## Output

```
File:   global_warming_report.pdf
Pages:  3
Size:   A4 (210 × 297 mm)
Theme:  Dark (navy/black background, colored accents)
Charts: 5 matplotlib graphics
Table:  1 key facts table
```

---

## Common Customizations

### Alag topic ke liye use karna ho toh:
1. Chart functions mein data replace karo
2. `body_style` text update karo
3. Table rows badlo
4. Title change karo

### Colors change karne ke liye:
```python
# Accent color
colors.HexColor('#ff4444')  # Lal → apna rang daalo

# Background
facecolor='#0d1117'         # Dark navy → koi bhi hex code
```

### Page size change:
```python
from reportlab.lib.pagesizes import A4, letter, A3
doc = SimpleDocTemplate("out.pdf", pagesize=A3)  # A3 bada page
```

---

## Run Karo

```bash
python global_warming_pdf.py
# Output: /mnt/user-data/outputs/global_warming_report.pdf
```

---

## Dependencies Summary

```
Python 3.8+
├── matplotlib >= 3.5
├── reportlab >= 3.6
└── numpy >= 1.21
```

*Sources: NASA GISS, NOAA, NSIDC, IEA, Our World in Data*
