-- Task: Show production per hour per line rounded to one decimal using total time
-- Columns: ["line","hourly"]
-- Order: any
-- Sample: [["L1",65.2],["L2",76.0],["L3",53.3]]
-- Extended: [["L1",71.1],["L2",76.0],["L3",56.5]]

SELECT line, round(60.0 * sum(units) / sum(minutes), 1) AS hourly
FROM batches
GROUP BY line;
