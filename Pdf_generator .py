"""
Universal AI PDF Generator — Groq Version (FREE & FAST)
========================================================
Koi bhi topic → Groq AI content → Score (10 mein se) → Auto-retry agar < 7 → PDF ready

Usage:
    python "Pdf_generator .py"
    python "Pdf_generator .py" --topic "Black Holes"
    python "Pdf_generator .py" --topic "Mughal Empire" --pass-score 8

Free API: https://console.groq.com → API Keys → Create API Key
"""

import os, sys, json, io, re, argparse, warnings
from datetime import datetime
warnings.filterwarnings("ignore")

from groq import Groq

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    Table, TableStyle, PageBreak, HRFlowable
)

# ─────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────
MAX_ATTEMPTS = 3
PASS_SCORE   = 7
MODEL        = "llama-3.3-70b-versatile"   # Free & powerful
OUTPUT_DIR   = "OUTPUT"

# Dark theme colors
BG_DARK      = "#0d1117"
BG_CARD      = "#1a1a2e"
BG_CARD2     = "#16213e"
COLOR_RED    = "#D85A30"
COLOR_GREEN  = "#1D9E75"
COLOR_YELLOW = "#EF9F27"
COLOR_BLUE   = "#378ADD"
COLOR_GRAY   = "#888780"
WHITE        = "#ffffff"
LIGHT_GRAY   = "#aaaaaa"


# ─────────────────────────────────────────
# TERMINAL HELPERS
# ─────────────────────────────────────────
def hr(char="━", width=56):
    print(char * width)

def print_header(text):
    print(); hr(); print(f"  {text}"); hr()

def print_score_box(attempt, score, feedback, status):
    print(); hr()
    icon = "✓" if status == "PASS" else "✗"
    print(f"  Attempt {attempt}  —  Score: {score}/10  {icon} {status}")
    print()
    print(f"  Feedback: {feedback[:120]}{'...' if len(feedback) > 120 else ''}")
    hr()


# ─────────────────────────────────────────
# GROQ CLIENT SETUP
# ─────────────────────────────────────────
def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print()
        print("  ERROR: GROQ_API_KEY set nahi hai!")
        print()
        print("  Step 1: https://console.groq.com par jao")
        print("  Step 2: 'API Keys' → 'Create API Key' → copy karo")
        print("  Step 3: PowerShell mein chalao:")
        print('          $env:GROQ_API_KEY="gsk_xxxxxxxxxxxx"')
        print()
        sys.exit(1)
    return Groq(api_key=api_key)


def ask(client, prompt, system="You are a helpful expert assistant."):
    """Groq se response lo."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": prompt}
        ],
        temperature=0.7,
        max_tokens=4000,
    )
    return response.choices[0].message.content


# ─────────────────────────────────────────
# STEP 1: CONTENT GENERATION
# ─────────────────────────────────────────
def generate_content(client, topic, previous_feedback="", attempt=1):
    prompt = f"""You are an expert content writer creating a professional PDF report.

Topic: "{topic}"

Write a comprehensive report with these exact sections:

## Introduction
(2-3 paragraphs — overview and importance)

## Background & History
(Historical context, origin, development)

## Key Concepts
(3-4 main ideas, clearly explained)

## Important Facts & Data
(Specific numbers, statistics, notable data points)

## Real-World Applications
(How this topic affects real life, with examples)

## Current Status & Recent Developments
(What is happening now)

## Conclusion
(Summary and future outlook)

Requirements:
- Minimum 1200 words
- Clear, engaging language
- Specific facts, dates, numbers where relevant
- Professional report style"""

    if previous_feedback and attempt > 1:
        prompt += f"""

IMPORTANT — Address this feedback from previous attempt:
{previous_feedback}

Significantly improve the content. Address every point."""

    return ask(client, prompt,
               system="You are an expert content writer. Write detailed, factual, well-structured reports.")


# ─────────────────────────────────────────
# STEP 2: SCORING
# ─────────────────────────────────────────
def score_content(client, topic, content):
    prompt = f"""You are a strict quality evaluator for PDF reports.

Topic: "{topic}"

Content to evaluate:
{content}

Score on these criteria (2 points each):
1. Accuracy & factual correctness
2. Depth & comprehensiveness
3. Clarity & writing quality
4. Structure & organization
5. Specific facts, data, examples

Return ONLY valid JSON — no markdown, no backticks, no extra text:
{{"score": <integer 1-10>, "feedback": "<2-3 sentence assessment>", "strengths": ["<s1>", "<s2>"], "improvements": ["<i1>", "<i2>", "<i3>"]}}"""

    raw = ask(client, prompt,
              system="You are a strict content evaluator. Return ONLY valid JSON. No markdown, no backticks, no extra text.").strip()

    raw = re.sub(r'^```json\s*', '', raw)
    raw = re.sub(r'^```\s*',     '', raw)
    raw = re.sub(r'\s*```$',     '', raw)
    raw = raw.strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        sm = re.search(r'"score"\s*:\s*(\d+)', raw)
        fm = re.search(r'"feedback"\s*:\s*"([^"]+)"', raw)
        return {
            "score":        int(sm.group(1)) if sm else 5,
            "feedback":     fm.group(1) if fm else "Could not parse feedback.",
            "strengths":    ["Content generated"],
            "improvements": ["Manual review recommended"]
        }



# ─────────────────────────────────────────
# STEP 3: CHART DATA GENERATION
# ─────────────────────────────────────────
def generate_chart_data(client, topic):
    """AI se topic ke liye chart data generate karo."""
    prompt = f"""You are a data analyst. Generate chart data for a PDF report on "{topic}".

