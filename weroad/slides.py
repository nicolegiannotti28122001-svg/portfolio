"""WeRoad master's project, updated with 2025 data. Builds 16:9 slides as PNG + one PDF."""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

OUT = sys.argv[1]
PAPER, CHOC, INK, SOFT, LINE = '#efe7da', '#4a2b1d', '#2b1d16', '#705d4f', '#cbbca5'
TERRA, SAND = '#b5653f', '#d9c7a8'
SERIF, SANS = 'Didot', 'Avenir Next'
plt.rcParams.update({'font.family': SANS, 'text.color': INK, 'axes.edgecolor': LINE,
                     'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})

def slide(kicker, title, source):
    f = plt.figure(figsize=(16, 9), dpi=120, facecolor=PAPER)
    f.text(.06, .9, kicker.upper(), fontsize=13, color=SOFT, fontweight='demibold')
    f.text(.06, .8, title, fontsize=44, family=SERIF, color=CHOC, va='center')
    f.add_artist(plt.Line2D([.06, .94], [.73, .73], color=LINE, lw=1, transform=f.transFigure))
    f.text(.06, .045, source, fontsize=10.5, color=SOFT)
    f.text(.94, .045, 'Nicole Giannotti · Proyecto de máster', fontsize=10.5, color=SOFT, ha='right')
    return f

def clean(ax):
    ax.set_facecolor(PAPER)
    for s in ['top', 'right', 'left']:
        ax.spines[s].set_visible(False)
    ax.tick_params(left=False, labelsize=12)

figs = []

# 1 — KPIs
f = slide('WeRoad · actualización con datos de cierre 2025', 'WeRoad en cifras',
          'Fuentes: Forbes España (feb. 2026), Travolution y Travel Weekly (feb. 2026), Capital Radio.')
kpis = [('130 M€', 'facturación 2025'), ('+30 %', 'frente a 2024'),
        ('≈110.000', 'viajeros en 2025'), ('300.000', 'viajeros desde su fundación')]
for i, (n, l) in enumerate(kpis):
    x = .06 + i * .225
    f.text(x, .5, n, fontsize=54, family=SERIF, color=CHOC)
    f.text(x, .42, l, fontsize=16, color=SOFT)
f.text(.06, .24, 'España es su segundo mercado, con cerca del 30 % del negocio, por detrás de Italia.\n'
       'En 2025 el volumen de pasajeros creció un 54 % y las reservas un 51 % en su web en inglés.',
       fontsize=17, color=INK, linespacing=1.6)
figs.append(('weroad-1-cifras', f))

# 2 — revenue growth vs Halcón
f = slide('Crecimiento de 2024 a 2025', 'WeRoad crece 5 veces más rápido que Halcón Viajes',
          'Fuentes: Forbes España (WeRoad, 2024 ≈ 100 M€ calculado a partir del +30 %); Registro Mercantil vía Preferente (Halcón Viajes).')
ax = f.add_axes([.07, .14, .4, .5]); clean(ax)
b = ax.bar(['2024', '2025'], [100, 130], color=[SAND, TERRA], width=.55)
ax.bar_label(b, labels=['≈100 M€', '130 M€'], fontsize=15, color=INK, padding=6)
ax.set_ylim(0, 160); ax.set_yticks([]); ax.set_title('WeRoad · facturación', fontsize=16, color=CHOC, loc='left', pad=14)
ax = f.add_axes([.55, .14, .4, .5]); clean(ax)
b = ax.bar(['2024', '2025'], [304, 323.2], color=[SAND, CHOC], width=.55)
ax.bar_label(b, labels=['304 M€', '323 M€'], fontsize=15, color=INK, padding=6)
ax.set_ylim(0, 400); ax.set_yticks([]); ax.set_title('Halcón Viajes · ventas', fontsize=16, color=CHOC, loc='left', pad=14)
f.text(.47, .655, '+30 %', fontsize=40, family=SERIF, color=TERRA, ha='right')
f.text(.95, .655, '+6 %', fontsize=40, family=SERIF, color=CHOC, ha='right')
figs.append(('weroad-2-crecimiento', f))

# 3 — interest in group travel
f = slide('Tendencia de búsqueda en España', 'El interés por viajar en grupo, ×2,5 desde 2021',
          'Fuente: Google Trends, «viajes de grupo», análisis del proyecto (2021 y 2025 exactos; años intermedios aproximados).')
ax = f.add_axes([.08, .14, .84, .5]); clean(ax)
yrs, val = [2021, 2022, 2023, 2024, 2025], [34.4, 62, 75, 78, 84.5]
ax.plot(yrs, val, color=TERRA, lw=3.5, marker='o', ms=9, mfc=PAPER, mew=2.5)
ax.fill_between(yrs, val, color=TERRA, alpha=.08)
for x, y in [(2021, 34.4), (2025, 84.5)]:
    ax.annotate(f'{y:.1f}'.replace('.', ','), (x, y), xytext=(0, 14), textcoords='offset points',
                ha='center', fontsize=20, family=SERIF, color=CHOC)
ax.set_ylim(0, 100); ax.set_xticks(yrs); ax.set_ylabel('Interés de búsqueda (0–100)', fontsize=12)
ax.grid(axis='y', color=LINE, lw=.6); ax.set_axisbelow(True)
figs.append(('weroad-3-tendencia', f))

# 4 — customer value benchmark
f = slide('Benchmark de valor de cliente', 'WeRoad frente a Halcón Viajes',
          'Estimaciones del proyecto de máster (no son cifras publicadas por las empresas).')
metrics = [('Ticket medio (€)', 1400, 1000, '{:,.0f} €'), ('Referidos (%)', 33, 10, '{:.0f} %'),
           ('Retención (%)', 60, 30, '{:.0f} %'), ('Viajes por año', 1.2, .8, '{:.1f}')]
for i, (name, w, h, fmt) in enumerate(metrics):
    ax = f.add_axes([.07 + i * .225, .14, .18, .46]); clean(ax)
    b = ax.bar(['WeRoad', 'Halcón'], [w, h], color=[TERRA, SAND], width=.6)
    ax.bar_label(b, labels=[fmt.format(w).replace(',', '.').replace('.', ',') if fmt.endswith('}') and '.1f' in fmt else fmt.format(w).replace(',', '.'),
                            fmt.format(h).replace(',', '.').replace('.', ',') if '.1f' in fmt else fmt.format(h).replace(',', '.')],
                 fontsize=14, color=INK, padding=5)
    ax.set_ylim(0, max(w, h) * 1.3); ax.set_yticks([])
    ax.set_title(name, fontsize=15, color=CHOC, loc='left', pad=12)
figs.append(('weroad-4-benchmark', f))

with PdfPages(os.path.join(OUT, 'WeRoad_actualizado_2025.pdf')) as pdf:
    for name, fig in figs:
        fig.savefig(os.path.join(OUT, name + '.png'), facecolor=PAPER)
        pdf.savefig(fig, facecolor=PAPER)
print('ok', [n for n, _ in figs])
