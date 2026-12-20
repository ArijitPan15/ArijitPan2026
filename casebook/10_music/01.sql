-- Task: List songs under three minutes
-- Columns: ["song"]
-- Order: any
-- Sample: [["Low"],["Moon"]]
-- Extended: [["Low"],["Moon"]]

SELECT song
FROM tracks
WHERE length < 180;
