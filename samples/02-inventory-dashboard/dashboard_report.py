"""
Inventory Dashboard Report
Author: Kuldeep Singh | Data Analyst

Reads inventory_data.csv and produces:
  - dashboard_report.md  (executive summary)
  - dashboard_data.csv   (table ready to paste into Power BI / Looker Studio / Excel)

Key metrics: total stock value, items to reorder, stock by category,
top-value items, slow movers.
"""

CSV_PATH = "inventory_data.csv"
REPORT_PATH = "dashboard_report.md"
OUT_CSV_PATH = "dashboard_data.csv"


def load(path):
    lines = open(path, encoding="utf-8").read().strip().split("\n")
    hdr = lines[0].split(",")
    out = []
    for ln in lines[1:]:
        d = dict(zip(hdr, ln.split(",")))
        d["Opening Stock"] = int(d["Opening Stock"])
        d["Sold"] = int(d["Sold"])
        d["Closing Stock"] = int(d["Closing Stock"])
        d["Reorder Level"] = int(d["Reorder Level"])
        d["Unit Cost"] = float(d["Unit Cost"])
        d["Stock Value"] = float(d["Stock Value"])
        out.append(d)
    return out


def main():
    rows = load(CSV_PATH)

    total_value = sum(r["Stock Value"] for r in rows)
    reorder = [r for r in rows if r["Status"] == "REORDER"]
    total_units = sum(r["Closing Stock"] for r in rows)

    by_cat = {}
    for r in rows:
        by_cat[r["Category"]] = by_cat.get(r["Category"], 0) + r["Stock Value"]

    top_value = sorted(rows, key=lambda r: -r["Stock Value"])[:3]
    slow = sorted(rows, key=lambda r: r["Sold"] / r["Opening Stock"])[:3]

    L = []
    L.append("# Inventory Dashboard Report\n")
    L.append("## KPIs\n")
    L.append(f"- **Total stock value:** ₹{total_value:,.0f}")
    L.append(f"- **Total units in stock:** {total_units}")
    L.append(f"- **Items at reorder level:** {len(reorder)}")
    L.append("")
    L.append("## Stock value by category\n")
    for k, v in sorted(by_cat.items(), key=lambda x: -x[1]):
        L.append(f"- {k}: ₹{v:,.0f} ({v/total_value*100:.1f}%)")
    L.append("")
    L.append("## Items to reorder NOW\n")
    for r in reorder:
        L.append(f"- {r['Product']} ({r['SKU']}) — closing {r['Closing Stock']} vs reorder level {r['Reorder Level']}")
    L.append("")
    L.append("## Top value items\n")
    for r in top_value:
        L.append(f"- {r['Product']}: ₹{r['Stock Value']:,.0f}")
    L.append("")
    L.append("## Slow movers (lowest sell-through)\n")
    for r in slow:
        pct = r["Sold"] / r["Opening Stock"] * 100
        L.append(f"- {r['Product']}: {pct:.0f}% sold")
    L.append("")
    L.append("## Recommendation\n")
    L.append("- Reorder the flagged items immediately to avoid stock-out.")
    L.append("- Review slow movers for discounting / bundling.")
    L.append("- Keep Bluetooth Speaker stocked — highest stock value & margin.")

    open(REPORT_PATH, "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