Return ONLY valid JSON — no markdown, no backticks, no extra text:
{{
  "bar_chart": {{
    "title": "<relevant bar chart title for {topic}>",
    "labels": ["<item1>", "<item2>", "<item3>", "<item4>", "<item5>"],
    "values": [<num1>, <num2>, <num3>, <num4>, <num5>],
    "unit": "<unit like %, km, years, etc>"
  }},
  "pie_chart": {{
    "title": "<relevant pie chart title for {topic}>",
    "labels": ["<category1>", "<category2>", "<category3>", "<category4>", "<category5>"],
    "values": [<pct1>, <pct2>, <pct3>, <pct4>, <pct5>]
  }},
  "timeline": {{
    "title": "<relevant timeline title for {topic}>",
    "events": [
      {{"year": "<year1>", "event": "<short event description>"}},
      {{"year": "<year2>", "event": "<short event description>"}},
      {{"year": "<year3>", "event": "<short event description>"}},
      {{"year": "<year4>", "event": "<short event description>"}},
      {{"year": "<year5>", "event": "<short event description>"}}
    ]
  }}
}}

Rules:
- Bar chart values must be real numbers (not strings)
- Pie chart values must sum to 100
- Timeline events must be chronological
- All data must be factually accurate for the topic"""

    raw = ask(client, prompt,
              system="You are a data analyst. Return ONLY valid JSON. No markdown, no backticks.").strip()
    raw = re.sub(r'^```json\s*', '', raw)
    raw = re.sub(r'^```\s*',     '', raw)
    raw = re.sub(r'\s*```$',     '', raw)
    raw = raw.strip()

    try:
        return json.loads(raw)
    except Exception:
        # Fallback generic data
        return {
            "bar_chart": {
                "title": f"Key Aspects of {topic}",
                "labels": ["Aspect 1", "Aspect 2", "Aspect 3", "Aspect 4", "Aspect 5"],
                "values": [85, 70, 60, 45, 30],
                "unit": "%"
            },
            "pie_chart": {
                "title": f"Components of {topic}",
                "labels": ["Component A", "Component B", "Component C", "Component D", "Component E"],
                "values": [30, 25, 20, 15, 10]
            },
            "timeline": {
                "title": f"Timeline of {topic}",
                "events": [
                    {"year": "1900s", "event": "Early developments"},
                    {"year": "1950s", "event": "Major breakthroughs"},
                    {"year": "1980s", "event": "Modern advances"},
                    {"year": "2000s", "event": "Digital era changes"},
                    {"year": "2020s", "event": "Current state"}
                ]
            }
        }


# ─────────────────────────────────────────
# CHART MAKERS
# ─────────────────────────────────────────
def make_bar_chart(data):
    """Bar chart banana."""
    fig, ax = plt.subplots(figsize=(9, 4), facecolor=BG_DARK)
    ax.set_facecolor(BG_DARK)

    labels = data["labels"]
    values = data["values"]
    bar_colors = [COLOR_BLUE, COLOR_GREEN, COLOR_YELLOW, COLOR_RED, "#9B59B6"][:len(labels)]

    bars = ax.barh(labels, values, color=bar_colors, zorder=3, height=0.5)
    for bar, val in zip(bars, values):
        ax.text(bar.get_width() + max(values)*0.01, bar.get_y() + bar.get_height()/2,
                f'{val} {data.get("unit","")}', va='center',
                color=WHITE, fontsize=10)

    ax.set_facecolor(BG_DARK)
    ax.set_title(data["title"], color=WHITE, fontsize=12, fontweight='bold', pad=10)
    ax.tick_params(colors=LIGHT_GRAY, labelsize=9)
    ax.set_xlim(0, max(values) * 1.25)
    for spine in ax.spines.values():
        spine.set_edgecolor("#333333")
    ax.grid(axis='x', color='#333333', linestyle='--', alpha=0.4, zorder=1)

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
    buf.seek(0)
    plt.close(fig)
    return buf


def make_pie_chart(data):
    """Pie chart banana."""
    fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG_DARK)
    ax.set_facecolor(BG_DARK)

    pie_colors = [COLOR_BLUE, COLOR_GREEN, COLOR_YELLOW, COLOR_RED, "#9B59B6"]
    wedges, texts, autotexts = ax.pie(
        data["values"], labels=None,
        colors=pie_colors[:len(data["values"])],
        autopct='%1.1f%%', startangle=90,
        pctdistance=0.75,
        wedgeprops={"edgecolor": BG_DARK, "linewidth": 2}
    )
    for at in autotexts:
        at.set_color(WHITE)
        at.set_fontsize(9)

    ax.legend(data["labels"], loc="center left", bbox_to_anchor=(1, 0.5),
              facecolor=BG_CARD, labelcolor=LIGHT_GRAY,
              edgecolor="#333333", fontsize=9)
    ax.set_title(data["title"], color=WHITE, fontsize=12, fontweight='bold', pad=10)

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
    buf.seek(0)
    plt.close(fig)
    return buf


def make_timeline_chart(data):
    """Timeline chart banana."""
    events = data["events"]
    n = len(events)

    fig, ax = plt.subplots(figsize=(9, 3.5), facecolor=BG_DARK)
    ax.set_facecolor(BG_DARK)
    ax.axis('off')

    # Horizontal line
    ax.axhline(y=0.5, xmin=0.05, xmax=0.95,
               color=COLOR_BLUE, linewidth=2, zorder=1)

    for i, ev in enumerate(events):
        x = 0.05 + (i / (n - 1)) * 0.9 if n > 1 else 0.5

        # Dot
        ax.plot(x, 0.5, 'o', color=COLOR_YELLOW,
                markersize=12, zorder=3)

        # Year (above)
        ax.text(x, 0.72, ev["year"], ha='center', va='bottom',
                color=COLOR_YELLOW, fontsize=9, fontweight='bold',
                transform=ax.transAxes)

        # Event text (below) — wrap long text
        words = ev["event"].split()
        line1 = ' '.join(words[:4])
        line2 = ' '.join(words[4:]) if len(words) > 4 else ''
        event_text = f"{line1}\n{line2}" if line2 else line1
        ax.text(x, 0.28, event_text, ha='center', va='top',
                color=LIGHT_GRAY, fontsize=7.5,
                transform=ax.transAxes)

    ax.set_title(data["title"], color=WHITE, fontsize=12,
                 fontweight='bold', pad=8)

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
    buf.seek(0)
    plt.close(fig)
    return buf


def make_score_chart(attempts_log):
    fig, ax = plt.subplots(figsize=(9, 3.5), facecolor=BG_DARK)
    ax.set_facecolor(BG_DARK)

    attempts   = [a["attempt"] for a in attempts_log]
    scores     = [a["score"]   for a in attempts_log]
    bar_colors = [COLOR_GREEN if s >= PASS_SCORE else COLOR_RED for s in scores]

    bars = ax.bar(attempts, scores, color=bar_colors, width=0.5, zorder=3)
    for bar, score in zip(bars, scores):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.15,
                f"{score}/10", ha='center', va='bottom',
                color=WHITE, fontsize=13, fontweight='bold')

    ax.axhline(y=PASS_SCORE, color=COLOR_YELLOW, linestyle='--', linewidth=1.5, zorder=2)
    ax.text(len(attempts) + 0.3, PASS_SCORE, f'Pass ({PASS_SCORE})',
            va='center', color=COLOR_YELLOW, fontsize=10)

    ax.set_xlim(0.3, len(attempts) + 0.9)
    ax.set_ylim(0, 11)
    ax.set_xticks(attempts)
    ax.set_xticklabels([f"Attempt {a}" for a in attempts], color=LIGHT_GRAY, fontsize=11)
    ax.set_yticks(range(0, 11, 2))
    ax.set_yticklabels(range(0, 11, 2), color=LIGHT_GRAY)
    ax.set_ylabel("Score", color=LIGHT_GRAY, fontsize=11)
    ax.set_title("Quality Score per Attempt", color=WHITE,
                 fontsize=13, fontweight='bold', pad=12)

    for spine in ax.spines.values():
        spine.set_edgecolor("#333333")
    ax.tick_params(colors=LIGHT_GRAY)
    ax.grid(axis='y', color='#333333', linestyle='-', alpha=0.5, zorder=1)
    ax.legend(handles=[
        mpatches.Patch(facecolor=COLOR_GREEN, label='Pass (>=7)'),
        mpatches.Patch(facecolor=COLOR_RED,   label='Fail (<7)'),
    ], loc='upper left', facecolor=BG_CARD, labelcolor=LIGHT_GRAY,
       edgecolor='#333333', fontsize=10)

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
    buf.seek(0)
    plt.close(fig)
    return buf


# ─────────────────────────────────────────
# PDF STYLES
# ─────────────────────────────────────────
def get_styles():
    return {
        "title":        ParagraphStyle("T",  fontSize=24,
                                       textColor=colors.HexColor(COLOR_RED),
                                       alignment=TA_CENTER,
                                       fontName="Helvetica-Bold",
                                       spaceAfter=14),
        "section":      ParagraphStyle("S",  fontSize=16,
                                       textColor=colors.HexColor(COLOR_BLUE),
                                       fontName="Helvetica-Bold",
                                       spaceBefore=20, spaceAfter=15),
        "body":         ParagraphStyle("B",  fontSize=15,
                                       textColor=colors.HexColor(LIGHT_GRAY),
                                       fontName="Helvetica", leading=16,
                                       alignment=TA_LEFT, spaceAfter=5,
                                       wordWrap='CJK'),
        "score_pass":   ParagraphStyle("SP", fontSize=22,
                                       textColor=colors.HexColor(COLOR_GREEN),
                                       fontName="Helvetica-Bold",
                                       alignment=TA_CENTER, spaceAfter=2),
        "score_fail":   ParagraphStyle("SF", fontSize=22,
                                       textColor=colors.HexColor(COLOR_RED),
                                       fontName="Helvetica-Bold",
                                       alignment=TA_CENTER, spaceAfter=2),
        "meta":         ParagraphStyle("M",  fontSize=9,
                                       textColor=colors.HexColor(COLOR_GRAY),
                                       fontName="Helvetica",
                                       alignment=TA_CENTER, spaceAfter=2),
        "caption":      ParagraphStyle("C",  fontSize=10,
                                       textColor=colors.HexColor(COLOR_GRAY),
                                       fontName="Helvetica-Oblique",
                                       alignment=TA_CENTER, spaceAfter=8),
        "bullet":       ParagraphStyle("BU", fontSize=11,
                                       textColor=colors.HexColor(LIGHT_GRAY),
                                       fontName="Helvetica", leading=16,
                                       leftIndent=16, spaceAfter=4),
        "small_green":  ParagraphStyle("G",  fontSize=11,
                                       textColor=colors.HexColor(COLOR_GREEN),
                                       fontName="Helvetica-Bold", spaceAfter=4),
        "small_yellow": ParagraphStyle("Y",  fontSize=11,
                                       textColor=colors.HexColor(COLOR_YELLOW),
                                       fontName="Helvetica-Bold", spaceAfter=4),
    }


def parse_sections(content):
    sections, current_heading, current_paras = [], None, []
    for line in content.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("## "):
            if current_heading:
                sections.append((current_heading, " ".join(current_paras)))
            current_heading, current_paras = line[3:].strip(), []
        elif not line.startswith("# "):
            current_paras.append(line)
    if current_heading:
        sections.append((current_heading, " ".join(current_paras)))
    return sections or [("Report", content.replace("\n", " "))]


# ─────────────────────────────────────────
# BUILD PDF
# ─────────────────────────────────────────
def build_pdf(topic, content, final_score, final_result, attempts_log, chart_data, output_path):
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    doc = SimpleDocTemplate(output_path, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1*cm, bottomMargin=1.5*cm)

    def draw_bg(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(colors.HexColor(BG_DARK))
        canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        canvas.restoreState()

    def draw_bg_later(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(colors.HexColor(BG_DARK))
        canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        # Quality Analysis page ka top content seedha shuru ho
        canvas.restoreState()

    S = get_styles()
    story = []

    # ── HEADER ──────────────────────────────
    story.append(Paragraph(topic.upper(), S["title"]))
    story.append(Paragraph(
        f"AI-Generated Report  |  {datetime.now().strftime('%d %B %Y')}",
        S["meta"]))
    story.append(Paragraph(
        f"Total Attempts: {len(attempts_log)}  |  Model: {MODEL}  (FREE)",
        S["meta"]))
    story.append(Spacer(1, 0.15*cm))
    score_style = S["score_pass"] if final_score >= PASS_SCORE else S["score_fail"]
    badge = "PASS ✓" if final_score >= PASS_SCORE else "FAIL ✗"
    story.append(Paragraph(f"Quality Score: {final_score}/10  {badge}", score_style))
    story.append(Spacer(1, 0.3*cm))
    story.append(HRFlowable(width="100%", thickness=1,
                             color=colors.HexColor("#333355"), spaceAfter=4))

    # ── CONTENT SECTIONS ────────────────────
    sections = parse_sections(content)

    def add_section(h, p):
        story.append(Paragraph(h, S["section"]))
        lines = [l.strip() for l in p.splitlines() if l.strip()]
        if not lines:
            lines = [p.strip()]
        all_sentences = []
        for line in lines:
            parts = re.split(r'(?<=[.!?])\s+', line)
            all_sentences.extend([s.strip() for s in parts if s.strip()])
        for i in range(0, len(all_sentences), 3):
            chunk = ' '.join(all_sentences[i:i+3])
            if chunk:
                story.append(Paragraph(chunk, S["body"]))
        story.append(Spacer(1, 0.15*cm))

    for h, p in sections:
        add_section(h, p)

    # ── CHARTS PAGE ─────────────────────────
    story.append(PageBreak())
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph("Visual Data & Charts", S["section"]))
    story.append(HRFlowable(width="100%", thickness=1,
                             color=colors.HexColor(COLOR_BLUE), spaceAfter=8))
    story.append(Spacer(1, 0.2*cm))

    # Bar Chart
    story.append(Paragraph(chart_data["bar_chart"]["title"], S["caption"]))
    story.append(Image(make_bar_chart(chart_data["bar_chart"]), width=16*cm, height=6.5*cm))
    story.append(Spacer(1, 0.4*cm))

    # Pie Chart + Timeline side by side
    story.append(Paragraph(chart_data["pie_chart"]["title"], S["caption"]))
    story.append(Image(make_pie_chart(chart_data["pie_chart"]), width=16*cm, height=6*cm))
    story.append(Spacer(1, 0.4*cm))

    # Timeline
    story.append(Paragraph(chart_data["timeline"]["title"], S["caption"]))
    story.append(Image(make_timeline_chart(chart_data["timeline"]), width=16*cm, height=5.5*cm))
    story.append(Spacer(1, 0.2*cm))

    # ── QUALITY ANALYSIS PAGE ───────────────
    story.append(PageBreak())
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph("Quality Analysis", S["section"]))
    story.append(Spacer(1, 0.3*cm))
    story.append(Image(make_score_chart(attempts_log), width=16*cm, height=6*cm))
    story.append(Paragraph("Score progression across all attempts", S["caption"]))
    story.append(Spacer(1, 0.5*cm))

    table_data = [["Attempt", "Score", "Status", "Feedback"]]
    for a in attempts_log:
        st = "PASS" if a["score"] >= PASS_SCORE else "FAIL"
        fb = a["feedback"][:60] + ("..." if len(a["feedback"]) > 60 else "")
        table_data.append([str(a["attempt"]), f"{a['score']}/10", st, fb])

    tbl = Table(table_data, colWidths=[2*cm, 2.5*cm, 3*cm, 9.5*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  colors.HexColor("#cc2200")),
        ("TEXTCOLOR",      (0,0), (-1,0),  colors.white),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 9),
        ("ROWBACKGROUNDS", (0,1), (-1,-1),
            [colors.HexColor(BG_CARD), colors.HexColor(BG_CARD2)]),
        ("TEXTCOLOR",      (0,1), (-1,-1), colors.HexColor(LIGHT_GRAY)),
        ("ALIGN",          (0,0), (-1,-1), "LEFT"),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
        ("ROWHEIGHT",      (0,0), (-1,-1), 20),
        ("GRID",           (0,0), (-1,-1), 0.5, colors.HexColor("#333355")),
        ("LEFTPADDING",    (0,0), (-1,-1), 8),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 0.6*cm))

    story.append(Paragraph("LLM Evaluation — Final Attempt", S["section"]))
    story.append(Spacer(1, 0.2*cm))
    if final_result.get("strengths"):
        story.append(Paragraph("Strengths:", S["small_green"]))
        for s in final_result["strengths"]:
            story.append(Paragraph(f"  {s}", S["bullet"]))
    story.append(Spacer(1, 0.2*cm))
    if final_result.get("improvements"):
        story.append(Paragraph("Areas for Improvement:", S["small_yellow"]))
        for i in final_result["improvements"]:
            story.append(Paragraph(f"  {i}", S["bullet"]))

    story.append(Spacer(1, 0.6*cm))
    story.append(HRFlowable(width="100%", thickness=0.5,
                             color=colors.HexColor("#333355"), spaceAfter=8))
    story.append(Paragraph(
        "Generated using Groq API (LLaMA 3.3 70B)  |  Educational purposes only  |  Verify facts from authoritative sources",
        S["meta"]))

    doc.build(story, onFirstPage=draw_bg, onLaterPages=draw_bg_later)


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Universal AI PDF Generator — Groq Free")
    parser.add_argument("--topic",        type=str, default="")
    parser.add_argument("--pass-score",   type=int, default=PASS_SCORE)
    parser.add_argument("--max-attempts", type=int, default=MAX_ATTEMPTS)
    args = parser.parse_args()

    client       = get_client()
    pass_score   = args.pass_score
    max_attempts = args.max_attempts

    topic = args.topic.strip()
    if not topic:
        print(); hr()
        print("  Universal AI PDF Generator  (Groq — FREE & FAST!)")
        hr()
        topic = input("\n  Koi bhi topic likho (e.g. 'Black Holes'): ").strip()
        if not topic:
            print("  Topic khaali nahi hona chahiye!")
            sys.exit(1)

    print_header(f"Topic: {topic}")
    print(f"  Pass Score  : {pass_score}/10")
    print(f"  Max Attempts: {max_attempts}")
    print(f"  Model       : {MODEL}  (FREE)")
    hr()

    attempts_log  = []
    final_content = ""
    final_score   = 0
    final_result  = {}
    prev_feedback = ""

    for attempt in range(1, max_attempts + 1):
        print(f"\n  [{attempt}/{max_attempts}] Content generate ho raha hai...")
        content = generate_content(client, topic, prev_feedback, attempt)

        print(f"  [{attempt}/{max_attempts}] Scoring ho rahi hai...")
        result   = score_content(client, topic, content)
        score    = result.get("score", 0)
        feedback = result.get("feedback", "")

        attempts_log.append({"attempt": attempt, "score": score, "feedback": feedback})
        status = "PASS" if score >= pass_score else "FAIL"
        print_score_box(attempt, score, feedback, status)

        final_content = content
        final_score   = score
        final_result  = result

        if score >= pass_score:
            print(f"\n  Score {score}/10 — Pass! PDF ban rahi hai...")
            break
        else:
            prev_feedback = (
                f"{feedback}\nImprovements needed:\n" +
                "\n".join(f"- {i}" for i in result.get("improvements", []))
            )
            if attempt < max_attempts:
                print(f"\n  Score {score}/10 — {pass_score} se kam. Improving...")
            else:
                print(f"\n  {max_attempts} attempts complete. Best content use ho raha hai...")

    # Chart data generate karo
    print(f"\n  Charts ke liye data generate ho raha hai...")
    chart_data = generate_chart_data(client, topic)

    safe_topic = re.sub(r'[^\w\s-]', '', topic).strip().replace(' ', '_')
    out_path   = os.path.join(OUTPUT_DIR, f"{safe_topic}_report.pdf")

    print(f"\n  PDF build ho rahi hai...")
    build_pdf(topic, final_content, final_score, final_result, attempts_log, chart_data, out_path)

    print()
    hr("═")
    print(f"  PDF READY   : {out_path}")
    print(f"  Final Score : {final_score}/10")
    print(f"  Attempts    : {len(attempts_log)}")
    hr("═")
    print()


if __name__ == "__main__":
    main()


# """
# Universal AI PDF Generator — Groq Version (FREE & FAST)
# ========================================================
# Koi bhi topic → Groq AI content → Score (10 mein se) → Auto-retry agar < 7 → PDF ready

