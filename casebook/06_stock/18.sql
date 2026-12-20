-- Task: Show receipt and dispatch totals side by side for every moved item
-- Columns: ["item","inbound","outbound"]
-- Order: any
-- Sample: [[1,65,45],[2,9,4],[3,12,1]]
-- Extended: [[1,65,59],[2,9,4],[3,12,12],[5,12,0]]

SELECT item, sum(max(units, 0)) AS inbound, sum(max(-units, 0)) AS outbound
FROM moves
GROUP BY item;
