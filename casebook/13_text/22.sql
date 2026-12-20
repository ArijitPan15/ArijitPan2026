-- Task: Show elapsed whole days from joining to 2025-06-01
-- Columns: ["id","age_days"]
-- Order: any
-- Sample: [[1,140],[2,107],[3,182],[4,93],[5,92],[6,458]]
-- Extended: [[1,140],[2,107],[3,182],[4,93],[5,92],[6,458],[7,59],[8,55],[9,17]]

SELECT id, cast(julianday('2025-06-01')-julianday(joined) AS integer) AS age_days
FROM contacts;
