import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np
import pandas as pd

# ── Palette ───────────────────────────────────────────────────────────────────
BG       = "#0a0a0a"
CARD     = "#141414"
YELLOW   = "#FFD600"
YELLOW2  = "#FFA500"
WHITE    = "#FFFFFF"
GRAY     = "#2a2a2a"
GRAY2    = "#3d3d3d"
TEXT     = "#FFFFFF"
SUBTEXT  = "#aaaaaa"

def _base_fig(w=8, h=4.5):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(CARD)
    ax.tick_params(colors=SUBTEXT, labelsize=9)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    ax.title.set_color(YELLOW)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRAY2)
    return fig, ax

def _save_close(fig):
    fig.tight_layout()
    return fig


# 1. Pie Chart — Outcome distribution
def pie_chart(df):
    fig, ax = _base_fig(6, 5)
    counts = df["Outcome"].value_counts()
    labels = ["Non-Diabetic", "Diabetic"]
    sizes  = [counts.get(0, 0), counts.get(1, 0)]
    colors = [WHITE, YELLOW]
    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=colors, autopct="%1.1f%%",
        startangle=90, pctdistance=0.75,
        wedgeprops=dict(edgecolor=BG, linewidth=2)
    )
    for t in texts:      t.set_color(TEXT);  t.set_fontsize(11)
    for a in autotexts:  a.set_color(BG);    a.set_fontweight("bold"); a.set_fontsize(10)
    ax.set_title("Diabetes Outcome Distribution", fontsize=13, fontweight="bold", pad=14)
    return _save_close(fig)


# 2. Histogram — Glucose
def histogram(df, col="Glucose"):
    fig, ax = _base_fig()
    data = df[col].dropna()
    ax.hist(data, bins=25, color=YELLOW, edgecolor=BG, alpha=0.9)
    ax.set_xlabel(col, fontsize=10)
    ax.set_ylabel("Frequency", fontsize=10)
    ax.set_title(f"Distribution of {col}", fontsize=13, fontweight="bold")
    ax.axvline(data.mean(), color=WHITE, lw=1.5, linestyle="--", label=f"Mean: {data.mean():.1f}")
    ax.legend(facecolor=GRAY, labelcolor=TEXT, fontsize=9)
    return _save_close(fig)


# 3. Line Chart — Average Glucose by Age group
def line_chart(df):
    fig, ax = _base_fig()
    d = df.copy()
    d["AgeGroup"] = pd.cut(d["Age"], bins=[20,30,40,50,60,70,82],
                           labels=["21-30","31-40","41-50","51-60","61-70","71+"])
    grp = d.groupby(["AgeGroup","Outcome"])["Glucose"].mean().reset_index()
    for outcome, color, label in [(0, WHITE, "Non-Diabetic"), (1, YELLOW, "Diabetic")]:
        sub = grp[grp["Outcome"]==outcome]
        ax.plot(sub["AgeGroup"].astype(str), sub["Glucose"], marker="o",
                color=color, linewidth=2, markersize=6, label=label)
    ax.set_xlabel("Age Group", fontsize=10)
    ax.set_ylabel("Avg Glucose (mg/dL)", fontsize=10)
    ax.set_title("Average Glucose by Age Group", fontsize=13, fontweight="bold")
    ax.legend(facecolor=GRAY, labelcolor=TEXT, fontsize=9)
    ax.grid(axis="y", color=GRAY2, linewidth=0.5)
    return _save_close(fig)


# 4. Bar Chart — Average BMI by outcome
def bar_chart(df):
    fig, ax = _base_fig(6, 4.5)
    means = df.groupby("Outcome")["BMI"].mean()
    labels = ["Non-Diabetic", "Diabetic"]
    colors = [WHITE, YELLOW]
    bars = ax.bar(labels, [means.get(0,0), means.get(1,0)], color=colors,
                  edgecolor=BG, linewidth=1.5, width=0.5)
    for bar in bars:
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
                f"{bar.get_height():.1f}", ha="center", color=TEXT, fontsize=10, fontweight="bold")
    ax.set_ylabel("Average BMI", fontsize=10)
    ax.set_title("Average BMI by Diabetes Status", fontsize=13, fontweight="bold")
    ax.set_ylim(0, max(means.values)*1.2)
    return _save_close(fig)


# 5. Scatter Plot — Glucose vs BMI
def scatter_plot(df):
    fig, ax = _base_fig(8, 5)
    d = df.dropna(subset=["Glucose","BMI"])
    for outcome, color, label in [(0, WHITE, "Non-Diabetic"), (1, YELLOW, "Diabetic")]:
        sub = d[d["Outcome"]==outcome]
        ax.scatter(sub["Glucose"], sub["BMI"], c=color, alpha=0.55,
                   s=25, label=label, edgecolors="none")
    ax.set_xlabel("Glucose (mg/dL)", fontsize=10)
    ax.set_ylabel("BMI", fontsize=10)
    ax.set_title("Glucose vs BMI", fontsize=13, fontweight="bold")
    ax.legend(facecolor=GRAY, labelcolor=TEXT, fontsize=9)
    return _save_close(fig)


