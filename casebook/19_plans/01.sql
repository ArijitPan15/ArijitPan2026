-- Task: Find open subscriptions at the end of the sample
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4],[7]]
-- Extended: [[2],[4],[7],[8],[10]]

SELECT id
FROM subs
WHERE finish IS NULL;
