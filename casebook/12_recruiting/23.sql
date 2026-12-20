-- Task: Calculate cumulative applications at each submission day in order
-- Columns: ["applied","total"]
-- Order: required
-- Sample: [[1,2],[2,3],[3,4],[5,5],[7,6]]
-- Extended: [[1,2],[2,3],[3,4],[5,5],[7,6],[10,7],[11,8]]

SELECT applied, sum(count(*)) OVER (ORDER BY applied) AS total
FROM applications
GROUP BY applied
ORDER BY applied;
