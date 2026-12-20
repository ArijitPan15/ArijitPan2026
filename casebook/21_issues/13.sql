-- Task: Return issues whose label set includes every label on issue 1
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[3]]
-- Extended: [[1],[3]]

SELECT id
FROM issues i
WHERE NOT EXISTS (
    SELECT label
    FROM tags
    WHERE issue = 1
    EXCEPT SELECT label
    FROM tags
    WHERE issue = i.id
);
