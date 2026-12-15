"""
Project 02 - Data Visualization with Matplotlib & Seaborn
InternCircle | Data Science & AI Internship

Analyses the Seaborn 'tips' dataset and produces:
  * a 2 x 2 dashboard (histogram, box plot, scatter plot, correlation heatmap)
  * a separate bar chart of the average tip per day
Run with:  python main.py
"""

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# ----------------------------------------------------------------------
# 1. SETTINGS
# ----------------------------------------------------------------------
OUTPUT_DIR = Path(__file__).parent / "outputs"        # always next to main.py
DASHBOARD_FILE = OUTPUT_DIR / "tips_overview.png"
BAR_CHART_FILE = OUTPUT_DIR / "average_tip_by_day.png"
DPI = 150

# One colour-blind-friendly palette used everywhere (no red/green pairing)
PALETTE = "colorblind"
HEATMAP_CMAP = "Blues"
sns.set_theme(style="whitegrid", palette=PALETTE, font_scale=0.95)
MAIN_COLOUR = sns.color_palette(PALETTE)[0]   # single blue for charts where colour carries no meaning


# ----------------------------------------------------------------------
# 2. LOAD AND EXPLORE THE DATA
# ----------------------------------------------------------------------
def load_data() -> pd.DataFrame:
    """Load the tips dataset from Seaborn, with basic error handling."""
    try:
        return sns.load_dataset("tips")
    except Exception as error:  # e.g. no internet on first run
        print(f"Could not load the tips dataset: {error}")
        print("Check your internet connection (the dataset is downloaded once) and try again.")
        sys.exit(1)


def explore_data(tips: pd.DataFrame) -> None:
    """Print the exploration steps required by the project guide."""
    print("=" * 60)
    print("A. DATASET EXPLORATION")
    print("=" * 60)

    print("\nFirst five rows:")
    print(tips.head())

    rows, columns = tips.shape
    print(f"\nShape: {rows} rows and {columns} columns")

    print("\nDataset information and data types:")
    tips.info()

    print("\nMissing values per column:")
    print(tips.isnull().sum())

    print("\nDescriptive statistics (numerical columns):")
    print(tips.describe().round(2))

    print("\nDescriptive statistics (categorical columns):")
    print(tips.describe(include=["category"]))

    numerical = tips.select_dtypes("number").columns.tolist()
    categorical = tips.select_dtypes("category").columns.tolist()
    print(f"\nNumerical columns:   {numerical}")
    print(f"Categorical columns: {categorical}")


# ----------------------------------------------------------------------
# 3. ANALYSIS (numbers used in titles and observations)
# ----------------------------------------------------------------------
def analyse_data(tips: pd.DataFrame) -> dict:
    """Calculate the facts that the chart titles and takeaways are based on."""
    corr = tips.select_dtypes("number").corr()

    # Strongest relationship = largest correlation outside the diagonal
    pairs = corr.where(~pd.DataFrame(
        [[i == j for j in range(len(corr))] for i in range(len(corr))],
        index=corr.index, columns=corr.columns)).stack()
    strongest_pair = pairs.abs().idxmax()
    strongest_value = corr.loc[strongest_pair]

    tip_by_day = tips.groupby("day", observed=True)["tip"].mean()
    median_by_day = tips.groupby("day", observed=True)["tip"].median()
    time_means = tips.groupby("time", observed=True)["tip"].mean()

    return {
        "corr": corr,
        "strongest_pair": strongest_pair,
        "strongest_value": strongest_value,
        "bill_median": tips["total_bill"].median(),
        "share_10_to_25": tips["total_bill"].between(10, 25).mean() * 100,
        "tip_by_day": tip_by_day,
        "median_by_day": median_by_day,
        "best_day": tip_by_day.idxmax(),
        "lowest_day": tip_by_day.idxmin(),
        "bill_tip_corr": corr.loc["total_bill", "tip"],
        "time_means": time_means,
    }


def build_observations(facts: dict) -> list[str]:
    """One takeaway sentence per main chart, built from the real results."""
    a, b = facts["strongest_pair"]
    return [
        # 1 Histogram
        f"Histogram: {facts['share_10_to_25']:.0f}% of bills fall between $10 and $25, "
        f"the typical (median) bill is ${facts['bill_median']:.2f}, and only a few bills go above $40.",
        # 2 Box plot
        f"Box plot: Median tips are highest on Sunday (${facts['median_by_day']['Sun']:.2f}) "
        f"and lowest on Thursday (${facts['median_by_day']['Thur']:.2f}), and Saturday shows the "
        f"largest tips as outliers.",
        # 3 Scatter plot
        f"Scatter plot: Tips rise with the bill (correlation {facts['bill_tip_corr']:.2f}), "
        f"and dinner bills tend to be larger than lunch bills.",
        # 4 Heatmap
        f"Heatmap: The strongest relationship is between {a} and {b} "
        f"(correlation {facts['strongest_value']:.2f}).",
    ]


