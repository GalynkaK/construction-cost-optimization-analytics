# ==========================================
# Construction Efficiency & Cost Variance Analysis
# Author: Halyna Karpinska
# Description:
# End-to-end analytics project using SQL, Python,
# and Power BI. This script performs cost analysis,
# anomaly detection, S-curve generation, and
# forecasting for construction projects.
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression

# ==========================================
# 1. DATABASE CONNECTION
# ==========================================
USER = "root"
PASSWORD = ""
HOST = "localhost"
DATABASE = "construction_db"

# Create connection string
connection_string = (
    f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}/{DATABASE}"
    if PASSWORD
    else f"mysql+pymysql://{USER}@{HOST}/{DATABASE}"
)

engine = create_engine(connection_string)

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

print("🚀 Connected to the database successfully!")

# ==========================================
# 2. LOAD DATA FROM MYSQL
# ==========================================
try:
    projects = pd.read_sql("SELECT * FROM projects", engine)
    estimates = pd.read_sql("SELECT * FROM estimates", engine)
    actual_costs = pd.read_sql("SELECT * FROM actual_costs", engine)
    timeline = pd.read_sql("SELECT * FROM timeline", engine)
    print("✅ Data loaded successfully!")
except Exception as e:
    print(f"❌ Error loading data: {e}")
    exit()

# ==========================================
# 3. DATA CLEANING & PREPARATION
# ==========================================
actual_costs["purchase_date"] = pd.to_datetime(
    actual_costs["purchase_date"]
)
actual_costs["total_cost"] = (
    actual_costs["quantity"] * actual_costs["unit_price"]
)

# ==========================================
# 4. BUDGET VS ACTUAL ANALYSIS
# ==========================================
actual_summary = (
    actual_costs.groupby("project_id")["total_cost"]
    .sum()
    .reset_index()
)

budget_vs_actual = projects.merge(
    actual_summary, on="project_id", how="left"
).fillna(0)

budget_vs_actual["cost_variance"] = (
    budget_vs_actual["total_cost"] - budget_vs_actual["budget"]
)

budget_vs_actual["variance_percent"] = (
    budget_vs_actual["cost_variance"]
    / budget_vs_actual["budget"]
    * 100
)

budget_vs_actual.to_csv(
    "data/budget_vs_actual.csv", index=False
)

print("📊 File saved: budget_vs_actual.csv")

# ==========================================
# 5. PRICE ANOMALY DETECTION
# Detect purchases exceeding planned prices by 20%
# ==========================================
price_comparison = estimates.merge(
    actual_costs,
    on=["project_id", "material"],
    how="inner",
    suffixes=("_planned", "_actual"),
)

price_comparison["price_variance_pct"] = (
    (price_comparison["unit_price"]
     - price_comparison["planned_unit_price"])
    / price_comparison["planned_unit_price"]
    * 100
)

price_anomalies = price_comparison[
    price_comparison["price_variance_pct"] > 20
]

price_anomalies.to_csv(
    "data/price_anomalies.csv", index=False
)

print("🚨 File saved: price_anomalies.csv")

# ==========================================
# 6. S-CURVE AND COST FORECASTING PER PROJECT
# ==========================================
s_curve_list = []
forecast_list = []

for project_id, group in actual_costs.groupby("project_id"):
    # Resample costs monthly
    monthly_costs = (
        group.resample("MS", on="purchase_date")["total_cost"]
        .sum()
        .reset_index()
    )

    if monthly_costs.empty:
        continue

    monthly_costs = monthly_costs.sort_values("purchase_date")
    monthly_costs["cumulative_cost"] = (
        monthly_costs["total_cost"].cumsum()
    )
    monthly_costs["month_index"] = range(len(monthly_costs))
    monthly_costs["project_id"] = project_id

    # Store S-curve data
    s_curve_list.append(monthly_costs)

    # Build forecast only if sufficient data exists
    if len(monthly_costs) > 1:
        X = monthly_costs[["month_index"]]
        y = monthly_costs["cumulative_cost"]

        model = LinearRegression()
        model.fit(X, y)

        # Forecast next 6 months
        future_index = pd.DataFrame({
            "month_index": range(
                len(monthly_costs),
                len(monthly_costs) + 6
            )
        })

        forecast_values = model.predict(future_index)

        forecast_df = pd.DataFrame({
            "project_id": project_id,
            "month_index": future_index["month_index"],
            "forecast_cost": forecast_values,
        })

    # Add forecast dates
last_date = monthly_costs["purchase_date"].max()

forecast_dates = pd.date_range(
    start=last_date + pd.DateOffset(months=1),
    periods=6,
    freq="MS"
)

forecast_df["purchase_date"] = forecast_dates
forecast_list.append(forecast_df)

# Combine results
s_curve_data = pd.concat(
    s_curve_list, ignore_index=True
)
cost_forecast = pd.concat(
    forecast_list, ignore_index=True
)

# Save outputs
s_curve_data.to_csv(
    "data/s_curve_data.csv", index=False
)
cost_forecast.to_csv(
    "data/cost_forecast.csv", index=False
)

print("📈 File saved: s_curve_data.csv")
print("📈 File saved: cost_forecast.csv")

# ==========================================
# 7. VISUALIZATION: S-CURVE & FORECAST
# ==========================================
plt.figure(figsize=(12, 7))

for project_id in s_curve_data["project_id"].unique():
    actual_proj = s_curve_data[
        s_curve_data["project_id"] == project_id
    ]
    forecast_proj = cost_forecast[
        cost_forecast["project_id"] == project_id
    ]

    plt.plot(
        actual_proj["month_index"],
        actual_proj["cumulative_cost"],
        marker="o",
        label=f"Actual Project {project_id}",
    )

    if not forecast_proj.empty:
        plt.plot(
            forecast_proj["month_index"],
            forecast_proj["forecast_cost"],
            linestyle="--",
            label=f"Forecast Project {project_id}",
        )

plt.title("Construction S-Curve & Cost Forecast by Project")
plt.xlabel("Months")
plt.ylabel("Cumulative Spending")
plt.legend()
plt.grid(True)

plt.savefig("data/s_curve_forecast.png")
plt.close()

print("🎨 Plot saved as data/s_curve_forecast.png")

# ==========================================
# 8. FINAL MESSAGE
# ==========================================
print("\n✅ Analysis completed successfully!")
print("📁 Generated files:")
print(" - budget_vs_actual.csv")
print(" - price_anomalies.csv")
print(" - s_curve_data.csv")
print(" - cost_forecast.csv")
print(" - s_curve_forecast.png")