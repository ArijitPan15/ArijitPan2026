-- Task: List contacts who joined on the last day of a month
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[6]]
-- Extended: [[4],[6]]

SELECT id
FROM contacts
WHERE date(joined, '+1 day') = date(joined, 'start of month', '+1 month');
