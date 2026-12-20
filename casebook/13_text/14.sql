-- Task: Compute character counts for names excluding all spaces
-- Columns: ["id","letters"]
-- Order: any
-- Sample: [[1,6],[2,6],[3,5],[4,3],[5,6],[6,7]]
-- Extended: [[1,6],[2,6],[3,5],[4,3],[5,6],[6,7],[7,6],[8,3],[9,5]]

SELECT id, length(replace(name, ' ', '')) AS letters
FROM contacts;
