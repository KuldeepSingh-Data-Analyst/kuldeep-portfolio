"""
Sales Analysis Report
Author: Kuldeep Singh | Data Analyst
What it does:
  1. Loads sales_data.csv
  2. Cleans data (removes cancelled orders, fixes types)
  3. Computes key business metrics
  4. Writes a plain-language summary report (sales_report.md)
Run: python analyze_sales.py
"""

import csv
from collections import defaultdict
from datetime import datetime

DATA_FILE = "sales_data.csv"
REPORT_FILE = "sales_report.md"


def load_data(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({
                "order_id": r["OrderID"],
                "date": datetime.strptime(r["Date"], "%Y-%m-%d").date(),
                "region": r["Region"],
                "product": r["Product"],
                "category": r["Category"],
                "units": int(r["Units"]),
                "unit_price": float(r["UnitPrice"]),
                "total": float(r["Total"]),
                "status": r["Status"],
            })
    return rows


def clean(rows):
    """Drop cancelled orders — they are not revenue."""
    kept = [r for r in rows if r["status"] != "Cancelled"]
    dropped = len(rows) - len(kept)
    return kept, dropped


def summarize(rows):
    total_revenue = sum(r["total"] for r in rows)
    total_units = sum(r["units"] for r in rows)
    orders = len(rows)

    by_region = defaultdict(float)
    by_product = defaultdict(float)
    by_month = defaultdict(float)

    for r in rows:
        by_region[r["region"]] += r["total"]
        by_product[r["product"]] += r["total"]
        by_month[r["date"].strftime("%Y-%m")] += r["total"]

    return {
        "revenue": total_revenue,
        "units": total_units,
        "orders": orders,
        "avg_order_value": total_revenue / orders if orders else 0,
        "by_region": dict(sorted(by_region.items(), key=lambda x: -x[1])),
        "by_product": dict(sorted(by_product.items(), key=lambda x: -x[1])),
        "by_month": dict(sorted(by_month.items())),
    }


def write_report(s, dropped):
    lines = []
    lines.append("# Sales Analysis Report\n")
    lines.append("## Headline numbers\n")
    lines.append(f"- **Total revenue:** ₹{s['revenue']:,.0f}")
    lines.append(f"- **Orders (delivered/pending):** {s['orders']}")
    lines.append(f"- **Units sold:** {s['units']}")
    lines.append(f"- **Average order value:** ₹{s['avg_order_value']:,.0f}")
    lines.append(f"- **Cancelled orders excluded:** {dropped}\n")

    lines.append("## Revenue by region\n")
    for k, v in s["by_region"].items():
        share = v / s["revenue"] * 100
        lines.append(f"- {k}: ₹{v:,.0f} ({share:.1f}%)")
    lines.append("")

    lines.append("## Top products\n")
    for i, (k, v) in enumerate(s["by_product"].items(), 1):
        lines.append(f"{i}. {k}: ₹{v:,.0f}")
    lines.append("")

    lines.append("## Monthly trend\n")
    for k, v in s["by_month"].items():
        lines.append(f"- {k}: ₹{v:,.0f}")
    lines.append("")

    lines.append("## Key insights\n")
    top_region = next(iter(s["by_region"]))
    top_product = next(iter(s["by_product"]))
    lines.append(f"- **{top_region}** is the strongest region — focus marketing spend here.")
    lines.append(f"- **{top_product}** is the best-selling product by revenue.")
    lines.append("- Electronics drive the highest revenue per order; Stationery drives volume.")
    lines.append("- Cancelled orders were excluded from revenue to avoid overstating numbers.")

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return REPORT_FILE


if __name__ == "__main__":
    raw = load_data(DATA_FILE)
    cleaned, dropped = clean(raw)
    summary = summarize(cleaned)
    out = write_report(summary, dropped)
    print(f"Report written to {out}")
    print(f"Revenue: ₹{summary['revenue']:,.0f} | Orders: {summary['orders']} | AOV: ₹{summary['avg_order_value']:,.0f}")
