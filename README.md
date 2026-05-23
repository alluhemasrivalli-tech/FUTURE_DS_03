# 📣 Task 3 — Marketing Funnel & Conversion Performance Analysis
**Internship:** Data Science & Analytics | Future Interns  
**Track Code:** DS &nbsp;|&nbsp; **Repository:** FUTURE_DS_03

---

## 📌 Objective
Analyze marketing funnel data to identify:
- Conversion rates and drop-offs at each funnel stage (Lead → MQL → SQL → Opportunity → Customer)
- Best and worst performing channels by conversion rate, revenue, and ROAS
- Monthly trends in leads, conversions, and revenue
- Device, region, and age-group performance
- Cost Per Acquisition (CPA) and Return on Ad Spend (ROAS) by channel
- Actionable recommendations to improve lead-to-customer conversion

---

## 🗂️ Dataset
**Name:** Marketing Funnel Dataset  
**Period:** January 2023 – June 2024  
**Records:** 5,000 leads  
**Source:** Synthetically generated based on real B2B/B2C marketing funnel schemas (Kaggle-style)

| Column | Description |
|---|---|
| LeadID | Unique lead identifier |
| Date | Lead acquisition date |
| Channel | Traffic source (Organic, Paid, Social, etc.) |
| Campaign | Specific campaign name |
| Device | Mobile / Desktop / Tablet |
| Region | Geographic region |
| AgeGroup | Demographic segment |
| CostPerLead | Acquisition cost for this lead |
| Reached_MQL | 1 if lead became Marketing Qualified Lead |
| Reached_SQL | 1 if lead became Sales Qualified Lead |
| Reached_Opp | 1 if lead became an Opportunity |
| Converted | 1 if lead became a Customer |
| Revenue | Revenue generated (if converted) |
| TimeToConvert | Days from lead to customer |
| FunnelStage | Final stage reached |

---

## 🛠️ Tools & Libraries
- **Python 3.x**
- `pandas` — data manipulation & aggregation
- `numpy` — numerical operations
- `matplotlib` — all visualizations & dashboard
- `seaborn` — heatmaps & statistical plots

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/FUTURE_DS_03.git
cd FUTURE_DS_03

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn

# 3. Run the analysis
python funnel_analysis.py
```

All charts will be saved automatically in the `outputs/` folder.

---

## 📊 Key Performance Indicators

| KPI | Value |
|---|---|
| Total Leads | 5,000 |
| MQLs | 3,327 (66.5%) |
| SQLs | 1,777 (35.5%) |
| Opportunities | 862 (17.2%) |
| Converted Customers | 375 (7.5%) |
| Total Revenue | $887,619 |
| Total Ad Spend | $169,443 |
| ROAS | 5.24x |
| Avg Deal Size | $2,367 |
| Cost Per Acquisition | $452 |
| Avg Time to Convert | 47 days |

---

## 📉 Funnel Drop-off Summary

| Stage Transition | Drop-off Rate |
|---|---|
| Lead → MQL | 33.5% |
| MQL → SQL | 46.6% |
| SQL → Opportunity | 51.5% |
| Opportunity → Customer | 56.5% |

---

## 📋 Channel Performance Summary

| Channel | Conv Rate | Revenue | ROAS | CPA |
|---|---|---|---|---|
| Referral | 18.6% | $313,472 | 30.3x | $107 |
| Email Campaign | 10.4% | $140,634 | 21.6x | $110 |
| Organic Search | 8.9% | $278,989 | 7.9x | $278 |
| Direct | 10.1% | $53,937 | 13.8x | $139 |
| Paid Search | 4.1% | $73,934 | 1.1x | $1,595 |
| Social Media | 2.0% | $25,790 | 0.7x | $1,831 |
| Display Ads | 0.5% | $864 | 0.1x | $8,433 |

---

## 📊 Visualizations Generated

| File | Description |
|---|---|
| `01_funnel_overview.png` | Funnel volume by stage + drop-off rates bar chart |
| `02_channel_performance.png` | Revenue by channel + conversion rate comparison |
| `03_monthly_trends.png` | Monthly leads vs customers & revenue vs conv rate |
| `04_device_region_age.png` | Conversion by device, region, and age group |
| `05_roi_spend_efficiency.png` | Spend vs Revenue scatter (bubble) + CPA by channel |
| `06_channel_heatmap.png` | Heatmap of Conv Rate & ROAS across all channels |
| `07_funnel_dashboard.png` | Dark-theme executive KPI dashboard |

---

## 💡 Key Insights & Recommendations

1. **Referral** is the top-converting channel (18.6%, ROAS 30.3x) → invest in referral programs.
2. **Email Campaign** has strong ROI (21.6x ROAS, CPA $110) → expand email nurturing sequences.
3. **Display Ads** nearly zero conversion (0.5%, CPA $8,433) → pause and reallocate budget.
4. **Opportunity → Customer** has the worst drop-off (56.5%) → improve sales follow-up and closing process.
5. **Tablet** users convert best (11.2%) → optimize tablet landing pages and CTAs.
6. **Mobile** underperforms despite highest lead volume → fix mobile UX and page load speed.
7. **Paid Search & Social Media** show negative/break-even ROAS → review targeting and creatives urgently.

---

## 📁 Repository Structure

```
FUTURE_DS_03/
│
├── funnel_analysis.py          ← Main analysis script
├── marketing_funnel.csv        ← Dataset
├── README.md                   ← Project documentation
│
└── outputs/
    ├── 01_funnel_overview.png
    ├── 02_channel_performance.png
    ├── 03_monthly_trends.png
    ├── 04_device_region_age.png
    ├── 05_roi_spend_efficiency.png
    ├── 06_channel_heatmap.png
    └── 07_funnel_dashboard.png
```

---

## 👤 Author
**Internship Program:** Future Interns  
**Domain:** Data Science & Analytics  
**LinkedIn:** [Future Interns](https://www.linkedin.com/company/future-interns/)
