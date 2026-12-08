-- EXPLAIN QUERY PLAN before CREATE INDEX:
-- id=2, parent=0, detail=SCAN weekly_sales
EXPLAIN QUERY PLAN SELECT * FROM weekly_sales WHERE sku_id = 13;

CREATE INDEX idx_ws_sku ON weekly_sales(sku_id);

-- EXPLAIN QUERY PLAN after CREATE INDEX:
-- id=3, parent=0, detail=SEARCH weekly_sales USING INDEX idx_ws_sku (sku_id=?)
EXPLAIN QUERY PLAN SELECT * FROM weekly_sales WHERE sku_id = 13;

-- sku_id is a suitable index key because SKU filters and joins can locate matching
-- weekly_sales rows directly instead of scanning the full sales table.
