-- Task: Count copies on loan at the end of day 25
-- Columns: ["borrowed"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[3]]

SELECT count(*) AS borrowed
FROM loans
WHERE start <= 25 AND coalesce(returned, 51) > 25;
