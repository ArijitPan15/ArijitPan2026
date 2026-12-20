-- Task: Report the two slowest requests, earlier arrival first on ties
-- Columns: ["id","ms"]
-- Order: required
-- Sample: [[4,700],[7,620]]
-- Extended: [[4,700],[7,620]]

SELECT id, ms
FROM requests
ORDER BY ms DESC, sec
LIMIT 2;
