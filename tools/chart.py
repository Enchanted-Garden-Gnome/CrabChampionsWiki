"""Consistent SVG charts for the wiki (uses the system Python's matplotlib).

    python tools/chart.py   (no CLI; import it)

    import sys; sys.path.insert(0, 'tools'); import chart
    chart.line('perk_damage_aura', 'Damage Aura damage per second', 'Level', 'Damage per second',
               x=[1,2,3], series={'Damage Aura': [20, 40, 60]})
    chart.bar('enemy_health', 'Base health', 'Health', labels=['Crab','Slug'], values=[15, 30])
    -> writes docs/img/<name>.svg and returns the markdown to embed: ![title](img/<name>.svg)

Keep charts simple: one idea per chart, few series, readable labels.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
IMG = os.path.join(ROOT, 'docs', 'img')
PALETTE = ['#2a9d8f', '#e76f51', '#264653', '#e9c46a', '#8e5bd1', '#f4a261', '#3a86ff', '#6a994e']

plt.rcParams.update({
    'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
    'axes.grid': True, 'grid.alpha': 0.3, 'svg.fonttype': 'none', 'svg.hashsalt': 'crab-champions-wiki',
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
})


def _save(fig, name, title):
    os.makedirs(IMG, exist_ok=True)
    path = os.path.join(IMG, name + '.svg')
    fig.tight_layout()
    fig.savefig(path, format='svg', metadata={'Date': None, 'Creator': None, 'Format': None, 'Type': None})
    plt.close(fig)
    return f'![{title}](img/{name}.svg)'


def line(name, title, xlabel, ylabel, x, series, ylim=None, markers=True, hlines=None):
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    for i, (label, ys) in enumerate(series.items()):
        ax.plot(x, ys, label=label, color=PALETTE[i % len(PALETTE)], marker='o' if markers and len(x) <= 30 else None, ms=3, lw=2)
    for y, lab in (hlines or []):
        ax.axhline(y, ls='--', color='#999', lw=1)
        ax.text(x[0], y, ' ' + lab, va='bottom', fontsize=8, color='#666')
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if ylim:
        ax.set_ylim(*ylim)
    if len(series) > 1:
        ax.legend(frameon=False, fontsize=8)
    return _save(fig, name, title)


def bar(name, title, ylabel, labels, values, horizontal=None, colors=None, log=False):
    horizontal = len(labels) > 8 if horizontal is None else horizontal
    h = max(3.0, 0.28 * len(labels) + 1) if horizontal else 3.6
    fig, ax = plt.subplots(figsize=(6.4, h))
    cols = colors or [PALETTE[0]] * len(labels)
    if horizontal:
        ax.barh(labels[::-1], values[::-1], color=cols[::-1])
        ax.set_xlabel(ylabel)
        ax.grid(axis='y', alpha=0)
        ax.margins(y=0.01)
        if log:
            ax.set_xscale('log')
        elif all(isinstance(v, int) for v in values):
            ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        for lab, v in zip(range(len(values)), values[::-1]):
            ax.text(v, lab, f' {v:,}' if isinstance(v, int) else f' {v:g}', va='center', fontsize=7, color='#444')
    else:
        ax.bar(labels, values, color=cols)
        ax.set_ylabel(ylabel)
        ax.grid(axis='x', alpha=0)
        plt.setp(ax.get_xticklabels(), rotation=30 if len(labels) > 4 else 0, ha='right' if len(labels) > 4 else 'center')
    ax.set_title(title)
    return _save(fig, name, title)
