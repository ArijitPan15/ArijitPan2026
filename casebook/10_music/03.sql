-- Task: Find play IDs skipped in under ten seconds
-- Columns: ["id"]
-- Order: any
-- Sample: [[8]]
-- Extended: [[8],[12]]

SELECT id
FROM plays
WHERE seconds < 10;
