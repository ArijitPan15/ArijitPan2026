-- Task: List buyers with a draft order
-- Columns: ["buyer"]
-- Order: any
-- Sample: [["Dev"],["Ari"]]
-- Extended: [["Dev"],["Ari"],["Ama"]]

SELECT DISTINCT buyer
FROM orders
WHERE state = 'draft';
