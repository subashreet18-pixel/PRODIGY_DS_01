# ============================================================
# Prodigy Infotech Data Science Internship - Task 1
# World Bank Population Data Analysis
# ============================================================

# Step 1: Import the libraries we need
# pandas  → for reading and working with tabular data (like Excel)
# matplotlib → for creating charts and graphs
import pandas as pd
import matplotlib.pyplot as plt
import os

# ============================================================
# Step 2: Read the CSV file
# ============================================================

# The World Bank CSV has 4 rows of metadata at the top before the
# actual column headers appear, so we tell pandas to skip them.
df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_451027.csv",
    skiprows=4       # skip the 4 header/metadata rows
)

# Show the first 5 rows so we can see what the data looks like
print("=" * 60)
print("First 5 rows of the dataset:")
print("=" * 60)
print(df.head())
print()

# Show all column names so we know what years are available
print("Column names:")
print(df.columns.tolist())
print()

# ============================================================
# Step 3: Find the latest year that has population data
# ============================================================

# The dataset has one column per year (e.g. "1960", "1961", ...).
# Some of the most recent year columns may be empty (NaN), so we
# need to find the LAST year column that actually contains data.

# Identify all columns that look like a 4-digit year
year_columns = [col for col in df.columns if col.strip().isdigit()]

# Drop columns where ALL values are missing, then pick the last one
latest_year = df[year_columns].dropna(axis=1, how="all").columns[-1]

print(f"Latest year with data: {latest_year}")
print()

# ============================================================
# Step 4: Clean and prepare the data
# ============================================================

# Keep only the columns we care about:
#   "Country Name"  → name of the country / region
#   latest_year     → population for that year
df_clean = df[["Country Name", latest_year]].copy()

# Rename the year column to something friendlier
df_clean.rename(columns={latest_year: "Population"}, inplace=True)

# Remove rows where Population is missing (NaN)
df_clean.dropna(subset=["Population"], inplace=True)

# The World Bank data includes regional aggregates like
# "World", "Africa Eastern and Southern", etc.
# We filter those out by keeping only entries whose names
# do NOT appear in a known list of non-country aggregates.
aggregates = [
    "World", "IDA", "IBRD", "OECD", "Arab World",
    "Euro area", "European Union", "Fragile and conflict",
    "Heavily indebted", "High income", "Low income",
    "Lower middle income", "Upper middle income",
    "Middle income", "Low & middle income",
    "East Asia", "Europe", "Latin America", "Middle East",
    "North America", "South Asia", "Sub-Saharan",
    "Central Europe", "Pacific island", "Small states",
    "Africa Eastern", "Africa Western", "Caribbean small",
    "Other small", "Post-demographic",
    "Pre-demographic", "Early-demographic",
    "Late-demographic", "Least developed",
    "Low income", "Lower middle income",
    "Upper middle income", "Middle East & North Africa"
]

# Keep a row only if NONE of the aggregate keywords appear in its name
def is_country(name):
    return not any(keyword.lower() in name.lower() for keyword in aggregates)

df_clean = df_clean[df_clean["Country Name"].apply(is_country)]

# ============================================================
# Step 5: Get the Top 10 countries by population
# ============================================================

# Sort by Population in descending order and take the first 10 rows
top10 = df_clean.sort_values("Population", ascending=False).head(10)

print("Top 10 Countries by Population in", latest_year)
print("=" * 60)
# Format population numbers with commas for readability
print(top10.to_string(index=False,
                      formatters={"Population": lambda x: f"{int(x):,}"}))
print()

# ============================================================
# Step 6: Create the bar chart
# ============================================================

# Create a figure with a specific size (width=12 inches, height=7 inches)
fig, ax = plt.subplots(figsize=(12, 7))

# Draw the horizontal bars
# We use a list of colors to make the chart more visually appealing
colors = [
    "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
    "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"
]

bars = ax.bar(
    top10["Country Name"],   # x-axis: country names
    top10["Population"],     # y-axis: population values
    color=colors,            # one color per bar
    edgecolor="white",       # thin white border around each bar
    linewidth=0.8
)

# ============================================================
# Step 7: Add labels, title, and formatting
# ============================================================

# Chart title
ax.set_title(
    f"Top 10 Most Populous Countries ({latest_year})",
    fontsize=16,
    fontweight="bold",
    pad=15
)

# Axis labels
ax.set_xlabel("Country", fontsize=13, labelpad=10)
ax.set_ylabel("Population", fontsize=13, labelpad=10)

# Rotate x-axis country names so they don't overlap each other
plt.xticks(rotation=35, ha="right", fontsize=11)

# Format the y-axis to show values in Billions (e.g. 1.4B)
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f"{x/1e9:.1f}B")
)

# Add the exact population number on top of each bar
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,   # x position: centre of bar
        height + 1e7,                          # y position: just above the bar
        f"{height/1e9:.2f}B",                 # label text (e.g. "1.42B")
        ha="center", va="bottom",
        fontsize=9, fontweight="bold"
    )

# Add a light horizontal grid to make values easier to read
ax.yaxis.grid(True, linestyle="--", alpha=0.6)
ax.set_axisbelow(True)   # put grid lines behind the bars

# Add a small footnote with the data source
fig.text(
    0.99, 0.01,
    "Source: World Bank (SP.POP.TOTL)",
    ha="right", va="bottom",
    fontsize=8, color="gray"
)

# Adjust layout so nothing gets clipped
plt.tight_layout()

# ============================================================
# Step 8: Save the chart
# ============================================================

# Create the output folder if it doesn't already exist
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Build the full file path and save
output_path = os.path.join(output_folder, "population_bar_chart.png")
plt.savefig(output_path, dpi=150, bbox_inches="tight")

print(f"Chart saved to: {output_path}")

# Display the chart on screen (optional – works in Jupyter / local IDE)
plt.show()