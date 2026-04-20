# 🚚 Supply Chain & Logistics Analytics 

## 📌 Overview

This project analyzes logistics and supply chain data to evaluate delivery performance, vendor efficiency, and operational trends. It integrates data processing, SQL-based analysis, and interactive dashboards to provide actionable business insights.

---

## 🎯 Objectives

* Analyze delivery delays and on-time performance
* Evaluate vendor efficiency
* Identify patterns in logistics operations
* Provide data-driven recommendations for process improvement

---

## 🛠 Tech Stack

* **Python** (Pandas, NumPy) – Data cleaning & preprocessing
* **SQL** – Data querying and analysis
* **Power BI** – Interactive dashboard and visualization
* **Excel/CSV** – Data storage

---

## 📂 Project Structure

```
supply-chain-analytics/
│
├── data/
│   └── logistics_data.csv
│
├── src/
│   ├── data_processing.py
│   ├── eda.py
│   ├── model.py
│
├── sql/
│   └── queries.sql
│
├── dashboard/
│   └── supply_chain_dashboard.pbix
│
├── main.py
└── README.md
```

---

## ⚙️ Features

* 📊 Delivery delay analysis
* 📦 Vendor performance tracking
* 🚛 Route efficiency analysis (Distance vs Delay)
* 📈 Inventory insights
* 🔍 Interactive filters (Vendor, Date)
* 🤖 Optional ML-based delay prediction

---

## 📊 Dashboard Insights

* Average delivery delay across vendors
* On-time delivery percentage
* Vendor-wise performance comparison
* Relationship between distance and delay
* Inventory level trends

---

## 🧠 SQL Analysis

```sql
-- Avg delay per vendor
SELECT Vendor, AVG(DATEDIFF(Delivery_Date, Expected_Date)) 
FROM logistics_data
GROUP BY Vendor;

-- On-time delivery %
SELECT 
(SUM(CASE WHEN Delivery_Date <= Expected_Date THEN 1 ELSE 0 END) * 100.0 / COUNT(*))
FROM logistics_data;

-- High delay orders
SELECT * FROM logistics_data
WHERE DATEDIFF(Delivery_Date, Expected_Date) > 2;

-- Best performing vendor
SELECT Vendor
FROM logistics_data
GROUP BY Vendor
ORDER BY AVG(DATEDIFF(Delivery_Date, Expected_Date)) ASC
LIMIT 1;
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run Python analysis

```
python main.py
```

### 3. Open Dashboard

* Open `.pbix` file in Power BI
* Interact with filters and visuals

---

## 📸 Dashboard Preview

*(Add screenshots here after building dashboard)*

---

## 💡 Key Insights

* Certain vendors show higher delivery delays, indicating inefficiencies
* Longer distances do not always result in delays
* Inventory levels impact delivery performance
* Data-driven decisions can optimize logistics operations

---

## 🚀 Future Improvements

* Real-time data integration
* Advanced ML models for delay prediction
* Geo-mapping of delivery routes
* Deployment using Streamlit

-
---