# Usage:
#     python "Pdf_generator .py"
#     python "Pdf_generator .py" --topic "Black Holes"
#     python "Pdf_generator .py" --topic "Mughal Empire" --pass-score 8

# Free API: https://console.groq.com → API Keys → Create API Key
# """

# import os, sys, json, io, re, argparse, warnings
# from datetime import datetime
# warnings.filterwarnings("ignore")

# from groq import Groq

# import matplotlib
# matplotlib.use('Agg')
# import matplotlib.pyplot as plt
# import matplotlib.patches as mpatches

# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.lib.units import cm
# from reportlab.lib.styles import ParagraphStyle
# from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
# from reportlab.platypus import (
#     SimpleDocTemplate, Paragraph, Spacer, Image,
#     Table, TableStyle, PageBreak, HRFlowable
# )

# # ─────────────────────────────────────────
# # CONFIG
# # ─────────────────────────────────────────
# MAX_ATTEMPTS = 3
# PASS_SCORE   = 7
# MODEL        = "llama-3.3-70b-versatile"   # Free & powerful
# OUTPUT_DIR   = "OUTPUT"

# # Dark theme colors
# BG_DARK      = "#0d1117"
# BG_CARD      = "#1a1a2e"
# BG_CARD2     = "#16213e"
# COLOR_RED    = "#D85A30"
# COLOR_GREEN  = "#1D9E75"
# COLOR_YELLOW = "#EF9F27"
# COLOR_BLUE   = "#378ADD"
# COLOR_GRAY   = "#888780"
# WHITE        = "#ffffff"
# LIGHT_GRAY   = "#aaaaaa"


