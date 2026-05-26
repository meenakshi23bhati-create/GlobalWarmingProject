# Assets Folder

Yeh folder static files rakhta hai jo PDF mein directly use hote hain.

## Kya rakhein yahan?

```
assets/
├── charts/          ← export_charts.py se generate PNG files
│   ├── 01_temperature_rise.png
│   ├── 02_co2_levels.png
│   ├── 03_sea_level.png
│   ├── 04_ghg_sources.png
│   └── 05_arctic_ice.png
│
├── fonts/           ← Custom fonts (agar koi alag font chahiye)
│   └── (e.g. OpenSans-Regular.ttf)
│
└── icons/           ← Small PNG icons PDF mein lagne ke liye
    └── (e.g. earth_icon.png, warning_icon.png)
```

## Charts export karne ke liye:

```bash
python scripts/export_charts.py
# Charts save honge → assets/charts/ folder mein
```

## Custom font use karne ke liye (ReportLab mein):

```python
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(
    TTFont('OpenSans', 'assets/fonts/OpenSans-Regular.ttf')
)
# Phir style mein use karo:
# fontName='OpenSans'
```

## Note:
Abhi charts dynamically generate hote hain (memory se) — 
isliye yeh folder optional hai. Sirf tab use karo jab:
- Charts pehle se bani ho aur reuse karni ho
- Custom logos/icons daalni ho
- PDF mein koi image embed karni ho
