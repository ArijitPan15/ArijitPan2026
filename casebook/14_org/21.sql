-- Task: Build slash-separated paths of names from the root to each employee
-- Columns: ["id","path"]
-- Order: any
-- Sample: [[1,"Maya"],[2,"Maya/Kai"],[3,"Maya/Paz"],[5,"Maya/Kai/Ian"],[4,"Maya/Kai/Mia"],[6,"Maya/Paz/Ben"],[8,"Maya/Paz/Rae"],[7,"Maya/Kai/Mia/Lila"]]
-- Extended: [[1,"Maya"],[2,"Maya/Kai"],[3,"Maya/Paz"],[5,"Maya/Kai/Ian"],[4,"Maya/Kai/Mia"],[6,"Maya/Paz/Ben"],[8,"Maya/Paz/Rae"],[11,"Maya/Kai/Mia/Jon"],[7,"Maya/Kai/Mia/Lila"],[10,"Maya/Paz/Rae/Sia"],[9,"Maya/Paz/Rae/Sid"]]

WITH RECURSIVE paths(id, path) AS (
    SELECT id, name
    FROM staff
    WHERE boss IS NULL
    UNION ALL SELECT s.id, p.path||'/'||s.name
    FROM staff s
    JOIN paths p ON s.boss = p.id
)
SELECT id, path
FROM paths;
