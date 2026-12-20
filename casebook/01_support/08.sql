-- Task: Display every ticket with its owner or Queue
-- Columns: ["id","handler"]
-- Order: any
-- Sample: [[1,"Nia"],[2,"Uma"],[3,"Nia"],[4,"Ravi"],[5,"Queue"],[6,"Ravi"],[7,"Uma"],[8,"Nia"]]
-- Extended: [[1,"Nia"],[2,"Uma"],[3,"Nia"],[4,"Ravi"],[5,"Queue"],[6,"Ravi"],[7,"Uma"],[8,"Nia"],[9,"Kim"],[10,"Queue"],[11,"Leo"]]

SELECT t.id, coalesce(a.name, 'Queue') AS handler
FROM tickets t
LEFT JOIN agents a ON a.id = t.owner;
