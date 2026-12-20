-- Task: List valid single-night or two-night stays
-- Columns: ["id"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6],[8]]

SELECT id
FROM stays
WHERE cancelled = 0
  AND departure - arrival <= 2;
