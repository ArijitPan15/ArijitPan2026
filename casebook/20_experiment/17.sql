-- Task: Find the first event type for every active member by action ID
-- Columns: ["member","event"]
-- Order: any
-- Sample: [[1,"view"],[2,"view"],[4,"view"],[5,"view"],[6,"view"],[7,"view"]]
-- Extended: [[1,"view"],[2,"view"],[4,"view"],[5,"view"],[6,"view"],[7,"view"],[9,"view"],[10,"view"]]

SELECT member, event
FROM actions
WHERE id IN (
    SELECT min(id)
    FROM actions
    GROUP BY member
);
