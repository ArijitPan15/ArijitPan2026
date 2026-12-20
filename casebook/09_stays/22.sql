-- Task: Return the cheapest room per kind, lowest ID if tied
-- Columns: ["id","kind"]
-- Order: any
-- Sample: [[1,"twin"],[3,"suite"],[4,"single"]]
-- Extended: [[1,"twin"],[4,"single"],[5,"suite"]]

SELECT id, kind
FROM rooms r
WHERE id = (
    SELECT id
    FROM rooms
    WHERE kind = r.kind ORDER BY rate, id
    LIMIT 1
);