# 6. Box Plot — multiple features by outcome
def box_plot(df):
    fig, ax = _base_fig(9, 5)
    cols = ["Glucose", "BloodPressure", "BMI", "Age"]
    d = df[cols + ["Outcome"]].dropna()
    # Normalize for side-by-side
    from sklearn.preprocessing import MinMaxScaler
    try:
        scaler = MinMaxScaler()
        scaled = pd.DataFrame(scaler.fit_transform(d[cols]), columns=cols)
        scaled["Outcome"] = d["Outcome"].values
    except Exception:
        scaled = d.copy()

    data_nd = [scaled[scaled["Outcome"]==0][c].values for c in cols]
    data_d  = [scaled[scaled["Outcome"]==1][c].values for c in cols]
    positions_nd = np.arange(len(cols)) * 2.5
    positions_d  = positions_nd + 0.9

    bp1 = ax.boxplot(data_nd, positions=positions_nd, widths=0.7, patch_artist=True,
                     medianprops=dict(color=BG, lw=2))
    bp2 = ax.boxplot(data_d,  positions=positions_d,  widths=0.7, patch_artist=True,
                     medianprops=dict(color=BG, lw=2))

    for patch in bp1["boxes"]:  patch.set_facecolor(WHITE)
    for patch in bp2["boxes"]:  patch.set_facecolor(YELLOW)
    for item in ["whiskers","caps","fliers"]:
        for line in bp1[item]: line.set_color(SUBTEXT)
        for line in bp2[item]: line.set_color(SUBTEXT)

    ax.set_xticks(positions_nd + 0.45)
    ax.set_xticklabels(cols, fontsize=9)
    ax.set_ylabel("Normalized Value", fontsize=10)
    ax.set_title("Feature Distribution by Diabetes Status", fontsize=13, fontweight="bold")
    nd_patch = mpatches.Patch(color=WHITE, label="Non-Diabetic")
    d_patch  = mpatches.Patch(color=YELLOW, label="Diabetic")
    ax.legend(handles=[nd_patch, d_patch], facecolor=GRAY, labelcolor=TEXT, fontsize=9)
    return _save_close(fig)


# 7. Heatmap — Correlation matrix
def heatmap(df):
    fig, ax = _base_fig(8, 6)
    numeric = df.drop(columns=["Outcome"]).dropna()
    corr = numeric.corr()
    cmap = sns.diverging_palette(30, 200, s=100, l=50, as_cmap=True)
    sns.heatmap(corr, ax=ax, cmap=cmap, annot=True, fmt=".2f",
                annot_kws={"size":8, "color": WHITE},
                linewidths=0.5, linecolor=BG,
                cbar_kws={"shrink": 0.8})
    ax.set_title("Feature Correlation Heatmap", fontsize=13, fontweight="bold")
    ax.tick_params(axis="both", colors=SUBTEXT, labelsize=8)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    return _save_close(fig)


# 8. Area Chart — cumulative pregnancies trend
def area_chart(df):
    fig, ax = _base_fig()
    grp = df.groupby("Pregnancies").size().reset_index(name="Count")
    grp = grp.sort_values("Pregnancies")
    grp["Cumulative"] = grp["Count"].cumsum()
    ax.fill_between(grp["Pregnancies"], grp["Cumulative"], color=YELLOW, alpha=0.3)
    ax.plot(grp["Pregnancies"], grp["Cumulative"], color=YELLOW, linewidth=2)
    ax.set_xlabel("Number of Pregnancies", fontsize=10)
    ax.set_ylabel("Cumulative Patient Count", fontsize=10)
    ax.set_title("Cumulative Patients by Pregnancies", fontsize=13, fontweight="bold")
    ax.grid(axis="y", color=GRAY2, linewidth=0.5)
    return _save_close(fig)


# 9. Count Plot — Pregnancies frequency
def count_plot(df):
    fig, ax = _base_fig(9, 4.5)
    counts = df["Pregnancies"].value_counts().sort_index()
    colors_list = [YELLOW if i % 2 == 0 else WHITE for i in range(len(counts))]
    ax.bar(counts.index, counts.values, color=colors_list, edgecolor=BG, linewidth=0.8)
    ax.set_xlabel("Number of Pregnancies", fontsize=10)
    ax.set_ylabel("Count", fontsize=10)
    ax.set_title("Frequency of Pregnancies", fontsize=13, fontweight="bold")
    ax.grid(axis="y", color=GRAY2, linewidth=0.5)
    return _save_close(fig)


# 10. Violin Plot — Age by outcome
def violin_plot(df):
    fig, ax = _base_fig(7, 5)
    data_nd = df[df["Outcome"]==0]["Age"].dropna().values
    data_d  = df[df["Outcome"]==1]["Age"].dropna().values
    parts = ax.violinplot([data_nd, data_d], positions=[1,2], showmedians=True, showextrema=True)
    colors_vio = [WHITE, YELLOW]
    for i, pc in enumerate(parts["bodies"]):
        pc.set_facecolor(colors_vio[i])
        pc.set_alpha(0.7)
        pc.set_edgecolor(BG)
    parts["cmedians"].set_color(YELLOW2)
    parts["cmedians"].set_linewidth(2)
    parts["cmins"].set_color(SUBTEXT)
    parts["cmaxes"].set_color(SUBTEXT)
    parts["cbars"].set_color(SUBTEXT)
    ax.set_xticks([1,2])
    ax.set_xticklabels(["Non-Diabetic","Diabetic"], fontsize=10)
    ax.set_ylabel("Age (years)", fontsize=10)
    ax.set_title("Age Distribution by Diabetes Status", fontsize=13, fontweight="bold")
    return _save_close(fig)
