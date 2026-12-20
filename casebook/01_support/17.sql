-- Task: Classify each ticket as waiting, active or done
-- Columns: ["id","stage"]
-- Order: any
-- Sample: [[1,"done"],[2,"done"],[3,"active"],[4,"waiting"],[5,"waiting"],[6,"done"],[7,"done"],[8,"active"]]
-- Extended: [[1,"done"],[2,"done"],[3,"active"],[4,"waiting"],[5,"waiting"],[6,"done"],[7,"done"],[8,"active"],[9,"done"],[10,"waiting"],[11,"active"]]

SELECT id, CASE WHEN finish IS NOT NULL THEN 'done' WHEN reply IS NULL THEN 'waiting' ELSE 'active' END AS stage
FROM tickets;
