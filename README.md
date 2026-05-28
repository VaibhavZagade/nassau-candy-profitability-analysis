# 🍫 Nassau Candy Distributor — Profitability Analysis

An end-to-end data analysis project examining the profitability of a candy distributor using **four tools**: Python, SQL, Power BI, and a live Streamlit web app. The goal was to identify which products and divisions drive profit, how concentrated that profit is, and where the business carries margin risk.

🔗 **Live Interactive Dashboard:** https://candy-profitability-dashboard.streamlit.app

---

## 📌 Project Overview

The business lacked clear visibility into which product lines and divisions were truly profitable. This project analyzes **10,194 order records** to answer key business questions and deliver actionable recommendations for pricing, product, and regional strategy.

To demonstrate versatility, the same business problem was solved four ways:

| Tool | Purpose |
|------|---------|
| **Python** (pandas, matplotlib, seaborn) | Data cleaning, analysis & visualization |
| **MySQL** | Business queries, window functions & insights |
| **Power BI** | Interactive 3-page dashboard |
| **Streamlit** | Live, interactive web application (deployed online) |

---

## 💼 Business Problem

- Which product lines deliver the highest gross margin?
- Are high-sales products actually profitable?
- How does profitability vary across divisions and regions?
- Which products represent margin risk and should be reviewed?

---

## 🔑 Key Findings

1. **Chocolate dominates** — the Chocolate division generates ~95% of total profit at a strong ~67% margin.
2. **Profit is highly concentrated** — about 5 Wonka Bar products generate ~94% of all profit (a textbook Pareto 80/20 pattern).
3. **The "Other" division is structurally weak** — lowest margin (~45%) across multiple products, suggesting a cost issue rather than one bad product.
4. **No volume–margin trade-off** — the bestsellers are also the most profitable, which is a healthy sign.
5. **Pacific and Atlantic regions lead** in profit; the Gulf region underperforms.
6. **Worst performers** — Fun Dip, Nerds, SweeTARTS, and Kazookles contribute almost no profit (Kazookles has a ~92% cost ratio) and are candidates for review or discontinuation.

---

## 🚀 Live Streamlit Dashboard

A fully interactive web app built with Streamlit and deployed on Streamlit Community Cloud.

🔗 **Try it live:** https://candy-profitability-dashboard.streamlit.app

**Four dashboard modules:**
- **Product Profitability** — margin leaderboard and profit contribution charts
- **Division Performance** — revenue vs profit comparison and margin by division
- **Cost vs Margin Diagnostics** — cost-sales scatter plot with margin risk flags
- **Profit Concentration** — Pareto chart and dependency indicators

**Four interactive filters:** date range selector, division filter, margin threshold slider, and product search — letting any business user explore the data themselves.

To run it locally:
```
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Power BI Dashboard Preview

### Page 1 — Executive Overview
![Overview](dashboard_overview.png)

### Page 2 — Profitability Analysis (Product Performance & Pareto)
![Profitability](dashboard_profitability.png)

### Page 3 — Pricing & Cost Efficiency Analysis
![Pricing](dashboard_pricing.png)

---

## 📈 Key Metrics (KPIs) Calculated

- **Gross Margin %** = Total Profit ÷ Total Sales × 100
- **Cost Ratio %** = Total Cost ÷ Total Sales × 100
- **Profit per Unit** = Total Profit ÷ Total Units
- **Revenue & Profit Contribution %** (for Pareto analysis)
- **Cumulative Profit %** (running total to visualize profit concentration)

---

## 💡 Recommendations

1. **Protect the Wonka Bar bestsellers** — secure supply and prioritize them in marketing; they are the profit engine.
2. **Review or discontinue the lowest-contributing products** to reduce inventory complexity.
3. **Investigate the "Other" division's low margin** via supplier cost renegotiation or repricing.
4. **Reduce over-dependency risk** by gradually diversifying the profitable product base.
5. **Grow the underperforming Gulf region** through targeted marketing or distribution review.
6. **Reprice high cost-ratio products** — small cost gains scale across thousands of orders.

---

## 🛠️ Tools & Techniques

- **Python:** pandas, NumPy, matplotlib, seaborn — data cleaning, univariate/bivariate/multivariate analysis, Pareto analysis
- **SQL (MySQL):** GROUP BY, HAVING, subqueries, window functions (SUM OVER), CASE WHEN — product, division, regional & cost diagnostics
- **Power BI:** DAX measures, interactive slicers, conditional formatting, Pareto chart, scatter analysis, matrix tables
- **Streamlit:** interactive web app with Plotly charts, multi-select filters, and live deployment on Streamlit Community Cloud

---

## 📁 Repository Contents

```
nassau-candy-profitability-analysis/
├── README.md
├── app.py                              # Streamlit web app
├── requirements.txt                    # libraries for the Streamlit app
├── Nassau Candy Distributor.csv        # dataset
├── Nassau_Candy_Python_Analysis.ipynb  # Python analysis
├── Nassau_Candy_SQLAnalysis.sql        # SQL analysis
├── dashboard_overview.png              # Power BI screenshot
├── dashboard_profitability.png         # Power BI screenshot
└── dashboard_pricing.png               # Power BI screenshot
```

---

## 👤 Author

**Vaibhav Zagade**
Data Analyst | Python · SQL · Power BI · Streamlit

---

*This project turns raw sales data into clear, actionable business decisions — demonstrating the same analysis across four industry-standard tools, including a live, deployed web application.*
