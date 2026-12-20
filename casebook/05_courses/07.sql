-- Task: Calculate overall pass percentage by topic to one decimal
-- Columns: ["topic","pct"]
-- Order: any
-- Sample: [["API",40.0],["SQL",80.0]]
-- Extended: [["API",62.5],["SQL",71.4]]

SELECT topic, round(avg(points >= 60)*100, 1) AS pct
FROM attempts
GROUP BY topic;
