-- Task: Compute day by day running revenue for purchase days in chronological order
-- Columns: ["day","revenue"]
-- Order: required
-- Sample: [[0,80],[1,130],[2,160],[4,230]]
-- Extended: [[0,80],[1,150],[2,180],[4,250],[6,360],[7,450]]

SELECT day, sum(sum(amount)) OVER (ORDER BY day) AS revenue
FROM actions
WHERE event = 'buy'
GROUP BY day
ORDER BY day;
