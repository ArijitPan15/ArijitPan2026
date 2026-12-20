-- Task: List readings warmer than the average across all other valid observations at that site
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[5],[6],[8]]
-- Extended: [[1],[3],[5],[6],[8],[14]]

SELECT id
FROM readings a
WHERE temp > (
    SELECT avg(b.temp)
    FROM readings b
    WHERE b.site = a.site AND b.id <> a.id
);
