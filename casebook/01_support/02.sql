-- Task: Show the open high priority queue in arrival order with times
-- Columns: ["id","opened"]
-- Order: required
-- Sample: [[3,12],[5,20]]
-- Extended: [[3,12],[5,20],[11,62]]

SELECT id, opened
FROM tickets
WHERE priority = 'high' AND finish IS NULL
ORDER BY opened;
