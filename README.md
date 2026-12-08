# Zepto Festive Demand Plan — SQL, Python & Spreadsheet Stocking-Risk Review

This is the single-branch public submission for the simulated Zepto festive demand-planning assignment. All project artifacts are on `main`.

## Deliverables
- `generate_data.py` — exact deterministic SQLite generator (seed 2026).
- `zepto_festive.db` — generated SQLite database (materialized by the repository workflow).
- `verify.sql` — table counts and season check.
- `01_foundations.sql`–`06_index.sql` — all required SQL tasks.
- `sku_plan.csv` — 20-SKU clean-week plan export.
- `focus_weeks.csv` — 92 clean-week rows for the eight focus SKUs.
- `cross_check.py` and `python_check_output.txt` — independent Python reconciliation.
- `zepto_festive_demand_plan.xlsx` — Plan, Focus Weeks, Category View and Focus Stats sheets (materialized by workflow).
- `docs/decision_memo.md` — decision memo and limitations.
- `ai_log.md` — AI prompt, draft issues, prompt fixes and validation note.

## Verified checkpoints
- Database counts: 21 SKUs, 92 calendar weeks, 1,760 weekly sales rows, 20 committed orders.
- Focus list: SKU IDs 20, 6, 17, 13, 10, 11, 19 and 1.
- Category uplift: 2.0771, 3.0651, 1.4270 and 2.4028 for Dry Fruits & Gifting, Pooja & Decor, Snacks & Beverages and Sweets & Mithai respectively.
- Category planned vs committed weekly units: Dry Fruits 5,894 vs 6,090; Pooja 7,356 vs 7,030; Snacks 10,116 vs 10,250; Sweets 10,290 vs 9,800.
- Focus risk: three Covered, five Top-up needed; top-up total 2,117 units.
- Python result: ALL CHECKS PASSED.

## Rebuild
Run `python3 generate_data.py`, `python3 cross_check.py > python_check_output.txt`, and `python3 build_workbook.py`. The GitHub Actions workflow regenerates and commits the SQLite database and workbook on pushes to `main`.
