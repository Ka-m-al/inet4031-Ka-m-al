
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Find project files
BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "generated.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

# Load tickets
df = pd.read_csv(DATA)
df["created_at"] = pd.to_datetime(df["created_at"])
df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

# 1. Data quality
closed = df[df["status"] == "closed"].copy()

quality = pd.DataFrame({
    "check": [
        "Total tickets",
        "Earliest date",
        "Latest date",
        "Date span (days)",
        "Missing categories",
        "Closed tickets missing resolution"
    ],
    "result": [
        len(df),
        str(df["created_at"].min()),
        str(df["created_at"].max()),
        (df["created_at"].max() - df["created_at"].min()).days,
        df["category"].isna().sum(),
        closed["resolution_hours"].isna().sum()
    ]
})
quality.to_csv(OUT / "data_quality.csv", index=False)

# 2. Weekly incident volume
weekly = (
    df.set_index("created_at")
    .resample("W")["id"]
    .count()
    .reset_index(name="incident_count")
)
weekly.to_csv(OUT / "weekly_volume.csv", index=False)

# 3. Resolution times by category
resolution = (
    closed.groupby("category")["resolution_hours"]
    .agg(
        median_hours="median",
        p90_hours=lambda x: x.quantile(0.90)
    )
    .round(2)
    .reset_index()
)
resolution.to_csv(OUT / "resolution_times.csv", index=False)

# 4. Busiest ticket categories
categories = (
    df.groupby("category")
    .size()
    .reset_index(name="incident_count")
    .sort_values("incident_count", ascending=False)
)
categories.to_csv(OUT / "category_counts.csv", index=False)

# 5. Statistical trend check
# Exclude partial weeks at the start and end
full_weeks = weekly.iloc[1:-1]

trend = linregress(
    range(len(full_weeks)),
    full_weeks["incident_count"]
)

with open(OUT / "statistics.txt", "w") as f:
    f.write(f"Weekly trend slope: {trend.slope:.3f}\n")
    f.write(f"P-value: {trend.pvalue:.5f}\n")
    f.write(
        "The slope estimates the weekly change "
        "in ticket volume. The p-value helps assess "
        "whether the synthetic data shows evidence "
        "of a linear trend.\n"
    )

# 6. Weekly volume chart
plt.figure(figsize=(10, 5))
plt.plot(
    weekly["created_at"],
    weekly["incident_count"],
    marker="o"
)
plt.title("Weekly Incident Volume")
plt.xlabel("Week")
plt.ylabel("Number of tickets per week")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUT / "weekly_volume.png")
plt.close()

# 7. Resolution-time chart
groups = sorted(closed["category"].unique())
values = [
    closed.loc[
        closed["category"] == c,
        "resolution_hours"
    ].dropna()
    for c in groups
]

plt.figure(figsize=(10, 5))
plt.boxplot(values, tick_labels=groups, showfliers=False)
plt.title("Resolution Time by Category")
plt.xlabel("Ticket category")
plt.ylabel("Resolution time (hours)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(OUT / "resolution_times.png")
plt.close()

# 8. Category chart
plt.figure(figsize=(10, 5))
plt.barh(
    categories["category"],
    categories["incident_count"]
)
plt.gca().invert_yaxis()
plt.title("Busiest Ticket Categories")
plt.xlabel("Number of tickets")
plt.ylabel("Ticket category")
plt.tight_layout()
plt.savefig(OUT / "category_counts.png")
plt.close()

# 9. Check minimum requirements
if len(df) < 10000:
    raise ValueError("Dataset must contain at least 10000 records.")

if not (df["created_at"].max() - df["created_at"].min()).days >= 90:
    raise ValueError("Dataset must cover at least 90 days.")

if not df["category"].notna().all():
    raise ValueError("Missing ticket categories detected.")

if not closed["resolution_hours"].notna().all():
    raise ValueError("Missing resolution times detected.")

print("Analysis completed successfully!")
print("All basic data quality checks passed.")
print("Created 4 CSV files, 3 charts, and statistics.txt")
print("Results saved in:", OUT)
