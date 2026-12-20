-- Task: Return subscription IDs priced above the minimum for their tier
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[6],[7]]
-- Extended: [[4],[6],[7],[8],[10]]

SELECT id
FROM subs s
WHERE fee > (
    SELECT min(fee)
    FROM subs
    WHERE tier = s.tier
);
