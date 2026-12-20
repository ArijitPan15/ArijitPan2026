-- Task: Show all matches won by the away side
-- Columns: ["id","away"]
-- Order: any
-- Sample: [[6,"Blues"]]
-- Extended: [[6,"Blues"],[9,"Gold"]]

SELECT id, away
FROM games
WHERE ag > hg;
