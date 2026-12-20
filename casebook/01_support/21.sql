-- Task: Count tickets active at minute 25 including unanswered ones
-- Columns: ["active"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6]]

SELECT count(*) AS active
FROM tickets
WHERE opened <= 25 AND (finish IS NULL OR finish > 25);