# ----------------------------------------------------------------------
# 4. CHARTS
# ----------------------------------------------------------------------
def draw_histogram(ax, tips: pd.DataFrame, facts: dict) -> None:
    sns.histplot(data=tips, x="total_bill", bins=20, ax=ax)
    ax.set(
        title=r"Most bills are between \$10 and \$25",
        xlabel="Total bill (USD)",
        ylabel="Number of meals",
    )


def draw_boxplot(ax, tips: pd.DataFrame, facts: dict) -> None:
    sns.boxplot(data=tips, x="day", y="tip", color=MAIN_COLOUR, ax=ax)
    ax.set(
        title="Sunday has the highest median tip",
        xlabel="Day of the week",
        ylabel="Tip (USD)",
    )


def draw_scatter(ax, tips: pd.DataFrame, facts: dict) -> None:
    sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", ax=ax)
    ax.set(
        title="Bigger bills bring bigger tips",
        xlabel="Total bill (USD)",
        ylabel="Tip (USD)",
    )
    ax.legend(title="Meal time")


def draw_heatmap(ax, tips: pd.DataFrame, facts: dict) -> None:
    sns.heatmap(
        facts["corr"], annot=True, fmt=".2f", cmap=HEATMAP_CMAP,
        vmin=0, vmax=1, linewidths=0.5, cbar_kws={"label": "Correlation"}, ax=ax,
    )
    ax.set_title("Bill and tip move together most strongly")


def create_dashboard(tips: pd.DataFrame, facts: dict) -> plt.Figure:
    """Combine the four main charts in a 2 x 2 grid and save at 150 DPI."""
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    draw_histogram(axes[0, 0], tips, facts)
    draw_boxplot(axes[0, 1], tips, facts)
    draw_scatter(axes[1, 0], tips, facts)
    draw_heatmap(axes[1, 1], tips, facts)
    fig.suptitle("Restaurant Tips Overview", fontsize=16, fontweight="bold")
    plt.tight_layout()
    fig.savefig(DASHBOARD_FILE, dpi=DPI)
    return fig


def create_bar_chart(tips: pd.DataFrame, facts: dict) -> plt.Figure:
    """Separate bar chart: average tip for each day (axis starts at zero)."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=tips, x="day", y="tip", color=MAIN_COLOUR,
                errorbar=None, ax=ax)
    # Print the value on top of each bar so it can be read exactly
    for container in ax.containers:
        ax.bar_label(container, fmt=r"\$%.2f", padding=3)
    ax.set(
        title="Average tip is highest on Sunday",
        xlabel="Day of the week",
        ylabel="Average tip (USD)",
        ylim=(0, facts["tip_by_day"].max() * 1.2),
    )
    plt.tight_layout()
    fig.savefig(BAR_CHART_FILE, dpi=DPI)
    return fig


# ----------------------------------------------------------------------
# 5. MAIN PROGRAM
# ----------------------------------------------------------------------
def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)   # create outputs/ automatically

    tips = load_data()
    explore_data(tips)
    facts = analyse_data(tips)

    print("\n" + "=" * 60)
    print("B. CORRELATION MATRIX")
    print("=" * 60)
    print(facts["corr"].round(3))
    a, b = facts["strongest_pair"]
    print(f"\nStrongest relationship: {a} vs {b} ({facts['strongest_value']:.2f})")

    print("\nAverage tip per day (USD):")
    print(facts["tip_by_day"].round(2))

    print("\n" + "=" * 60)
    print("F. WRITTEN OBSERVATIONS")
    print("=" * 60)
    for number, sentence in enumerate(build_observations(facts), start=1):
        print(f"{number}. {sentence}")

    try:
        create_dashboard(tips, facts)
        create_bar_chart(tips, facts)
    except OSError as error:
        print(f"Could not save an image: {error}")
        sys.exit(1)

    print(f"\nSaved: {DASHBOARD_FILE}")
    print(f"Saved: {BAR_CHART_FILE}")
    plt.show()   # display both charts (close the windows to finish)


if __name__ == "__main__":
    main()