# # ─────────────────────────────────────────
# # TERMINAL HELPERS
# # ─────────────────────────────────────────
# def hr(char="━", width=56):
#     print(char * width)

# def print_header(text):
#     print(); hr(); print(f"  {text}"); hr()

# def print_score_box(attempt, score, feedback, status):
#     print(); hr()
#     icon = "✓" if status == "PASS" else "✗"
#     print(f"  Attempt {attempt}  —  Score: {score}/10  {icon} {status}")
#     print()
#     print(f"  Feedback: {feedback[:120]}{'...' if len(feedback) > 120 else ''}")
#     hr()


# # ─────────────────────────────────────────
# # GROQ CLIENT SETUP
# # ─────────────────────────────────────────
# def get_client():
#     api_key = os.environ.get("GROQ_API_KEY")
#     if not api_key:
#         print()
#         print("  ERROR: GROQ_API_KEY set nahi hai!")
#         print()
#         print("  Step 1: https://console.groq.com par jao")
#         print("  Step 2: 'API Keys' → 'Create API Key' → copy karo")
#         print("  Step 3: PowerShell mein chalao:")
#         print('          $env:GROQ_API_KEY="gsk_xxxxxxxxxxxx"')
#         print()
#         sys.exit(1)
#     return Groq(api_key=api_key)


