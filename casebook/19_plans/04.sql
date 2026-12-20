-- Task: Show completed membership lengths in months
-- Columns: ["id","duration"]
-- Order: any
-- Sample: [[1,3],[3,2],[5,2],[6,1]]
-- Extended: [[1,3],[3,2],[5,2],[6,1],[9,4]]

SELECT id, finish - start AS duration
FROM subs
WHERE finish IS NOT NULL;
