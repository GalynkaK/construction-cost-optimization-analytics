# 🏗️ Construction Cost Optimization & Forecasting Analytics

## 📊 Project Overview

This project analyzes construction project costs, identifies inefficiencies, and forecasts future spending using SQL, Python, and Power BI.

The goal is to provide actionable insights into:

* Budget vs actual performance
* Cost overruns and savings
* Price anomalies
* Future cost trends (S-curve forecasting)

---

## 🛠️ Tech Stack

* **SQL (MySQL)** – data extraction & transformation
* **Python (Pandas, Scikit-learn)** – data processing & forecasting
* **Power BI** – interactive dashboards & visualization

---

## 📈 Key Features

### 🔹 Budget vs Actual Analysis

* Calculates cost variance and variance %
* Highlights overspending projects

### 🔹 Price Anomaly Detection

* Identifies materials exceeding planned price by >20%
* Flags potential inefficiencies 🚨

### 🔹 S-Curve & Forecasting

* Visualizes cumulative spending over time
* Applies linear regression to forecast future costs
* Compares actual vs predicted trends

---

## 📊 Dashboard Preview

### 🔹 Overview Dashboard

![Dashboard](images/dashboard.png)

### 🔹 S-Curve Forecast

![S-Curve](images/s_curve.png)

---

## 📁 Data Pipeline

1. Data extracted from MySQL database
2. Processed in Python:

   * Cleaning
   * Aggregation
   * Feature engineering
3. Forecast generated using Linear Regression
4. Exported to CSV
5. Visualized in Power BI

---

## 🔍 Key Insights

* Some projects exceed budget significantly, indicating cost control issues
* Price anomalies highlight supplier inefficiencies
* Forecasting reveals future budget risks and trends

---

## 🚀 How to Run

1. Clone repository
2. Run Python script:

```bash
python construction_analysis.py
```

3. Open Power BI file (`.pbix`)
4. Refresh data

---

## 👩‍💻 Author

**Halyna Karpinska**
Aspiring Data Analyst

---