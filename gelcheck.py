"""Plot previously recorded fragment sizes as a virtual gel."""
import argparse
import csv
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.ticker import NullLocator


def read_lanes(path):
    """Preserve CSV order because it determines the left-to-right lane order."""
    lanes = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        if rows.fieldnames != ["lane", "sizes_bp"]:
            raise ValueError("Expected the header lane,sizes_bp")
        for row in rows:
            label = row["lane"].strip()
            if not label or label in lanes or None in row or not row["sizes_bp"]:
                raise ValueError(f"Row {rows.line_num}: check the lane name and column count")
            try:
                sizes = [int(x) for x in row["sizes_bp"].split(";")]
                if min(sizes) < 1:
                    raise ValueError
            except ValueError:
                raise ValueError(f"Row {rows.line_num}: use positive whole numbers separated by semicolons") from None
            lanes[label] = sizes
    if not lanes:
        raise ValueError("The table has no lanes")
    return lanes


def draw_gel(lanes):
    """Use the same logarithmic axis for all lanes, including the smallest band."""
    bg, ink, muted = "#0c1826", "#eff7fa", "#a6bccd"
    labels = list(lanes)
    width = max(9, 2 + len(labels) * 1.23)
    fig = Figure(figsize=(width, 6.5), facecolor=bg)
    ax = fig.add_axes([.115, .18, .84, .62], facecolor=bg)
    fig.text(.055, .903, "GelCheck", color=ink, weight="bold", size=23)
    fig.text(.057, .849, "Fragment sizes by lane   /   logarithmic scale", color=muted, size=12)
    fig.text(.955, .907, f"{len(labels)} LANES", ha="right", size=10, color="#67dfcd")
    sizes = [n for row in lanes.values() for n in row]
    low, high = min(sizes) / 1.45, max(sizes) * 1.55
    ax.set_yscale("log")
    ticks = [k * 10**i for i in range(len(str(max(sizes)))+1)
             for k in (1, 2, 5) if low < k * 10**i < high]
    ax.set_yticks(ticks, [f"{n:,}" for n in ticks])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylim(low, high)
    ax.set_xlim(-.5, len(labels)-.5)
    ax.set_xticks(range(len(labels)), labels, rotation=35 if max(map(len, labels))>7 else 0)
    ax.tick_params(colors=muted, length=0, pad=8)
    ax.set_ylabel("Base pairs", color=muted, labelpad=12)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color="#25394b", linewidth=.7)
    for i, row in enumerate(lanes.values()):
        ax.axvspan(i-.41, i+.41, color="#15283a", zorder=0)
        for n in sorted(set(row)):
            ax.hlines(n, i-.31, i+.31, color="#66e1ce", linewidth=4, zorder=3)
    fig.text(.055, .047, "Total bp", size=10, color=muted)
    for i, row in enumerate(lanes.values()):
        fig.text(.115+.84*(i+.5)/len(labels), .047, f"{sum(row):,}", ha="center", color=ink, size=10)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", nargs="?", type=Path, default=Path(__file__).parent/"examples"/"lanes.csv")
    parser.add_argument("-o", "--output", type=Path, default=Path("gel.png"))
    args = parser.parse_args()
    try:
        lanes = read_lanes(args.table)
        draw_gel(lanes).savefig(args.output, dpi=160)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Saved {len(lanes)} lanes to {args.output}")


if __name__ == "__main__":
    main()
