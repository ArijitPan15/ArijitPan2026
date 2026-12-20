-- Task: Report closed ticket turnaround from shortest to longest, then by ID
-- Columns: ["id","minutes"]
-- Order: required
-- Sample: [[6,6],[2,30],[1,33],[7,52]]
-- Extended: [[6,6],[9,17],[2,30],[1,33],[7,52]]

SELECT id, finish - opened AS minutes
FROM tickets
WHERE finish IS NOT NULL
ORDER BY minutes, id;
