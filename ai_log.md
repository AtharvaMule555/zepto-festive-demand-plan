# AI-Assisted Workflow Log

## (i) Exact drafting prompt

### Task
Draft the Context, Insight and Recommendation sections of a concise decision memo for a simulated festive inventory-planning exercise.

### Context
Use only this verified table of numbers. Do not calculate or alter any number.
- Category committed vs planned weekly units: Dry Fruits & Gifting 6,090 vs 5,894; Pooja & Decor 7,030 vs 7,356; Snacks & Beverages 10,250 vs 10,116; Sweets & Mithai 9,800 vs 10,290.
- Stock-out incidence: Festive 22.50% (18/80 SKU-weeks); Regular 6.01% (101/1680 SKU-weeks).
- Focus SKU decisions: 20 Covered (probability 0.94); 6 Covered (0.84); 10 Covered (0.82); 17 Top-up 429; 13 Top-up 127; 11 Top-up 249; 19 Top-up 777; 1 Top-up 535. Total top-up 2,117 units.
- Hold-back category actual-versus-baseline gaps: Dry Fruits & Gifting -3.37%; Pooja & Decor -2.77%; Snacks & Beverages -1.15%; Sweets & Mithai +2.12%.
- Shape test: no focus SKU is Review; largest mean-minus-median gap is SKU 19 at about 0.43 times its standard deviation.

### Constraints
Use exact comparisons and name the benchmark for every comparison. Do not infer causes. Use the phrase "cause unknown" where a cause is not supported. Avoid hype. State that no SKU is marked Review. Do not recalculate figures. Limit the first four memo sections to 250 words combined.

### Format
Return only four labelled sections: Headline, Context, Insight, Recommendation. Recommendation bullets must start with a verb and include an owner role and due date.

## (ii) First-draft problems and prompt changes

1. **Problem:** The first memo draft recommended supplier follow-up but did not clearly say that the dataset cannot identify the cause of stock-outs. **Prompt change:** Added "Do not infer causes" and required the literal phrase "cause unknown" wherever a cause is not supported.
2. **Problem:** The first memo draft did not name the benchmark behind its category commitment statements. **Prompt change:** Added "name the benchmark for every comparison" and supplied the exact committed-versus-planned category totals.
3. **Problem:** The first memo draft did not report the shape-test outcome. **Prompt change:** Added the mean-minus-median check result and required the memo to state plainly that no SKU is marked Review.

## (iii) Validation note

- **Title:** Zepto Festive Demand Plan — AI-assisted memo drafting
- **Sources:** Generated SQLite database, Part A SQL outputs, `sku_plan.csv`, `focus_weeks.csv`, and Focus Stats workbook calculations.
- **AI usage:** Drafting and editing prose only; the numerical table was verified independently before drafting.
- **Manual checks actually performed:** Confirmed table counts; ran the SQL queries; ran `cross_check.py`; checked focus SKU IDs, category totals, hold-back gaps, cover probabilities, top-up total and shape flags against the assignment checkpoints.
- **Changes made:** Added the missing cause limitation; replaced vague commitment language with explicit committed-versus-planned totals; added the shape-test conclusion; made recommendation owners and due dates explicit.
- **Analysis limits:** Simulated weekly data cannot establish actual customer demand, intraday or store-level patterns, the cause of stock-outs, supplier capacity, or whether the normal approximation is valid beyond the observed sample.
