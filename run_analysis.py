"""Run every SQL query, save results and charts, and write an insights summary.

Usage:  python run_analysis.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.db import SQL_DIR, connect, run_sql

REPORTS = Path(__file__).resolve().parent / "reports"


def main():
    REPORTS.mkdir(exist_ok=True)
    con = connect()
    res = {}
    for f in sorted(SQL_DIR.glob("*.sql")):
        res[f.stem] = df = run_sql(con, f.stem)
        df.to_csv(REPORTS / f"{f.stem}.csv", index=False)
        print(f"{f.stem}: {len(df)} rows")

    # Charts
    m = res["05_monthly_trend"]
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.plot(m["month"], m["revenue"] / 1e3, alpha=0.4, label="Monthly revenue")
    ax.plot(m["month"], m["revenue_3m_avg"] / 1e3, lw=2, label="3-month average")
    ax.set_ylabel("Revenue ($K)")
    ax.set_title("Monthly revenue, 2009-2012")
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORTS / "monthly_revenue.png", dpi=110)

    c = res["03_category_margin"].sort_values("profit")
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.barh(c["product_sub_category"], c["profit"] / 1e3, color=["#c0392b" if p < 0 else "#3b6fb6" for p in c["profit"]])
    ax.set_xlabel("Profit ($K)")
    ax.set_title("Profit by sub-category (red = loss-making)")
    fig.tight_layout()
    fig.savefig(REPORTS / "subcategory_profit.png", dpi=110)

    p = res["02_province_performance"]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(p["revenue"] / 1e6, p["margin_pct"], s=60, color="#3b6fb6")
    for _, r in p.iterrows():
        ax.annotate(r["province"], (r["revenue"] / 1e6, r["margin_pct"]), fontsize=8, xytext=(4, 2), textcoords="offset points")
    ax.set_xlabel("Revenue ($M)")
    ax.set_ylabel("Profit margin (%)")
    ax.set_title("Provinces: size vs. profitability")
    fig.tight_layout()
    fig.savefig(REPORTS / "province_margin.png", dpi=110)


if __name__ == "__main__":
    main()
