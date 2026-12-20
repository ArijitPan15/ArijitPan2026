-- Task: Find the value of all incoming stock by day with receipts
-- Columns: ["day","received"]
-- Order: any
-- Sample: [[1,730],[2,240],[5,240],[6,75]]
-- Extended: [[1,730],[2,240],[5,240],[6,75],[7,120]]

SELECT day, sum(units * cost) AS received
FROM moves
JOIN items ON item = items.id
WHERE units > 0
GROUP BY day;
