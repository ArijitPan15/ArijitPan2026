-- Task: Calculate cumulative listening seconds at the end of each active day in day order
-- Columns: ["day","elapsed"]
-- Order: required
-- Sample: [[1,385],[2,755],[3,955],[4,1295]]
-- Extended: [[1,385],[2,755],[3,955],[4,1295],[5,1724],[6,1869]]

SELECT day, sum(sum(seconds)) OVER (ORDER BY day) AS elapsed
FROM plays
GROUP BY day
ORDER BY day;
