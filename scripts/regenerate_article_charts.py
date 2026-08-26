"""Regenerate gov-bid article charts with balanced desktop aspect ratios."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib
matplotlib.use('Agg')

plt.rcParams.update({
    'font.family': ['Microsoft JhengHei', 'Microsoft YaHei', 'sans-serif'],
    'axes.unicode_minus': False,
})

OUT = 'images/articles'
BLUE = '#38bdf8'
BLUE_EDGE = '#0ea5e9'
TEXT = '#0f172a'
SUB = '#475569'
GRID = '#e2e8f0'


def chart1():
    categories = [
        '技術可行性',
        '品質／安全性',
        '功能效益',
        '施工／履約管理',
        '成本效益',
    ]
    values = [5.0, 4.5, 4.5, 3.5, 4.0]

    fig, ax = plt.subplots(figsize=(10, 5.2), facecolor='white')
    ax.set_facecolor('white')

    bars = ax.barh(categories, values, color=BLUE, height=0.62, edgecolor=BLUE_EDGE, linewidth=0.8)
    ax.set_xlim(0, 5.5)
    ax.set_xlabel('CFD 圖表可支援程度（示意）', fontsize=11, color=SUB)
    ax.set_title('CFD 圖表如何支援政府標案評選項目', fontsize=15, fontweight='bold', color=TEXT, pad=16)

    ax.tick_params(axis='both', colors=SUB, labelsize=11)
    ax.grid(axis='x', color=GRID, linestyle='-', linewidth=0.8)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_color('#cbd5e1')

    for bar, val in zip(bars, values):
        ax.text(val + 0.08, bar.get_y() + bar.get_height() / 2, f'{val:.1f}',
                va='center', fontsize=10, color=TEXT)

    fig.tight_layout()
    fig.savefig(f'{OUT}/gov-bid-cfd-chart-1.png', dpi=144, facecolor='white', bbox_inches='tight')
    plt.close(fig)
    print('Saved chart 1')


def chart2():
    steps = [
        ('工程問題', ['熱氣累積', '壓降過高', '排煙／通風死角']),
        ('CFD 建模', ['幾何簡化', '邊界條件', '網格與求解']),
        ('視覺化圖表', ['速度場', '溫度場', '壓力場', '流線圖']),
        ('量化指標', ['壓降 ΔP', '溫度 Tmax', '流量分配', '停留時間']),
        ('標案說服力', ['評委易理解', '技術可行性', '改善效益']),
    ]

    fig, ax = plt.subplots(figsize=(12, 5.8), facecolor='white')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')

    box_w, box_h = 2.05, 3.35
    y_box = 1.55
    gap = 0.28
    start_x = 0.35
    xs = [start_x + i * (box_w + gap) for i in range(len(steps))]

    for i, (x, (title, bullets)) in enumerate(zip(xs, steps)):
        rect = FancyBboxPatch(
            (x, y_box), box_w, box_h,
            boxstyle='round,pad=0.02,rounding_size=0.12',
            facecolor='#f0f9ff', edgecolor=BLUE_EDGE, linewidth=1.4,
        )
        ax.add_patch(rect)
        ax.text(x + box_w / 2, y_box + box_h - 0.38, title,
                ha='center', va='top', fontsize=11, fontweight='bold', color=TEXT)
        for j, line in enumerate(bullets):
            ax.text(x + 0.18, y_box + box_h - 0.85 - j * 0.48, f'• {line}',
                    ha='left', va='top', fontsize=9.2, color=SUB)
        if i < len(steps) - 1:
            ax.annotate('', xy=(x + box_w + gap - 0.06, y_box + box_h / 2),
                        xytext=(x + box_w + 0.06, y_box + box_h / 2),
                        arrowprops=dict(arrowstyle='->', color='#64748b', lw=1.5))

    ax.text(6, 5.35, '從工程問題到標案說服力：CFD 圖表的角色',
            ha='center', va='center', fontsize=15, fontweight='bold', color=TEXT)
    ax.text(6, 0.55,
            '重點：CFD 不只是漂亮圖片，而是把設計假設轉化為可審查、可比較、可溝通的工程證據。',
            ha='center', va='center', fontsize=9.5, color=SUB, wrap=True)

    fig.savefig(f'{OUT}/gov-bid-cfd-chart-2.png', dpi=144, facecolor='white', bbox_inches='tight')
    plt.close(fig)
    print('Saved chart 2')


def chart3():
    labels = ['最高溫度\n(越低越好)', '系統壓降\n(越低越好)', '通風均勻性\n(越高越好)', '排煙效率\n(越高越好)']
    before = [100, 100, 60, 65]
    after = [80, 75, 85, 90]
    x = range(len(labels))
    w = 0.34

    fig, ax = plt.subplots(figsize=(10, 5.4), facecolor='white')
    ax.set_facecolor('white')

    ax.bar([i - w/2 for i in x], before, w, label='原設計／未模擬優化',
           color='#94a3b8', edgecolor='#64748b', linewidth=0.6)
    ax.bar([i + w/2 for i in x], after, w, label='CFD 輔助優化後',
           color=BLUE, edgecolor=BLUE_EDGE, linewidth=0.6)

    ax.set_ylabel('標準化指標（示意，非實案數據）', fontsize=11, color=SUB)
    ax.set_title('CFD Before / After 圖表可呈現的工程改善效益',
                 fontsize=15, fontweight='bold', color=TEXT, pad=16)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=10, color=SUB)
    ax.tick_params(axis='y', colors=SUB, labelsize=10)
    ax.set_ylim(0, 115)
    ax.grid(axis='y', color=GRID, linestyle='-', linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc='upper right', fontsize=10, frameon=True, facecolor='white', edgecolor=GRID)

    for spine in ax.spines.values():
        spine.set_color('#cbd5e1')

    fig.tight_layout()
    fig.savefig(f'{OUT}/gov-bid-cfd-chart-3.png', dpi=144, facecolor='white', bbox_inches='tight')
    plt.close(fig)
    print('Saved chart 3')


if __name__ == '__main__':
    chart1()
    chart2()
    chart3()
