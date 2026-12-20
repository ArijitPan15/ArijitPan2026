-- Task: Find overdue open loans and days overdue
-- Columns: ["id","days_late"]
-- Order: any
-- Sample: [[4,15],[5,7]]
-- Extended: [[4,15],[5,7],[9,19]]

SELECT id, 50 - due AS days_late
FROM loans
WHERE returned IS NULL
  AND due < 50;
