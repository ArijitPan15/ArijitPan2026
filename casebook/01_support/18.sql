-- Task: Get the resolution percentage per priority to one decimal
-- Columns: ["priority","pct"]
-- Order: any
-- Sample: [["high",50.0],["low",50.0]]
-- Extended: [["high",50.0],["low",40.0]]

SELECT priority, round(100.0 * count(finish) / count(*), 1) AS pct
FROM tickets
GROUP BY priority;
