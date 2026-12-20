-- Task: Find batches averaging above one unit per minute
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[3],[5]]
-- Extended: [[2],[3],[5],[7]]

SELECT id
FROM batches
WHERE units > minutes;
