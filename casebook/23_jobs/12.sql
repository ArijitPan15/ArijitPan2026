-- Task: Show current state for every task using its most recent attempt
-- Columns: ["task","state"]
-- Order: any
-- Sample: [["report","done"],["mail","done"],["clean","done"],["sync","running"],["export","queued"],["print","running"],["index","queued"]]
-- Extended: [["report","done"],["mail","done"],["clean","done"],["sync","running"],["export","queued"],["print","running"],["index","queued"],["bill","done"],["digest","queued"]]

SELECT task, state
FROM jobs
WHERE id IN (
    SELECT max(id)
    FROM jobs
    GROUP BY task
);
