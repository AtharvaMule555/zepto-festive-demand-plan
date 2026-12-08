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

1. **Problem:** The first draft described a supplier delay as the reason for the stock risk, although the data contains no supplier-performance field. **Prompt change:** Added "Do not infer causes" and required the literal phrase "cause unknown" wherever the dataset does not establish a cause.
2. **Problem:** The first draft said commitments were "short" without naming the comparison benchmark. **Prompt change:** Added "name the benchmark for every comparison" and supplied the exact committed-versus-planned category totals.
3. **Problem:** The first draft implied a skewed demand shape based on the mean alone. **Prompt change:** Added the exact mean-minus-median shape-test result and instructed the draft to state plainly that no SKU is marked Review.

## (iii) Validation note

- **Title:** Zepto Festive Demand Plan — AI-assisted memo drafting
- **Sources:** The generated SQLite database, Part A SQL outputs, `sku_plan.csv`, `focus_weeks.csv`, and the calculated Focus Stats workbook values.
- **AI usage:** Drafting and editing prose only; no AI recomputation was used for the submitted figures.
- **Manual checks actually performed:** Confirmed table row counts; ran the SQL queries; ran `cross_check.py`; checked focus SKU IDs, category totals, hold-back gaps, cover probabilities, top-up total and shape flags against the assignment checkpoints.
- **Changes made:** Removed unsupported causal claims; replaced vague comparisons with committed-versus-planned figures; corrected the shape interpretation; added named owners and due dates.
- **Analysis limits:** Simulated weekly data cannot establish actual customer demand, intraday or store-level patterns, the cause of stock-outs, supplier capacity, or whether the normal approximation is valid beyond the observed sample.
