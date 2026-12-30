import pandas as pd

df = pd.read_csv("taxis_cleaned.csv")
num = ["passengers", "distance", "fare", "tip", "total", "duration_min"]

stats = df[num].describe().round(2)
corr = df[num].corr().round(2)

# Outliers using the IQR rule
outliers = {}
for c in num[1:]:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers[c] = int(((df[c] < q1 - 1.5 * iqr) | (df[c] > q3 + 1.5 * iqr)).sum())

# Business questions
borough = df.groupby("pickup_borough")["total"].agg(["count", "mean", "sum"]).round(2).sort_values("sum", ascending=False)
payment = df.groupby("payment")[["total", "tip"]].mean().round(2)
hourly = df.groupby("hour").size()

report = f"""EDA REPORT: NYC Taxi Trips
Trips analysed: {len(df)}

Descriptive statistics:
{stats.to_string()}

Correlation:
{corr.to_string()}

Outlier counts (IQR rule): {outliers}

Q1. Which pickup borough earns the most?
{borough.to_string()}

Q2. How do total and tip differ by payment type?
{payment.to_string()}
Note: cash tips are usually not recorded, so do not read this as cash riders never tipping.

Q3. Busiest pickup hour: {hourly.idxmax()}:00 ({hourly.max()} trips)

Q4. Distance vs fare correlation: {corr.loc['distance', 'fare']}
"""
print(report)
open("eda_report.txt", "w").write(report)
