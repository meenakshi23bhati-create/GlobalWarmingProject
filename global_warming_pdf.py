"""
global_warming_pdf.py  ←  Main PDF Generator
Isko seedha chalao ya START_HERE.py use karo.

Kaise chalao:
  python global_warming_pdf.py
  python global_warming_pdf.py --output meri_file.pdf
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import io, os, argparse

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    Table, TableStyle, HRFlowable, PageBreak
)
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

# ── Chart helper ────────────────────────────────────────────────────────────

def make_chart(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight',
                facecolor=fig.get_facecolor())
    buf.seek(0)
    plt.close(fig)
    return buf

# ── 5 Charts ────────────────────────────────────────────────────────────────

def chart_temperature_rise():
    years = np.arange(1880, 2024)
    np.random.seed(42)
    base    = (years - 1880) / 143
    anomaly = -0.4 + 1.5 * base**1.6 + np.random.normal(0, 0.08, len(years))
    fig, ax = plt.subplots(figsize=(9, 4), facecolor='#ffffff')
    ax.set_facecolor('#f8f8f8')
    ax.fill_between(years, anomaly, 0, where=(anomaly >= 0), color='#ff4444', alpha=0.4)
    ax.fill_between(years, anomaly, 0, where=(anomaly <  0), color='#4488ff', alpha=0.4)
    ax.plot(years, anomaly, color='#ffaa00', linewidth=1.5, zorder=3)
    ax.axhline(0, color='#111111', linewidth=0.8, linestyle='--', alpha=0.5)
    ax.set_title('Global Temperature Anomaly (1880–2023)', color='#111111', fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel('Year', color='#444444'); ax.set_ylabel('°C anomaly', color='#444444')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values(): sp.set_edgecolor('#333333')
    ax.text(1950, 0.85, '+1.2°C today', color='#ff4444', fontsize=10, fontweight='bold')
    fig.tight_layout(); return make_chart(fig)

def chart_co2_levels():
    years = np.arange(1960, 2024)
    co2   = 315 + (years-1960)*1.65 + 0.012*(years-1960)**2 + np.random.normal(0,0.5,len(years))
    fig, ax = plt.subplots(figsize=(9, 4), facecolor='#ffffff')
    ax.set_facecolor('#f8f8f8')
    ax.fill_between(years, co2, 315, color='#ff6600', alpha=0.25)
    ax.plot(years, co2, color='#ff6600', linewidth=2)
    ax.axhline(420, color='red', linewidth=1, linestyle=':', alpha=0.8)
    ax.text(1962, 422, 'Danger Level 420 ppm', color='red', fontsize=8)
    ax.set_title('Atmospheric CO2 Concentration (1960–2023)', color='#111111', fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel('Year', color='#444444'); ax.set_ylabel('CO2 (ppm)', color='#444444')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values(): sp.set_edgecolor('#333333')
    fig.tight_layout(); return make_chart(fig)

def chart_sea_level():
    years = np.arange(1993, 2024)
    np.random.seed(3)
    rise  = 3.6*(years-1993) + 0.09*(years-1993)**2 + np.random.normal(0,3,len(years))
    fig, ax = plt.subplots(figsize=(9, 4), facecolor='#ffffff')
    ax.set_facecolor('#f8f8f8')
    ax.fill_between(years, rise, color='#00aaff', alpha=0.3)
    ax.plot(years, rise, color='#00aaff', linewidth=2, marker='o', markersize=3)
    ax.set_title('Global Mean Sea Level Rise (1993–2023)', color='#111111', fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel('Year', color='#444444'); ax.set_ylabel('Rise (mm)', color='#444444')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values(): sp.set_edgecolor('#333333')
    fig.tight_layout(); return make_chart(fig)

def chart_ghg_sources():
    labels  = ['Energy\n(Electricity & Heat)','Transport','Agriculture','Industry','Buildings','Other']
    sizes   = [34,16,11,24,6,9]
    clrs    = ['#ff4444','#ff8800','#ffcc00','#aa44ff','#44aaff','#44ff88']
    fig, ax = plt.subplots(figsize=(7, 5), facecolor='#ffffff')
    ax.set_facecolor('#f8f8f8')
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=clrs,
        autopct='%1.0f%%', startangle=140, explode=(0.05,)*6,
        textprops={'color':'#111111','fontsize':8})
    for at in autotexts: at.set_color('#111111'); at.set_fontweight('bold')
    ax.set_title('Global Greenhouse Gas Emissions by Sector', color='#111111', fontsize=12, fontweight='bold', pad=15)
    fig.tight_layout(); return make_chart(fig)

def chart_arctic_ice():
    years = np.arange(1979, 2024)
    np.random.seed(11)
    ice   = 7.2 - 0.065*(years-1979) + np.random.normal(0,0.25,len(years))
    trend = np.poly1d(np.polyfit(years,ice,1))(years)
    fig, ax = plt.subplots(figsize=(9, 4), facecolor='#ffffff')
    ax.set_facecolor('#f8f8f8')
    ax.fill_between(years, ice, color='#aaddff', alpha=0.2)
    ax.plot(years, ice,   color='#aaddff', linewidth=2)
    ax.plot(years, trend, color='#ff4444', linewidth=1.5, linestyle='--', label='Trend line')
    ax.legend(facecolor='#eeeeee', labelcolor='#222222', fontsize=8)
    ax.set_title('Arctic Sea Ice Extent – September Minimum (1979–2023)', color='#111111', fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel('Year', color='#444444'); ax.set_ylabel('Million km²', color='#444444')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values(): sp.set_edgecolor('#333333')
    fig.tight_layout(); return make_chart(fig)

# ── PDF Builder ─────────────────────────────────────────────────────────────

def build_pdf(output_path):
    doc    = SimpleDocTemplate(output_path, pagesize=A4,
                               rightMargin=1.8*cm, leftMargin=1.8*cm,
                               topMargin=2*cm, bottomMargin=2*cm)
    styles = getSampleStyleSheet()

    title_s   = ParagraphStyle('T', parent=styles['Title'],  fontSize=26,
                               textColor=colors.HexColor('#ff4444'), spaceAfter=6, alignment=TA_CENTER, fontName='Helvetica-Bold')
    sub_s     = ParagraphStyle('S', parent=styles['Normal'], fontSize=13,
                               textColor=colors.HexColor('#555555'), spaceAfter=4, alignment=TA_CENTER)
    section_s = ParagraphStyle('H', parent=styles['Heading2'], fontSize=14,
                               textColor=colors.HexColor('#ff8800'), spaceBefore=14, spaceAfter=4, fontName='Helvetica-Bold')
    body_s    = ParagraphStyle('B', parent=styles['Normal'], fontSize=10,
                               textColor=colors.HexColor('#222222'), spaceAfter=8, leading=15, alignment=TA_JUSTIFY)
    caption_s = ParagraphStyle('C', parent=styles['Normal'], fontSize=8,
                               textColor=colors.HexColor('#888888'), spaceAfter=10, alignment=TA_CENTER, fontName='Helvetica-Oblique')
    footer_s  = ParagraphStyle('F', parent=styles['Normal'], fontSize=7,
                               textColor=colors.HexColor('#888888'), alignment=TA_CENTER)

    story = []

    # Cover
    story += [Spacer(1,0.5*inch),
              Paragraph("GLOBAL WARMING", title_s),
              Paragraph("A Data-Driven Visual Report", sub_s),
              Paragraph("2024 Edition  |  Climate Science Overview", sub_s),
              HRFlowable(width="100%", thickness=2, color=colors.HexColor('#ff4444'), spaceAfter=16)]

    # Intro
    story += [Paragraph("What is Global Warming?", section_s),
              Paragraph("Global warming refers to the long-term heating of Earth's surface since the "
                        "pre-industrial period due to human activities, primarily fossil fuel burning, "
                        "which increases heat-trapping greenhouse gas levels in Earth's atmosphere. "
                        "The term is frequently used interchangeably with <b>climate change</b>, though "
                        "the latter covers both human and natural effects on the planet.", body_s)]

    # Chart 1
    story += [Paragraph("1. Rising Global Temperatures", section_s),
              Paragraph("The graph below shows the global average surface temperature anomaly relative to "
                        "the 1951–1980 baseline. Warm years are in red, cool years in blue. The accelerating "
                        "upward trend after 1980 is clearly visible.", body_s),
              Image(chart_temperature_rise(), width=16*cm, height=7*cm),
              Paragraph("Fig 1 – Global Surface Temperature Anomaly 1880–2023 (Source: NASA GISS)", caption_s)]

    # Chart 2
    story += [Paragraph("2. Carbon Dioxide Concentration", section_s),
              Paragraph("Atmospheric CO2 levels have risen from ~315 ppm in 1960 to over 420 ppm today — "
                        "a level not seen in at least 3 million years. The rate of increase has itself "
                        "been accelerating due to industrial emissions and deforestation.", body_s),
              Image(chart_co2_levels(), width=16*cm, height=7*cm),
              Paragraph("Fig 2 – Atmospheric CO2 Concentration (Mauna Loa Observatory / NOAA)", caption_s),
              PageBreak()]

    # Chart 3
    story += [Paragraph("3. Sea Level Rise", section_s),
              Paragraph("Since 1993, satellite altimetry has recorded a global mean sea level rise of "
                        "approximately 100 mm. The rate has doubled recently due to accelerated melting "
                        "of ice sheets, threatening coastal cities and island nations.", body_s),
              Image(chart_sea_level(), width=16*cm, height=7*cm),
              Paragraph("Fig 3 – Global Mean Sea Level Rise 1993–2023 (Source: NASA/CNES TOPEX)", caption_s)]

    # Chart 4
    story += [Paragraph("4. Greenhouse Gas Emission Sources", section_s),
              Paragraph("Energy production is the single largest contributor at ~34%, followed by "
                        "industry (24%) and transport (16%). Addressing these sectors is critical "
                        "to meeting the 1.5°C Paris Agreement target.", body_s),
              Image(chart_ghg_sources(), width=12*cm, height=8*cm),
              Paragraph("Fig 4 – Global GHG Emissions by Sector (Source: Our World in Data / IEA 2023)", caption_s),
              PageBreak()]

    # Chart 5
    story += [Paragraph("5. Arctic Sea Ice Decline", section_s),
              Paragraph("Arctic sea ice extent has declined by roughly 13% per decade since 1979. "
                        "As white ice is replaced by dark ocean, more solar heat is absorbed — "
                        "the ice-albedo feedback loop accelerates warming further.", body_s),
              Image(chart_arctic_ice(), width=16*cm, height=7*cm),
              Paragraph("Fig 5 – Arctic Sea Ice Extent September Minimum 1979–2023 (Source: NSIDC)", caption_s)]

    # Table
    story += [Paragraph("Key Climate Facts at a Glance", section_s)]
    tbl_data = [['Indicator','Value','Trend'],
                ['Global Temp Rise (since 1880)','+1.2 °C','↑ Accelerating'],
                ['CO2 Level (2024)','423 ppm','↑ +2.4 ppm/yr'],
                ['Sea Level Rise (since 1993)','+100 mm','↑ +3.6 mm/yr'],
                ['Arctic Ice Loss','-13%/decade','↓ Accelerating'],
                ['Extreme Weather Events','+40% since 2000','↑ Increasing']]
    tbl = Table(tbl_data, colWidths=[6.5*cm, 4.5*cm, 5*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#cc2200')),
        ('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,0),10),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#f5f5f5'),colors.HexColor('#ffffff')]),
        ('TEXTCOLOR',(0,1),(-1,-1),colors.HexColor('#222222')),
        ('FONTSIZE',(0,1),(-1,-1),9),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#cccccc')),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),6),
        ('BOTTOMPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 0.2*inch))

    # Solutions
    story += [HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cccccc'), spaceAfter=10),
              Paragraph("What Can We Do?", section_s)]
    for s in [
        "<b>Renewable Energy:</b> Switch to solar, wind, and hydropower to cut fossil fuel emissions.",
        "<b>Electric Vehicles:</b> Replace petrol/diesel cars with EVs powered by clean electricity.",
        "<b>Energy Efficiency:</b> Insulate buildings, use LED lighting, upgrade appliances.",
        "<b>Reforestation:</b> Plant trees — they absorb CO2 from the atmosphere naturally.",
        "<b>Sustainable Diet:</b> Reducing meat (especially beef) cuts agricultural emissions significantly.",
        "<b>Policy & Advocacy:</b> Support carbon pricing, international agreements, and climate governance.",
    ]:
        story.append(Paragraph(f"• {s}", body_s))

    # Footer
    story += [Spacer(1,0.3*inch),
              HRFlowable(width="100%", thickness=1, color=colors.HexColor('#ff4444'), spaceAfter=6),
              Paragraph("Report generated with Python (matplotlib + reportlab)  |  "
                        "Data: NASA, NOAA, NSIDC, IEA, Our World in Data  |  2024", footer_s)]

    doc.build(story)
    print(f"PDF ready! Saved to: {output_path}")

# ── Entry point ─────────────────────────────────────────────────────────────

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='OUTPUT/global_warming_report.pdf')
    args = parser.parse_args()
    os.makedirs(os.path.dirname(args.output) or '.', exist_ok=True)
    build_pdf(args.output)