-- Task: List unassigned ticket IDs in arrival order
-- Columns: ["id"]
-- Order: required
-- Sample: [[5]]
-- Extended: [[5],[10]]

SELECT id
FROM tickets
WHERE owner IS NULL
ORDER BY opened;
