-- Task: Return each block of free seats as row, start and length
-- Columns: ["aisle","start","length"]
-- Order: any
-- Sample: [["A",2,2],["A",6,1],["B",1,3],["B",5,1]]
-- Extended: [["A",2,2],["A",6,1],["B",1,3],["B",5,1],["C",6,1]]

WITH blocks AS (
    SELECT aisle, pos, pos - row_number() OVER (PARTITION BY aisle ORDER BY pos) AS grp
    FROM seats
    WHERE customer IS NULL
)
SELECT aisle, min(pos) AS start, count(*) AS length
FROM blocks
GROUP BY aisle, grp;
