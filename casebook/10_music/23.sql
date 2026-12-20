-- Task: Show artists whose entire catalogue has at least one complete play
-- Columns: ["artist"]
-- Order: any
-- Sample: [["Ace"]]
-- Extended: [["Ace"],["Dev"]]

SELECT artist
FROM tracks t
GROUP BY artist
HAVING min(EXISTS (
    SELECT 1
    FROM plays
    WHERE track = t.id AND seconds >= t.length
)) = 1;