# def ask(client, prompt, system="You are a helpful expert assistant."):
#     """Groq se response lo."""
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": system},
#             {"role": "user",   "content": prompt}
#         ],
#         temperature=0.7,
#         max_tokens=2048,
#     )
#     return response.choices[0].message.content


# # ─────────────────────────────────────────
# # STEP 1: CONTENT GENERATION
# # ─────────────────────────────────────────
# def generate_content(client, topic, previous_feedback="", attempt=1):
#     prompt = f"""You are an expert content writer creating a professional PDF report.

# Topic: "{topic}"

# Write a comprehensive report with these exact sections:

# ## Introduction
# (2-3 paragraphs — overview and importance)

# ## Background & History
# (Historical context, origin, development)

# ## Key Concepts
# (3-4 main ideas, clearly explained)

# ## Important Facts & Data
# (Specific numbers, statistics, notable data points)

# ## Real-World Applications
# (How this topic affects real life, with examples)

# ## Current Status & Recent Developments
# (What is happening now)

# ## Conclusion
# (Summary and future outlook)

# Requirements:
# - Minimum 600 words
# - Clear, engaging language
# - Specific facts, dates, numbers where relevant
# - Professional report style"""

#     if previous_feedback and attempt > 1:
#         prompt += f"""

# IMPORTANT — Address this feedback from previous attempt:
# {previous_feedback}

