# Data Visualization with Matplotlib & Seaborn

**InternCircle | Data Science & AI Internship | Project 02 | Beginner**

## Project Description
A Python data visualization project that explores the Seaborn **Tips** dataset
(restaurant bills and tips) and turns it into clear, honest charts. It is a
plain Python project, not a web application.

## Project Objectives
- Load, inspect and summarise a real dataset with Pandas.
- Choose the right chart type for each question.
- Build a histogram, box plot, scatter plot and correlation heatmap.
- Combine the four charts into a 2 x 2 dashboard saved at 150 DPI.
- Create a separate bar chart of the average tip per day.
- Use a consistent, colour-blind-friendly palette (no red/green pairing).
- Write one takeaway sentence for every main chart.

## Technologies Used
Python 3.10+, Pandas, NumPy (installed with Pandas), Matplotlib, Seaborn, VS Code.

## Dataset Description
Loaded with `sns.load_dataset("tips")`: **244 rows, 7 columns, no missing values.**

| Column | Type | Meaning |
|---|---|---|
| total_bill | numerical | Bill in USD |
| tip | numerical | Tip in USD |
| size | numerical | Number of people at the table |
| sex | categorical | Gender of the bill payer |
| smoker | categorical | Smoking party or not |
| day | categorical | Thur, Fri, Sat, Sun |
| time | categorical | Lunch or Dinner |

## Project Folder Structure
```
Project_02_Data_Visualization/
├── main.py
├── requirements.txt
├── README.md
└── outputs/
    ├── tips_overview.png
    └── average_tip_by_day.png
```

## Installation
1. Install Python 3.10 or newer from python.org.
2. Open the project folder in VS Code and open a terminal (`Ctrl + ~`).
3. (Recommended) create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
4. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
   The dataset is downloaded automatically by Seaborn on first run, so an
   internet connection is needed once.

## How to Run
```bash
python main.py
```
The program prints the dataset exploration, the correlation matrix and the
observations, saves both images to `outputs/`, then shows the charts.
Close the chart windows to end the program.

## Visualizations
| # | Chart | Question it answers | Details |
|---|---|---|---|
| 1 | Histogram | How are bills distributed? | `total_bill`, 20 bins |
| 2 | Box plot | Do tips differ by day? | Shows medians, quartiles and outliers per day |
| 3 | Scatter plot | Does a bigger bill mean a bigger tip? | Coloured by Lunch / Dinner, with legend |
| 4 | Correlation heatmap | Which numbers move together? | `select_dtypes('number').corr()`, annotated, Blues palette |

All four are combined in `outputs/tips_overview.png` (2 x 2 grid, 150 DPI).

### Bar Chart
`outputs/average_tip_by_day.png` shows the average tip for each day. The y-axis
starts at zero and each bar is labelled with its value.

## Key Findings and Observations
1. **Histogram:** 70% of bills fall between $10 and $25; the median bill is $17.80 and only 10 of 244 bills are above $40.
2. **Box plot:** Median tips are highest on Sunday ($3.15) and lowest on Thursday ($2.30); Saturday has the most high-tip outliers (up to $10).
3. **Scatter plot:** Tips rise with the bill (correlation 0.68), and dinner bills (average $20.80) are larger than lunch bills (average $17.17).
4. **Heatmap:** The strongest relationship is between `total_bill` and `tip` (0.68); `total_bill` and `size` follow at 0.60.
5. **Bar chart:** Sunday has the highest average tip ($3.26) and Friday the lowest ($2.73). Friday has only 19 records, so treat its average with care.

## Expected Output Files
- `outputs/tips_overview.png` - 2 x 2 dashboard
- `outputs/average_tip_by_day.png` - average tip per day
- Console output: dataset summary, correlation matrix and written observations
