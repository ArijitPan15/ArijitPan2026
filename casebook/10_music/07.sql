-- Task: List never-started tracks including tracks with only zero-second plays
-- Columns: ["song"]
-- Order: any
-- Sample: [["Glow"],["Moon"]]
-- Extended: [["Moon"]]

SELECT song
FROM tracks
WHERE id NOT IN (
    SELECT track
    FROM plays
    WHERE seconds > 0
);
