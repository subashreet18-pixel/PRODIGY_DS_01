# 🌍 World Bank Population Analysis
### Prodigy Infotech Data Science Internship — Task 1

Exploratory data analysis of world population data sourced from the World Bank. This project reads, cleans, and visualizes population figures to identify the top 10 most populous countries for the latest available year.

---

## 📊 Output Preview

![Top 10 Countries by Population](output/population_bar_chart.png)

---

## 📁 Project Structure

```
task-01-population-analysis/
│
├── population_analysis.py                        # Main analysis script
├── API_SP.POP.TOTL_DS2_en_csv_v2_451027.csv     # World Bank dataset (download separately)
├── output/
│   └── population_bar_chart.png                  # Generated chart
└── README.md
```

---

## 🗂️ Dataset

| Field | Details |
|-------|---------|
| **Source** | [World Bank Open Data](https://data.worldbank.org/indicator/SP.POP.TOTL) |
| **Indicator** | SP.POP.TOTL — Population, Total |
| **Coverage** | All countries, 1960–present |
| **Format** | CSV (with 4 metadata rows at the top) |

> **Download:** Go to the link above → click **Download** → choose **CSV** → extract the ZIP and place the `API_SP.POP.TOTL_DS2_en_csv_v2_451027.csv` file in the project root.

---

## ⚙️ Setup & Installation

**1. Clone or download this repository**

```bash
git clone https://github.com/your-username/prodigy-ds-task01.git
cd prodigy-ds-task01
```

**2. Install the required Python libraries**

```bash
pip install pandas matplotlib
```

> Requires **Python 3.7+**. No virtual environment is mandatory, but recommended.

**3. Place the dataset** in the project root (same folder as `population_analysis.py`).

---

## ▶️ How to Run

```bash
python population_analysis.py
```

The script will:
- Print the first 5 rows of the dataset to the console
- Print the top 10 countries by population
- Save the bar chart to `output/population_bar_chart.png`
- Display the chart on screen (if running locally or in Jupyter)

---

## 🔍 What the Script Does — Step by Step

| Step | Description |
|------|-------------|
| **1** | Import `pandas` and `matplotlib` |
| **2** | Read the CSV using `skiprows=4` to skip World Bank metadata rows |
| **3** | Auto-detect the latest year column that contains actual data |
| **4** | Clean the data — drop NaN rows and filter out regional aggregates (e.g. "World", "High income") |
| **5** | Sort countries by population and select the top 10 |
| **6** | Plot a color-coded bar chart with population labels on each bar |
| **7** | Add title, axis labels, rotated x-tick labels, grid lines, and a source footnote |
| **8** | Create the `output/` folder automatically and save the chart as PNG |

---

## 📦 Dependencies

| Library | Version | Purpose |
|---------|---------|---------|
| `pandas` | ≥ 1.3 | Data reading, cleaning, filtering |
| `matplotlib` | ≥ 3.4 | Bar chart creation and styling |
| `os` | built-in | Folder creation for output |

---

## 📈 Sample Console Output

```
============================================================
First 5 rows of the dataset:
============================================================
  Country Name Country Code  ...        2022        2023
0        China          CHN  ...  1.41e+09    1.44e+09
1        India          IND  ...  1.39e+09    1.42e+09
2  United States  USA       ...  3.32e+08    3.34e+08
...

Latest year with data: 2023

Top 10 Countries by Population in 2023
============================================================
      Country Name    Population
             China 1,440,418,500
             India 1,421,277,218
     United States   338,531,619
         Indonesia   278,994,093
          Pakistan   225,310,177
            Brazil   218,612,747
           Nigeria   215,628,722
        Bangladesh   168,963,484
Russian Federation   148,004,810
            Mexico   132,867,460

Chart saved to: output/population_bar_chart.png
```

---

## 💡 Key Concepts Demonstrated

- **`pd.read_csv()` with `skiprows`** — handling real-world CSV files that have metadata headers
- **Dynamic column detection** — finding the latest non-empty year automatically instead of hardcoding it
- **Data filtering** — removing regional/income-group aggregates to keep only sovereign countries
- **`matplotlib` bar chart** — colors, data labels, axis formatting, grid lines, and `tight_layout`
- **`os.makedirs(exist_ok=True)`** — safely creating output directories

---

## 🤝 Acknowledgements

- **[World Bank Open Data](https://data.worldbank.org/)** for providing free, open population data
- **[Prodigy Infotech](https://prodigyinfotech.dev/)** for the internship task specification

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
