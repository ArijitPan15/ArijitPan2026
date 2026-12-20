-- Task: Return the next due active loan, earliest ID breaking a tie, ignoring overdue loans
-- Columns: ["id","due"]
-- Order: required
-- Sample: [[7,56]]
-- Extended: [[7,56]]

SELECT id, due
FROM loans
WHERE returned IS NULL
  AND due >= 50
ORDER BY due, id
LIMIT 1;
