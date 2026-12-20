-- Task: Show all rooms with beds for three or more people
-- Columns: ["id","beds"]
-- Order: any
-- Sample: [[3,4]]
-- Extended: [[3,4],[5,3]]

SELECT id, beds
FROM rooms
WHERE beds >= 3;