# Significantly improve the content. Address every point."""

#     return ask(client, prompt,
#                system="You are an expert content writer. Write detailed, factual, well-structured reports.")


# # ─────────────────────────────────────────
# # STEP 2: SCORING
# # ─────────────────────────────────────────
# def score_content(client, topic, content):
#     prompt = f"""You are a strict quality evaluator for PDF reports.

# Topic: "{topic}"

# Content to evaluate:
# {content}

# Score on these criteria (2 points each):
# 1. Accuracy & factual correctness
# 2. Depth & comprehensiveness
# 3. Clarity & writing quality
# 4. Structure & organization
# 5. Specific facts, data, examples

# Return ONLY valid JSON — no markdown, no backticks, no extra text:
# {{"score": <integer 1-10>, "feedback": "<2-3 sentence assessment>", "strengths": ["<s1>", "<s2>"], "improvements": ["<i1>", "<i2>", "<i3>"]}}"""

#     raw = ask(client, prompt,
#               system="You are a strict content evaluator. Return ONLY valid JSON. No markdown, no backticks, no extra text.").strip()

#     raw = re.sub(r'^```json\s*', '', raw)
#     raw = re.sub(r'^```\s*',     '', raw)
#     raw = re.sub(r'\s*```$',     '', raw)
#     raw = raw.strip()

#     try:
#         return json.loads(raw)
#     except json.JSONDecodeError:
#         sm = re.search(r'"score"\s*:\s*(\d+)', raw)
#         fm = re.search(r'"feedback"\s*:\s*"([^"]+)"', raw)
#         return {
#             "score":        int(sm.group(1)) if sm else 5,
#             "feedback":     fm.group(1) if fm else "Could not parse feedback.",
#             "strengths":    ["Content generated"],
#             "improvements": ["Manual review recommended"]
#         }


# # ─────────────────────────────────────────
# # SCORE CHART (matplotlib)
# # ─────────────────────────────────────────
# def make_score_chart(attempts_log):
#     fig, ax = plt.subplots(figsize=(9, 3.5), facecolor=BG_DARK)
#     ax.set_facecolor(BG_DARK)

#     attempts   = [a["attempt"] for a in attempts_log]
#     scores     = [a["score"]   for a in attempts_log]
#     bar_colors = [COLOR_GREEN if s >= PASS_SCORE else COLOR_RED for s in scores]

#     bars = ax.bar(attempts, scores, color=bar_colors, width=0.5, zorder=3)
#     for bar, score in zip(bars, scores):
#         ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.15,
#                 f"{score}/10", ha='center', va='bottom',
#                 color=WHITE, fontsize=13, fontweight='bold')

#     ax.axhline(y=PASS_SCORE, color=COLOR_YELLOW, linestyle='--', linewidth=1.5, zorder=2)
#     ax.text(len(attempts) + 0.3, PASS_SCORE, f'Pass ({PASS_SCORE})',
#             va='center', color=COLOR_YELLOW, fontsize=10)

#     ax.set_xlim(0.3, len(attempts) + 0.9)
#     ax.set_ylim(0, 11)
#     ax.set_xticks(attempts)
#     ax.set_xticklabels([f"Attempt {a}" for a in attempts], color=LIGHT_GRAY, fontsize=11)
#     ax.set_yticks(range(0, 11, 2))
#     ax.set_yticklabels(range(0, 11, 2), color=LIGHT_GRAY)
#     ax.set_ylabel("Score", color=LIGHT_GRAY, fontsize=11)
#     ax.set_title("Quality Score per Attempt", color=WHITE,
#                  fontsize=13, fontweight='bold', pad=12)

#     for spine in ax.spines.values():
#         spine.set_edgecolor("#333333")
#     ax.tick_params(colors=LIGHT_GRAY)
#     ax.grid(axis='y', color='#333333', linestyle='-', alpha=0.5, zorder=1)
#     ax.legend(handles=[
#         mpatches.Patch(facecolor=COLOR_GREEN, label='Pass (>=7)'),
#         mpatches.Patch(facecolor=COLOR_RED,   label='Fail (<7)'),
#     ], loc='upper left', facecolor=BG_CARD, labelcolor=LIGHT_GRAY,
#        edgecolor='#333333', fontsize=10)

#     plt.tight_layout()
#     buf = io.BytesIO()
#     fig.savefig(buf, format='PNG', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
#     buf.seek(0)
#     plt.close(fig)
#     return buf


