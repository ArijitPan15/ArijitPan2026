-- Task: List the biggest winning margins with tied fixtures
-- Columns: ["id","margin"]
-- Order: any
-- Sample: [[1,2],[6,2],[7,2]]
-- Extended: [[11,3]]

SELECT id, abs(hg - ag) AS margin
FROM games
WHERE abs(hg - ag) = (
    SELECT max(abs(hg - ag))
    FROM games
);
