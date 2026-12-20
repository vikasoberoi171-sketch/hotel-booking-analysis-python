# 🏨 Hotel Booking & Revenue Analysis (Python — EDA Project)

> **Training Project — IICS Institute, New Delhi**  
> Built during my **Full Stack Data Scientist & MIS Training at IICS (Indian Institute of Computer Science)** to practice turning raw operational booking registers into clean datasets, KPI summaries, and actionable business insights using Python.

---

## 📌 Project Overview
Hotels often maintain branch-wise booking registers in spreadsheets where text formatting, missing billing amounts, and repeat-customer entries go unnoticed. In this project, I consolidated two branch registers (**35 bookings**, May–June 2024), audited data quality, cleaned the dataset with **Pandas**, and analyzed room-type revenue performance using **Matplotlib** and **Seaborn**.

### 🎯 Business Questions Answered
1. Which room category (**AC** vs **GEN**) drives total revenue and earns higher yield per room-night?
2. How does length of stay differ between AC and General-room guests?
3. Are there unbilled bookings (revenue leakage) or formatting inconsistencies that could distort MIS reports?
4. Which actionable pricing, upsell, and data-entry controls should management implement?

---

## 🛠️ Tech Stack & Skills Demonstrated
- **Language:** Python 3
- **Libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn`
- **Core Concepts:** Data Quality Auditing, Data Cleaning (`str.strip`, type parsing, missing-value flagging), KPI Aggregation, `groupby` & `pivot_table`, Exploratory Data Analysis (EDA), Business Storytelling

---

## 📊 Key KPIs & Findings

| Metric | Value |
|---|---|
| **Total Bookings Analyzed** | 35 ( across Branch A & Branch B ) |
| **Billed Bookings** | 33 *(2 bookings flagged with missing bill amount)* |
| **Total Billed Revenue** | ₹1,15,700 |
| **Average Length of Stay** | 11.2 nights |
| **Average Revenue per Booking** | ₹3,506 |
| **Overall Revenue per Room-Night** | ₹304 |

### 🔍 Core Insights
- **AC rooms drive revenue:** AC rooms generate **₹81,500 (70.4% of total revenue)** from 18 billed bookings, earning **₹431 per room-night** — **2.4× higher** than General rooms (**₹179 per room-night**).
- **Upsell opportunity on long stays:** General-room guests stay longer on average (**12.7 nights** vs **10.5 nights** for AC). Offering a discounted AC upgrade on 10+ night bookings can lift total room yield.
- **Revenue leakage caught in audit:** 2 General-room bookings (`BK110`, `BK114`, 6 nights each) had missing billing amounts and were isolated into an exceptions table for billing reconciliation.
- **Data hygiene issues fixed:** Trailing spaces in customer names and room labels (`'GEN '` vs `'GEN'`) were standardized so grouping and lookups don't split categories.

---

## 📈 Visualisations

### 1. Revenue & Yield by Room Type
![Room Type Revenue](chart_room_type_revenue.png)

### 2. Stay Duration vs Bill Amount
![Stay vs Amount](chart_stay_vs_amount.png)

### 3. Length of Stay Distribution
![Length of Stay](chart_length_of_stay.png)

### 4. Weekly Revenue Trend
![Weekly Revenue](chart_weekly_revenue.png)

---

## 📂 Repository Structure
```text
├── Hotel_Booking_Analysis.ipynb   # Executed Jupyter Notebook with full EDA & outputs
├── analysis.py                    # Standalone reproducible Python script
├── hotel_bookings_raw.csv         # Raw consolidated booking data (35 records)
├── hotel_bookings_clean.csv       # Cleaned dataset with derived KPI flags
├── chart_room_type_revenue.png    # Room-type revenue & per-night yield chart
├── chart_stay_vs_amount.png       # Stay length vs billed amount scatter plot
├── chart_length_of_stay.png       # Histogram of length of stay by room category
├── chart_weekly_revenue.png       # Weekly check-in revenue trend
└── README.md                      # Project documentation
```

---

## 🚀 How to Run Locally
```bash
pip install pandas numpy matplotlib seaborn
python analysis.py
```
Or open `Hotel_Booking_Analysis.ipynb` directly on GitHub or in Jupyter Notebook / VS Code.

---

## 👤 Author
**Vikas Singh** — *Aspiring Data Analyst & Data Scientist (Fresher)*  
- 🎓 Training: Full Stack Data Scientist & MIS Program — **IICS Institute, New Delhi**  
- 🔗 LinkedIn: [linkedin.com/in/vikas-singh-data](https://www.linkedin.com/in/vikas-singh-data/)  
- 📧 Email: vikasoberoi171@gmail.com