# # ─────────────────────────────────────────
# # PDF STYLES
# # ─────────────────────────────────────────
# def get_styles():
#     return {
#         "title":        ParagraphStyle("T",  fontSize=24,
#                                        textColor=colors.HexColor(COLOR_RED),
#                                        alignment=TA_CENTER,
#                                        fontName="Helvetica-Bold",
#                                        spaceAfter=14),
#         "section":      ParagraphStyle("S",  fontSize=16,
#                                        textColor=colors.HexColor(COLOR_BLUE),
#                                        fontName="Helvetica-Bold",
#                                        spaceBefore=20,spaceAfter=20),
#         "body":         ParagraphStyle("B",  fontSize=13,
#                                        textColor=colors.HexColor(LIGHT_GRAY),
#                                        fontName="Helvetica", leading=16,
#                                        alignment=TA_LEFT, spaceAfter=5,
#                                        wordWrap='CJK'),
#         "score_pass":   ParagraphStyle("SP", fontSize=22,
#                                        textColor=colors.HexColor(COLOR_GREEN),
#                                        fontName="Helvetica-Bold",
#                                        alignment=TA_CENTER, spaceAfter=2),
#         "score_fail":   ParagraphStyle("SF", fontSize=22,
#                                        textColor=colors.HexColor(COLOR_RED),
#                                        fontName="Helvetica-Bold",
#                                        alignment=TA_CENTER, spaceAfter=2),
#         "meta":         ParagraphStyle("M",  fontSize=9,
#                                        textColor=colors.HexColor(COLOR_GRAY),
#                                        fontName="Helvetica",
#                                        alignment=TA_CENTER, spaceAfter=2),
#         "caption":      ParagraphStyle("C",  fontSize=10,
#                                        textColor=colors.HexColor(COLOR_GRAY),
#                                        fontName="Helvetica-Oblique",
#                                        alignment=TA_CENTER, spaceAfter=8),
#         "bullet":       ParagraphStyle("BU", fontSize=11,
#                                        textColor=colors.HexColor(LIGHT_GRAY),
#                                        fontName="Helvetica", leading=16,
#                                        leftIndent=16, spaceAfter=4),
#         "small_green":  ParagraphStyle("G",  fontSize=11,
#                                        textColor=colors.HexColor(COLOR_GREEN),
#                                        fontName="Helvetica-Bold", spaceAfter=4),
#         "small_yellow": ParagraphStyle("Y",  fontSize=11,
#                                        textColor=colors.HexColor(COLOR_YELLOW),
#                                        fontName="Helvetica-Bold", spaceAfter=4),
#     }


# def parse_sections(content):
#     sections, current_heading, current_paras = [], None, []
#     for line in content.splitlines():
#         line = line.strip()
#         if not line:
#             continue
#         if line.startswith("## "):
#             if current_heading:
#                 sections.append((current_heading, " ".join(current_paras)))
#             current_heading, current_paras = line[3:].strip(), []
#         elif not line.startswith("# "):
#             current_paras.append(line)
#     if current_heading:
#         sections.append((current_heading, " ".join(current_paras)))
#     return sections or [("Report", content.replace("\n", " "))]


# # ─────────────────────────────────────────
# # BUILD PDF
# # ─────────────────────────────────────────
# def build_pdf(topic, content, final_score, final_result, attempts_log, output_path):
#     out_dir = os.path.dirname(output_path)
#     if out_dir:
#         os.makedirs(out_dir, exist_ok=True)

#     doc = SimpleDocTemplate(output_path, pagesize=A4,
#                             leftMargin=2*cm, rightMargin=2*cm,
#                             topMargin=1*cm, bottomMargin=1.5*cm)

#     def draw_bg(canvas, doc):
#         canvas.saveState()
#         canvas.setFillColor(colors.HexColor(BG_DARK))
#         canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
#         canvas.restoreState()

#     def draw_bg_later(canvas, doc):
#         canvas.saveState()
#         canvas.setFillColor(colors.HexColor(BG_DARK))
#         canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
#         # Quality Analysis page ka top content seedha shuru ho
#         canvas.restoreState()

#     S = get_styles()
#     story = []

#     # ── HEADER ──────────────────────────────
#     story.append(Paragraph(topic.upper(), S["title"]))
#     story.append(Paragraph(
#         f"AI-Generated Report  |  {datetime.now().strftime('%d %B %Y')}",
#         S["meta"]))
#     story.append(Paragraph(
#         f"Total Attempts: {len(attempts_log)}  |  Model: {MODEL}  (FREE)",
#         S["meta"]))
#     story.append(Spacer(1, 0.15*cm))
#     score_style = S["score_pass"] if final_score >= PASS_SCORE else S["score_fail"]
#     badge = "PASS ✓" if final_score >= PASS_SCORE else "FAIL ✗"
#     story.append(Paragraph(f"Quality Score: {final_score}/10  {badge}", score_style))
#     story.append(Spacer(1, 0.3*cm))
#     story.append(HRFlowable(width="100%", thickness=1,
#                              color=colors.HexColor("#333355"), spaceAfter=4))

#     # ── CONTENT SECTIONS ────────────────────
#     sections = parse_sections(content)

#     def add_section(h, p):
#         story.append(Paragraph(h, S["section"]))
#         lines = [l.strip() for l in p.splitlines() if l.strip()]
#         if not lines:
#             lines = [p.strip()]
#         all_sentences = []
#         for line in lines:
#             parts = re.split(r'(?<=[.!?])\s+', line)
#             all_sentences.extend([s.strip() for s in parts if s.strip()])
#         for i in range(0, len(all_sentences), 3):
#             chunk = ' '.join(all_sentences[i:i+3])
#             if chunk:
#                 story.append(Paragraph(chunk, S["body"]))
#         story.append(Spacer(1, 0.5*cm))

#     for h, p in sections:
#         add_section(h, p)

#     # ── QUALITY ANALYSIS PAGE ───────────────
#     story.append(PageBreak())
#     story.append(Spacer(1, 0.1*cm))
#     story.append(Paragraph("Quality Analysis", S["section"]))
#     story.append(Spacer(1, 0.3*cm))
#     story.append(Image(make_score_chart(attempts_log), width=16*cm, height=6*cm))
#     story.append(Paragraph("Score progression across all attempts", S["caption"]))
#     story.append(Spacer(1, 0.5*cm))

