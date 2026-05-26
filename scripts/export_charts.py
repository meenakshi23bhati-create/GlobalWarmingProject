"""
export_charts.py
================
Sirf charts export karta hai PNG files ke roop mein — PDF nahi.
Useful hai jab charts ko alag present karna ho ya website pe use karna ho.

Kaise chalao:
    python scripts/export_charts.py
    python scripts/export_charts.py --output my_folder/
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
import argparse

# ──────────────────────────────────────────────────────
# Chart functions (same logic as main script)
# ──────────────────────────────────────────────────────

def save_chart(fig, path):
    fig.savefig(path, format='PNG', dpi=150,
                bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  💾  Saved → {path}")


def export_temperature(out_dir):
    years = np.arange(1880, 2024)
    np.random.seed(42)
    base    = (years - 1880) / 143
    anomaly = -0.4 + 1.5 * base**1.6 + np.random.normal(0, 0.08, len(years))

    fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    ax.fill_between(years, anomaly, 0, where=(anomaly >= 0),
                    color='#ff4444', alpha=0.4, label='Above avg (Warm)')
    ax.fill_between(years, anomaly, 0, where=(anomaly <  0),
                    color='#4488ff', alpha=0.4, label='Below avg (Cool)')
    ax.plot(years, anomaly, color='#ffaa00', linewidth=1.5)
    ax.axhline(0, color='white', linewidth=0.8, linestyle='--', alpha=0.5)
    ax.set_title('Global Temperature Anomaly (1880–2023)',
                 color='white', fontsize=13, fontweight='bold')
    ax.set_xlabel('Year', color='#aaaaaa')
    ax.set_ylabel('°C anomaly', color='#aaaaaa')
    ax.tick_params(colors='#aaaaaa')
    ax.legend(facecolor='#1a1a2e', labelcolor='white', fontsize=8)
    for sp in ax.spines.values():
        sp.set_edgecolor('#333333')
    fig.tight_layout()
    save_chart(fig, os.path.join(out_dir, '01_temperature_rise.png'))


def export_co2(out_dir):
    years = np.arange(1960, 2024)
    co2   = 315 + (years - 1960) * 1.65 + 0.012 * (years - 1960)**2
    co2  += np.random.normal(0, 0.5, len(years))

    fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    ax.fill_between(years, co2, 315, color='#ff6600', alpha=0.25)
    ax.plot(years, co2, color='#ff6600', linewidth=2)
    ax.axhline(420, color='red', linewidth=1, linestyle=':', alpha=0.8)
    ax.text(1962, 422, 'Danger Level 420 ppm', color='red', fontsize=8)
    ax.set_title('Atmospheric CO2 Concentration (1960–2023)',
                 color='white', fontsize=13, fontweight='bold')
    ax.set_xlabel('Year', color='#aaaaaa')
    ax.set_ylabel('CO2 (ppm)', color='#aaaaaa')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values():
        sp.set_edgecolor('#333333')
    fig.tight_layout()
    save_chart(fig, os.path.join(out_dir, '02_co2_levels.png'))


def export_sea_level(out_dir):
    years = np.arange(1993, 2024)
    np.random.seed(3)
    rise  = 3.6 * (years - 1993) + 0.09 * (years - 1993)**2
    rise += np.random.normal(0, 3, len(years))

    fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    ax.fill_between(years, rise, color='#00aaff', alpha=0.3)
    ax.plot(years, rise, color='#00aaff', linewidth=2,
            marker='o', markersize=3)
    ax.set_title('Global Mean Sea Level Rise (1993–2023)',
                 color='white', fontsize=13, fontweight='bold')
    ax.set_xlabel('Year', color='#aaaaaa')
    ax.set_ylabel('Rise (mm)', color='#aaaaaa')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values():
        sp.set_edgecolor('#333333')
    fig.tight_layout()
    save_chart(fig, os.path.join(out_dir, '03_sea_level.png'))


def export_ghg_pie(out_dir):
    labels  = ['Energy\n(Electricity & Heat)', 'Transport',
               'Agriculture', 'Industry', 'Buildings', 'Other']
    sizes   = [34, 16, 11, 24, 6, 9]
    clrs    = ['#ff4444','#ff8800','#ffcc00','#aa44ff','#44aaff','#44ff88']
    explode = (0.05,) * 6

    fig, ax = plt.subplots(figsize=(7, 5.5), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=clrs, autopct='%1.0f%%',
        startangle=140, explode=explode,
        textprops={'color': 'white', 'fontsize': 8})
    for at in autotexts:
        at.set_color('white'); at.set_fontweight('bold')
    ax.set_title('Global GHG Emissions by Sector',
                 color='white', fontsize=12, fontweight='bold')
    fig.tight_layout()
    save_chart(fig, os.path.join(out_dir, '04_ghg_sources.png'))


def export_arctic_ice(out_dir):
    years = np.arange(1979, 2024)
    np.random.seed(11)
    ice   = 7.2 - 0.065 * (years - 1979) + np.random.normal(0, 0.25, len(years))
    trend = np.poly1d(np.polyfit(years, ice, 1))(years)

    fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    ax.fill_between(years, ice, color='#aaddff', alpha=0.2)
    ax.plot(years, ice,   color='#aaddff', linewidth=2, label='Ice extent')
    ax.plot(years, trend, color='#ff4444', linewidth=1.5,
            linestyle='--', label='Trend')
    ax.legend(facecolor='#1a1a2e', labelcolor='white', fontsize=8)
    ax.set_title('Arctic Sea Ice Extent – September Minimum (1979–2023)',
                 color='white', fontsize=12, fontweight='bold')
    ax.set_xlabel('Year', color='#aaaaaa')
    ax.set_ylabel('Million km²', color='#aaaaaa')
    ax.tick_params(colors='#aaaaaa')
    for sp in ax.spines.values():
        sp.set_edgecolor('#333333')
    fig.tight_layout()
    save_chart(fig, os.path.join(out_dir, '05_arctic_ice.png'))


# ──────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description='Export Global Warming charts as PNG files')
    parser.add_argument('--output', default='assets/charts/',
                        help='Output folder (default: assets/charts/)')
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)
    print(f"\n📊  Exporting 5 charts to → {args.output}\n")

    export_temperature(args.output)
    export_co2(args.output)
    export_sea_level(args.output)
    export_ghg_pie(args.output)
    export_arctic_ice(args.output)

    print(f"\n✅  Done! 5 PNG charts saved in '{args.output}'")


if __name__ == '__main__':
    main()
