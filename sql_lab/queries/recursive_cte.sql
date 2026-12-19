-- Walk the Books category hierarchy using a recursive CTE.
-- Expected: [["Books",0],["Python",1],["Django",2]]

WITH RECURSIVE tree(id,name,depth) AS (SELECT id,name,0 FROM categories WHERE name='Books' UNION ALL SELECT c.id,c.name,t.depth+1 FROM categories c JOIN tree t ON c.parent_id=t.id) SELECT name,depth FROM tree ORDER BY depth,id;