#     table_data = [["Attempt", "Score", "Status", "Feedback"]]
#     for a in attempts_log:
#         st = "PASS" if a["score"] >= PASS_SCORE else "FAIL"
#         fb = a["feedback"][:60] + ("..." if len(a["feedback"]) > 60 else "")
#         table_data.append([str(a["attempt"]), f"{a['score']}/10", st, fb])

#     tbl = Table(table_data, colWidths=[2*cm, 2.5*cm, 3*cm, 9.5*cm])
#     tbl.setStyle(TableStyle([
#         ("BACKGROUND",     (0,0), (-1,0),  colors.HexColor("#cc2200")),
#         ("TEXTCOLOR",      (0,0), (-1,0),  colors.white),
#         ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
#         ("FONTSIZE",       (0,0), (-1,-1), 9),
#         ("ROWBACKGROUNDS", (0,1), (-1,-1),
#             [colors.HexColor(BG_CARD), colors.HexColor(BG_CARD2)]),
#         ("TEXTCOLOR",      (0,1), (-1,-1), colors.HexColor(LIGHT_GRAY)),
#         ("ALIGN",          (0,0), (-1,-1), "LEFT"),
#         ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
#         ("ROWHEIGHT",      (0,0), (-1,-1), 20),
#         ("GRID",           (0,0), (-1,-1), 0.5, colors.HexColor("#333355")),
#         ("LEFTPADDING",    (0,0), (-1,-1), 8),
#     ]))
#     story.append(tbl)
#     story.append(Spacer(1, 0.6*cm))

#     story.append(Paragraph("LLM Evaluation — Final Attempt", S["section"]))
#     story.append(Spacer(1, 0.2*cm))
#     if final_result.get("strengths"):
#         story.append(Paragraph("Strengths:", S["small_green"]))
#         for s in final_result["strengths"]:
#             story.append(Paragraph(f"  {s}", S["bullet"]))
#     story.append(Spacer(1, 0.2*cm))
#     if final_result.get("improvements"):
#         story.append(Paragraph("Areas for Improvement:", S["small_yellow"]))
#         for i in final_result["improvements"]:
#             story.append(Paragraph(f"  {i}", S["bullet"]))

#     story.append(Spacer(1, 0.6*cm))
#     story.append(HRFlowable(width="100%", thickness=0.5,
#                              color=colors.HexColor("#333355"), spaceAfter=8))
#     story.append(Paragraph(
#         "Generated using Groq API (LLaMA 3.3 70B)  |  Educational purposes only  |  Verify facts from authoritative sources",
#         S["meta"]))

#     doc.build(story, onFirstPage=draw_bg, onLaterPages=draw_bg_later)


# # ─────────────────────────────────────────
# # MAIN
# # ─────────────────────────────────────────
# def main():
#     parser = argparse.ArgumentParser(description="Universal AI PDF Generator — Groq Free")
#     parser.add_argument("--topic",        type=str, default="")
#     parser.add_argument("--pass-score",   type=int, default=PASS_SCORE)
#     parser.add_argument("--max-attempts", type=int, default=MAX_ATTEMPTS)
#     args = parser.parse_args()

#     client       = get_client()
#     pass_score   = args.pass_score
#     max_attempts = args.max_attempts

#     topic = args.topic.strip()
#     if not topic:
#         print(); hr()
#         print("  Universal AI PDF Generator  (Groq — FREE & FAST!)")
#         hr()
#         topic = input("\n  Koi bhi topic likho (e.g. 'Black Holes'): ").strip()
#         if not topic:
#             print("  Topic khaali nahi hona chahiye!")
#             sys.exit(1)

#     print_header(f"Topic: {topic}")
#     print(f"  Pass Score  : {pass_score}/10")
#     print(f"  Max Attempts: {max_attempts}")
#     print(f"  Model       : {MODEL}  (FREE)")
#     hr()

#     attempts_log  = []
#     final_content = ""
#     final_score   = 0
#     final_result  = {}
#     prev_feedback = ""

#     for attempt in range(1, max_attempts + 1):
#         print(f"\n  [{attempt}/{max_attempts}] Content generate ho raha hai...")
#         content = generate_content(client, topic, prev_feedback, attempt)

#         print(f"  [{attempt}/{max_attempts}] Scoring ho rahi hai...")
#         result   = score_content(client, topic, content)
#         score    = result.get("score", 0)
#         feedback = result.get("feedback", "")

#         attempts_log.append({"attempt": attempt, "score": score, "feedback": feedback})
#         status = "PASS" if score >= pass_score else "FAIL"
#         print_score_box(attempt, score, feedback, status)

#         final_content = content
#         final_score   = score
#         final_result  = result

#         if score >= pass_score:
#             print(f"\n  Score {score}/10 — Pass! PDF ban rahi hai...")
#             break
#         else:
#             prev_feedback = (
#                 f"{feedback}\nImprovements needed:\n" +
#                 "\n".join(f"- {i}" for i in result.get("improvements", []))
#             )
#             if attempt < max_attempts:
#                 print(f"\n  Score {score}/10 — {pass_score} se kam. Improving...")
#             else:
#                 print(f"\n  {max_attempts} attempts complete. Best content use ho raha hai...")

#     safe_topic = re.sub(r'[^\w\s-]', '', topic).strip().replace(' ', '_')
#     out_path   = os.path.join(OUTPUT_DIR, f"{safe_topic}_report.pdf")

#     print(f"\n  PDF build ho rahi hai...")
#     build_pdf(topic, final_content, final_score, final_result, attempts_log, out_path)

#     print()
#     hr("═")
#     print(f"  PDF READY   : {out_path}")
#     print(f"  Final Score : {final_score}/10")
#     print(f"  Attempts    : {len(attempts_log)}")
#     hr("═")
#     print()


# if __name__ == "__main__":
#     main()