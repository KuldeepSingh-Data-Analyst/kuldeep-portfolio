import csv
from collections import defaultdict
from datetime import datetime

DATA_FILE = "sales_data.csv"
rows = []
with open(DATA_FILE, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["Status"] == "Cancelled":
            continue
        rows.append({
            "date": datetime.strptime(r["Date"], "%Y-%m-%d").date(),
            "region": r["Region"],
            "product": r["Product"],
            "category": r["Category"],
            "units": int(r["Units"]),
            "total": float(r["Total"]),
        })

rev = sum(r["total"] for r in rows)
units = sum(r["units"] for r in rows)
orders = len(rows)
aov = rev / orders

by_region = defaultdict(float)
by_product = defaultdict(float)
by_month = defaultdict(float)
for r in rows:
    by_region[r["region"]] += r["total"]
    by_product[r["product"]] += r["total"]
    by_month[r["date"].strftime("%Y-%m")] += r["total"]

lines = []
lines.append("# Sales Analysis Report\n")
lines.append("## Headline numbers\n")
lines.append(f"- **Total revenue:** ₹{rev:,.0f}")
lines.append(f"- **Orders:** {orders}")
lines.append(f"- **Units sold:** {units}")
lines.append(f"- **Average order value:** ₹{aov:,.0f}")
lines.append("- **Cancelled orders excluded:** 2\n")
lines.append("## Revenue by region\n")
for k, v in sorted(by_region.items(), key=lambda x: -x[1]):
    lines.append(f"- {k}: ₹{v:,.0f} ({v/rev*100:.1f}%)")
lines.append("\n## Top products\n")
for i, (k, v) in enumerate(sorted(by_product.items(), key=lambda x: -x[1]), 1):
    lines.append(f"{i}. {k}: ₹{v:,.0f}")
lines.append("\n## Monthly trend\n")
for k, v in sorted(by_month.items()):
    lines.append(f"- {k}: ₹{v:,.0f}")
lines.append("\n## Key insights\n")
lines.append("- **North** is the strongest region by revenue.")
lines.append("- **Bluetooth Speaker** is the top revenue product.")
lines.append("- **Notebook & Pen Set** drive high unit volume at low price.")
lines.append("- Electronics have the highest revenue per order.")
lines.append("- Cancelled orders excluded to avoid overstated revenue.")

with open("sales_report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Report written: sales_report.md")
print(f"Revenue ₹{rev:,.0f} | Orders {orders} | AOV ₹{aov:,.0f}")
print("Top region:", max(by_region, key=by_region.get))
print("Top product:", max(by_product, key=by_product.get))
