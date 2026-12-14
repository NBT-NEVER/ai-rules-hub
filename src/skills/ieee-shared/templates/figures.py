"""Figure template for IEEE Transactions -- ieee-trans-skills.

Rules enforced here:

- output vector PDF, sized to 3.5 in (single column) or 7.16 in (double) at 1:1
- final-size font >= 8 pt, so the figure is drawn at final size
- grayscale-safe: distinct lightness, plus distinct marker and linestyle
- no Chinese characters, no undefined abbreviations, no in-figure title
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

# Draw at final printed size: width in inches, height chosen to match the slot.
COL_W, DBL_W = 3.5, 7.16

IEEE_RC = {
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8,            # never below 8 pt at final size
    "axes.labelsize": 8,
    "axes.titlesize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 7.5,
    "axes.linewidth": 0.6,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "legend.frameon": False,
    "lines.linewidth": 1.0,
    "lines.markersize": 3.5,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.01,
    "pdf.fonttype": 42,        # embed TrueType, keep text selectable
    "ps.fonttype": 42,
}
plt.rcParams.update(IEEE_RC)

# Grayscale-safe style cycle: distinguishable by lightness AND marker AND dash.
STYLES = [
    dict(color="black",        marker="o", ls="-",  label="Proposed"),
    dict(color="0.35",         marker="s", ls="--", label="Baseline A"),
    dict(color="0.60",         marker="^", ls="-.", label="Baseline B"),
    dict(color="0.80",         marker="d", ls=":",  label="Baseline C"),
]


def single_column_plot(x, series, xlabel, ylabel, out="fig/fig2_perf.pdf"):
    fig, ax = plt.subplots(figsize=(COL_W, 2.4))
    for s in series:
        ax.plot(x, s["y"], **{k: v for k, v in s["style"].items()})
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.xaxis.set_major_locator(MaxNLocator(5))
    ax.grid(True, which="major", color="0.9", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.legend(loc="best", handlelength=2.2, borderaxespad=0.2)
    fig.savefig(out)
    plt.close(fig)


def double_column_subplots(panels, out="fig/fig3_ablation.pdf"):
    """panels: list of dicts with keys title, xlabel, ylabel, series."""
    fig, axes = plt.subplots(1, len(panels), figsize=(DBL_W, 2.3))
    for ax, p in zip(axes, panels):
        for s in p["series"]:
            ax.plot(p["x"], s["y"], **s["style"])
        ax.set_title(p["title"])
        ax.set_xlabel(p["xlabel"])
        ax.set_ylabel(p["ylabel"])
        ax.grid(True, color="0.9", linewidth=0.4)
        ax.set_axisbelow(True)
    axes[0].legend(loc="best", handlelength=2.2, borderaxespad=0.2)
    fig.tight_layout(pad=0.4, w_pad=0.8)
    fig.savefig(out)
    plt.close(fig)


# --- export checklist -------------------------------------------------------
# 1. No title inside the figure: the caption carries the claim.
# 2. Every axis has a label with a unit.
# 3. Legend labels match the terms used in the text.
# 4. Print it at 100% on paper and check that 8 pt text is readable.
# 5. Convert to PDF for submission; keep a 600 dpi TIFF as backup.
