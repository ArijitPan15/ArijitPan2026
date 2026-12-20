-- Task: Report the range of scores within each topic
-- Columns: ["topic","spread"]
-- Order: any
-- Sample: [["API",54],["SQL",43]]
-- Extended: [["API",58],["SQL",52]]

SELECT topic, max(points)-min(points) AS spread
FROM attempts
GROUP BY topic;
