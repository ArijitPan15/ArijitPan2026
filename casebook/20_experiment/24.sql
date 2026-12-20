-- Task: Calculate each variant's share of total purchase revenue to one decimal as a percentage
-- Columns: ["variant","pct"]
-- Order: any
-- Sample: [["A",21.7],["B",78.3]]
-- Extended: [["A",35.6],["B",64.4]]

SELECT variant, round(100.0 * sum(amount) / sum(sum(amount)) OVER (), 1) AS pct
FROM actions
JOIN members ON member = members.id
GROUP BY variant;
