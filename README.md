# 🌙 Zippto Night Owl
## Late-Night Delivery Profitability & Experiment Analysis

### 📌 Project Overview
Zippto Night Owl is a data analytics project focused on understanding the profitability of late-night food delivery operations.

The project analyzes order behavior, revenue, delivery costs, store costs, city-level profitability, customer behavior, and a Free Delivery experiment to identify business opportunities and improve operational efficiency.

**Business Objective:** To determine whether late-night delivery operations are profitable and whether Free Delivery promotions improve business performance.

---

### 🎯 Key Objectives
- Analyze Night vs Day delivery performance.
- Evaluate city-wise contribution and profitability.
- Understand customer ordering and repeat behavior.
- Measure the impact of Free Delivery experiments.
- Identify cost drivers affecting night operations.
- Provide data-driven business recommendations.

---

### 🛠️ Tools & Technologies
- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Data Analysis
- Statistical Testing
- Bootstrap Confidence Intervals
- Power BI / Dashboard Visualization

---

### 📂 Project Structure

```text
zippto_night_owl/
│
├── data/
│   ├── cleaned_orders.csv
│   ├── customers.csv
│   ├── stores.csv
│   ├── riders.csv
│   ├── experiment_assignment.csv
│   ├── m2_night_day_summary.csv
│   ├── m2_city_summary.csv
│   ├── m4_experiment_summary.csv
│   ├── m4_contribution_summary.csv
│   └── m4_weekly_novelty.csv
│
├── app.py
├── m2_analysis.py
├── m4_experiment_analysis.py
├── final_business_insights.py
├── README.md
└── requirements.txt
```

---

### 📊 Key Business Findings

#### 1. Night vs Day Profitability

| Metric | Day | Night |
|---|---:|---:|
| Delivered Orders | 144,383 | 29,343 |
| Net Revenue | ₹19.74M | ₹3.25M |
| Contribution | ₹13.70M | -₹0.75M |
| Contribution per Order | ₹94.88 | -₹25.62 |

**Finding:** Night operations are currently loss-making after allocating store costs.

#### 2. City-wise Night Profitability

| City | Night Contribution per Order |
|---|---:|
| Bengaluru | -₹5.61 |
| Mumbai | -₹13.36 |
| Gurugram | -₹55.24 |
| Hyderabad | -₹56.49 |

**Finding:** Bengaluru and Mumbai show relatively better night contribution, while Gurugram and Hyderabad require operational improvement.

#### 3. Free Delivery Experiment

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned Users | 20,902 | 21,098 |
| Conversion Rate | 21.18% | 21.53% |
| Orders per Assigned User | 0.6501 | 0.7467 |
| Contribution per Assigned User (before store cost) | ₹38.44 | ₹25.71 |

**Finding:** Free Delivery increased delivered order frequency by 14.85%, but contribution per assigned user decreased by ₹12.73.

Conversion improvement was not statistically significant (p-value = 0.3773).

#### 4. Weekly Novelty Effect

Free Delivery order lift declined from +36.57% in the first