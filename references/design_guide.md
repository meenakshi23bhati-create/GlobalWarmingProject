# Design & Color Theme Reference
> Yeh file PDF aur charts ke liye color palette aur design rules define karti hai.
> Naye themes banana ho toh yahan se colors lo.

---

## 🎨 Default Theme — "Dark Space"

```
Background (page):   #0d1117  (near black)
Background (alt row):#16213e  (dark navy)
Background (card):   #1a1a2e  (dark purple-navy)

Accent Red:    #ff4444   → Headings, hot years, danger lines
Accent Orange: #ff8800   → Section titles, CO2 chart
Accent Yellow: #ffaa00   → Temperature line
Accent Blue:   #00aaff   → Sea level, cool data
Accent Light:  #aaddff   → Arctic ice
Accent Purple: #aa44ff   → Industry sector

Text Primary:  #dddddd   → Body text
Text Muted:    #aaaaaa   → Axis labels, captions
Text Dark:     #666666   → Footer
Grid/Border:   #333333   → Chart spines
Table Grid:    #333355   → Table borders
```

---

## 🌈 Alternate Themes

### Theme 2 — "Clean White"
```
Background:     #ffffff
Text:           #222222
Accent:         #1a73e8  (Google blue)
Section titles: #d32f2f  (Material red)
Chart bg:       #f5f5f5
```

### Theme 3 — "Earth Tones"
```
Background:     #1b1b1b
Accent Green:   #4caf50
Accent Brown:   #795548
Accent Sky:     #87ceeb
Section:        #ff7043
```

---

## 📐 Layout Rules

```
Page size:       A4 (210 × 297 mm)
Margins:         Left/Right = 1.8 cm | Top/Bottom = 2.0 cm
Chart width:     16 cm  (full content width)
Chart height:    7 cm   (standard) / 8 cm (pie chart)
Pie chart width: 12 cm  (centered)

Font — Title:    Helvetica-Bold, 26pt,  red (#ff4444)
Font — Section:  Helvetica-Bold, 14pt,  orange (#ff8800)
Font — Body:     Helvetica,      10pt,  light grey (#dddddd)
Font — Caption:  Helvetica-Oblique, 8pt, muted (#888888)
Font — Footer:   Helvetica,       7pt,  dark grey (#666666)
```

---

## 🖼️ Chart Style Rules

```
Figure facecolor:   #0d1117
Axes facecolor:     #0d1117
Tick label color:   #aaaaaa
Spine color:        #333333
Title color:        white
DPI:                150
Format:             PNG (via BytesIO)
bbox_inches:        'tight'
```

---

## 📊 Chart Type → Best Use

| Chart Type | Kab use karo |
|---|---|
| `fill_between` line chart | Time series data (temperature, CO2, sea level) |
| Pie chart | Proportions / percentages (sectors) |
| Line + trend line | Decline data (arctic ice) |
| Bar chart | Country comparisons, year-wise totals |
| Scatter plot | Correlation dikhana ho |

---

## 🗂️ Table Style Quick Reference

```python
# Header row
('BACKGROUND', (0,0), (-1,0), colors.HexColor('#cc2200'))
('TEXTCOLOR',  (0,0), (-1,0), colors.white)
('FONTNAME',   (0,0), (-1,0), 'Helvetica-Bold')

# Data rows — zebra pattern
('ROWBACKGROUNDS', (0,1), (-1,-1),
    [colors.HexColor('#1a1a2e'), colors.HexColor('#16213e')])

# Grid
('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#333355'))

# Padding
('TOPPADDING',    (0,0), (-1,-1), 6)
('BOTTOMPADDING', (0,0), (-1,-1), 6)
```
