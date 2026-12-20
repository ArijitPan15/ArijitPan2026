-- Task: Identify items without any dispatch
-- Columns: ["code"]
-- Order: any
-- Sample: [["Box"]]
-- Extended: [["Box"],["Tape"]]

SELECT code
FROM items i
WHERE NOT EXISTS (
    SELECT 1
    FROM moves
    WHERE item = i.id AND units < 0
);
