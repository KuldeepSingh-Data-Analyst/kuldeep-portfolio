# Portfolio Samples — Kuldeep Singh (Data Analyst)

Three ready-to-show projects. Each folder has: input data, script, and output report.
Upload these to GitHub (or Google Drive) and share the link in every proposal.

---

## Project 1 — Sales Analysis Report (`01-sales-analysis/`)

**Problem:** A retail business had 30 orders across 4 regions and 7 products in a plain CSV.
No idea which region/product actually makes money, and cancelled orders were mixed in.

**What I did:**
- Loaded and cleaned the data (excluded cancelled orders so revenue isn't overstated)
- Calculated revenue, units, average order value
- Broke revenue down by region, product, and month
- Wrote a plain-language report with 5 actionable insights

**Result:** A one-page report showing total revenue ₹62,320, South region as the top
performer (36.7%), Bluetooth Speaker as the top product (₹16,650), and a monthly trend.

**Files:** `sales_data.csv` → `analyze_sales.py` → `sales_report.md`

**Skills shown:** Python, data cleaning, aggregation, business reporting, insight writing

---

## Project 2 — Inventory Dashboard (`02-inventory-dashboard/`)

**Problem:** A small shop tracked 10 SKUs in a spreadsheet — no reorder alerts, no idea
how much money was sitting in stock, and stock-outs kept happening.

**What I did:**
- Built the inventory table with closing stock, status (OK / REORDER), and stock value
- Calculated total stock value (₹81,134) and flagged 3 items at reorder level
- Broke stock value down by category and identified slow movers
- Added recommendations: what to reorder now, what to discount

**Result:** A dashboard-ready dataset + KPI report — 3 items flagged for immediate reorder,
Electronics is 61.9% of stock value, Bluetooth Speaker is the highest-value item.

**Files:** `inventory_data.csv` → `dashboard_report.py` → `dashboard_report.md`

**Skills shown:** Excel/Power BI dashboard logic, KPI design, inventory analysis, recommendations

---

## Project 3 — Data Cleaning Script (`03-data-cleaning/`)

**Problem:** A customer CSV with 11 rows had: extra spaces, inconsistent capitals,
3 different date formats, currency with commas ("1,200"), duplicate rows, missing emails,
missing amounts, and a fake city ("YES") with a bad email.

**What I did:**
- Trimmed whitespace, standardised names to Title Case, cities to Title Case
- Normalised all dates to YYYY-MM-DD
- Converted "1,200" → 1200
- Removed duplicate records (11 rows → 10 clean rows)
- Flagged bad rows instead of silently deleting them (INVALID_EMAIL, MISSING_AMOUNT, BAD_DATE)
- Wrote a cleaning log documenting every change

**Result:** Clean CSV + change log — 1 duplicate removed, 3 rows flagged for follow-up.

**Files:** `messy_data.csv` → `clean_data.py` → `clean_data.csv` + `cleaning_log.md`

**Skills shown:** Python data cleaning, validation, flagging vs dropping, audit logging

---

## How to present these (for proposals)

For each project say in 2 lines:
> **Problem:** [1 line]
> **What I did:** [1 line]
> **Result:** [1 number]

Example:
> "A retail shop had sales data mixed with cancelled orders — I cleaned it, built a
> revenue breakdown by region/product, and delivered a 1-page report showing South is
> 36.7% of revenue. See sample: [link]"

---

## Next steps for you

1. Create a GitHub account → create repo `data-analyst-portfolio` → upload these 3 folders
2. Make the repo public and copy the link
3. Paste that link in: Upwork profile, Fiverr gig description, LinkedIn "Featured"
4. Optional: take screenshots of the reports and add them to the repo README
