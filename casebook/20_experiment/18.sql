-- Task: Show how many members in each variant returned after day zero following day-zero activity
-- Columns: ["variant","returned"]
-- Order: any
-- Sample: [["A",2],["B",2]]
-- Extended: [["A",2],["B",3]]

SELECT variant, count(*) AS returned
FROM members
WHERE id IN (
    SELECT member
    FROM actions
    GROUP BY member
    HAVING min(day) = 0 AND max(day) > 0
)
GROUP BY variant;
