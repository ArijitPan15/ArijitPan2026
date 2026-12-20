-- Task: Report dispatch value as a percentage of receipts per moved item to one decimal
-- Columns: ["item","pct"]
-- Order: any
-- Sample: [[1,69.2],[2,44.4],[3,8.3]]
-- Extended: [[1,90.8],[2,44.4],[3,100.0],[5,0.0]]

SELECT item, round(100.0 * sum(max(-units, 0)) / nullif(sum(max(units, 0)), 0), 1) AS pct
FROM moves
GROUP BY item;
