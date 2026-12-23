<img width="1672" height="941" alt="image" src="https://github.com/user-attachments/assets/049edba1-2194-4116-9f6c-777bd4360779" />

# 🌙 Zippto Night Owl
## Late-Night Delivery Profitability & Experiment Analysis

<p align="center">
  <strong>Understanding the Economics of Night-Time Food Delivery</strong>
</p>

---

## 📌 Project Overview

Zippto Night Owl is a Data Analytics project that investigates whether late-night food delivery operations are profitable.

The project analyzes order performance, revenue, delivery costs, store costs, city-level profitability, customer behaviour, and Free Delivery experiments.

**Business Objective:** Identify the reasons behind late-night losses and recommend data-driven improvements.

---

## 🎯 Key Objectives

- Compare Night vs Day delivery performance.
- Analyze city-wise profitability.
- Understand customer repeat behaviour.
- Evaluate Free Delivery experiment performance.
- Identify major operational cost drivers.
- Provide actionable business recommendations.

---

## 🛠️ Tools & Technologies

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Statistical Testing
- Bootstrap Confidence Intervals
- Data Visualization

---

## 📊 Key Business Findings

### 1. Night vs Day Profitability

| Metric | Day | Night |
|---|---:|---:|
| Delivered Orders | 144,383 | 29,343 |
| Net Revenue | ₹19.74M | ₹3.25M |
| Contribution | ₹13.70M | -₹0.75M |
| Contribution per Order | ₹94.88 | -₹25.62 |

**Insight:** Night operations are loss-making after allocating store costs.

### 2. City-wise Night Profitability

| City | Night Contribution per Order |
|---|---:|
| Bengaluru | -₹5.61 |
| Mumbai | -₹13.36 |
| Gurugram | -₹55.24 |
| Hyderabad | -₹56.49 |

**Insight:** Bengaluru and Mumbai perform relatively better, while Gurugram and Hyderabad need cost optimization.

### 3. Free Delivery Experiment

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned Users | 20,902 | 21,098 |
| Conversion Rate | 21.18% | 21.53% |
| Contribution per Assigned User | ₹38.44 | ₹25.71 |

**Insight:** Free Delivery increased order frequency, but contribution per assigned user decreased.

Conversion improvement was not statistically significant (p-value = 0.3773).

### 4. Weekly Novelty Effect

The experiment analysis also examines how Free Delivery performance changes over time and whether the initial lift is sustained.

---

## 📁 Repository Contents

This repository contains:

- `README.md` – Project overview and findings.
- `requirements.txt` – Python dependencies.
- `m2_analysis.py` – Night vs Day and city profitability analysis.
- `m4_experiment_analysis.py` – Experiment analysis.
- `final_business_insights.py` – Final business insights.
- `check_*.py` – Data quality and validation scripts.
- `m2_city_summary.csv` – City-level summary.
- `m2_night_day_summary.csv` – Night vs Day summary.
- `m3_experiment_summary.csv` – Experiment summary.
- `m4_contribution_summary.csv` – Contribution analysis.
- `m4_experiment_summary.csv` – Experiment results.
- `m4_weekly_novelty.csv` – Weekly experiment analysis.
- `q12_experiment_results.csv` – Experiment results.
- `q2_net_gmv_by_city.csv` – City-wise net GMV.
- `Zippto_Night_Owl_Report_Cleaned_v2.docx` – Project report.

---


## 🎥 Zippto Night Owl – Dashboard Demo

<video src="./Video%20Project.mp4" controls width="100%">
</video>
[▶ Watch Zippto Night Owl Dashboard Demo](https://github.com/dharshini070-cloud/zippto-night-owl/blob/main/Video%20Project.mp4)
---

## 💡 Business Recommendations

1. Optimize night-time delivery costs.
2. Review store allocation and operating expenses.
3. Focus on improving profitability in Hyderabad and Gurugram.
4. Evaluate Free Delivery promotions based on contribution, not order volume alone.
5. Monitor weekly experiment performance before scaling promotions.

---
## 📄 Project Report

[📥 Download Zippto Night Owl – Full Project Report](https://github.com/dharshinia070-cloud/zippto-night-owl/blob/main/Zippto_Night_Owl_Report_Cleaned_v2.docx)

---

## 🚀 Future Improvements

- Publish an interactive Streamlit dashboard.
- Add city-level operational monitoring.
- Improve delivery cost optimization.
- Track customer retention and repeat orders.
- Monitor experiment performance over time.

---

## 👩‍💻 Author

**Dharshini A**

Data Analytics Project | Zippto Night Owl

---

⭐ If you find this project interesting, feel free to explore the repository!
