-- Task: Match assigned tickets to agent names
-- Columns: ["id","name"]
-- Order: any
-- Sample: [[1,"Nia"],[2,"Uma"],[3,"Nia"],[4,"Ravi"],[6,"Ravi"],[7,"Uma"],[8,"Nia"]]
-- Extended: [[1,"Nia"],[2,"Uma"],[3,"Nia"],[4,"Ravi"],[6,"Ravi"],[7,"Uma"],[8,"Nia"],[9,"Kim"],[11,"Leo"]]

SELECT t.id, a.name
FROM tickets t
JOIN agents a ON a.id = t.owner;
