-- Task: Find the most recent result for each club as W, D or L
-- Columns: ["team","result"]
-- Order: any
-- Sample: [["Blues","D"],["Gold","W"],["Olives","D"],["Reds","L"]]
-- Extended: [["Blues","L"],["Gold","W"],["Olives","L"],["Reds","D"]]

WITH r AS (
    SELECT home AS team, id, hg - ag AS d
    FROM games
    UNION ALL SELECT away, id, ag - hg
    FROM games
), last_game AS (
    SELECT team, d, row_number() OVER (PARTITION BY team ORDER BY id DESC) AS rn
    FROM r
)
SELECT team, CASE WHEN d > 0 THEN 'W' WHEN d < 0 THEN 'L' ELSE 'D' END AS result
FROM last_game
WHERE rn = 1;
