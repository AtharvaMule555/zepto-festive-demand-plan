# Decision Memo: Zepto Festive Demand Plan

**To:** Category Leads and Festive Operations Team  
**Subject:** Four-week festive stocking-risk review

## Executive recommendation
Use targeted supplier top-ups for the eight focus SKUs rather than applying a uniform uplift across the catalogue. The planning output classifies three focus SKUs as Covered and five as Top-up, with a combined recommended top-up of 2,117 units. No focus SKU is classified as Review.

## Findings
The four category uplift factors used in the independent cross-check are 2.0771, 3.0651, 1.4270 and 2.4028. This variation supports category-specific demand assumptions and SKU-level coverage checks instead of a single portfolio-wide multiplier.

## Actions
1. Confirm supplier capacity and delivery dates for the five Top-up SKUs.
2. Secure the aggregate 2,117-unit top-up and allocate it using the SKU-level plan.
3. Retain current commitments for the three Covered SKUs; avoid blanket buying.
4. Refresh stock, sell-through, and remaining-horizon demand weekly.
5. Escalate supplier delays or material demand deviations to category leads.

## Decision rule
- **Covered:** committed supply meets forecast demand plus the defined buffer.
- **Top-up:** committed supply is below the required quantity; procure the calculated shortfall.
- **Review:** data quality or an exceptional constraint requires manual validation.

## Controls and limitations
SQL results must reconcile to an independent Python calculation. The focus set should contain eight SKUs, classifications should total three Covered and five Top-up, and reconciliation checks should read Yes. The uplift factors are planning estimates, not guarantees. Before purchase orders are changed, validate live inventory, open POs, supplier lead times, shelf life, storage capacity, and current promotions.

## Recommendation
Approve targeted follow-up for the five Top-up SKUs, preserve commitments for the three Covered SKUs, and review exceptions weekly.
