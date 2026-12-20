-- Task: Find each site's hottest readings with ties
-- Columns: ["id"]
-- Order: any
-- Sample: [[5],[8]]
-- Extended: [[5],[8],[14]]

SELECT id
FROM readings r
WHERE temp = (
    SELECT max(temp)
    FROM readings
    WHERE site = r.site
);
