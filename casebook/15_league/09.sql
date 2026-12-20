-- Task: List the winning team for each decisive fixture
-- Columns: ["id","winner"]
-- Order: any
-- Sample: [[1,"Olives"],[3,"Reds"],[4,"Blues"],[6,"Blues"],[7,"Gold"]]
-- Extended: [[1,"Olives"],[3,"Reds"],[4,"Blues"],[6,"Blues"],[7,"Gold"],[9,"Gold"],[11,"Gold"]]

SELECT id, CASE WHEN hg > ag THEN home ELSE away END AS winner
FROM games
WHERE hg <> ag;
