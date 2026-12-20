-- Task: Show a comma-separated list of alphabetized labels for each tagged issue
-- Columns: ["issue","labels"]
-- Order: any
-- Sample: [[1,"bug,urgent"],[2,"bug,ux"],[3,"bug,regression,urgent"],[4,"docs"],[5,"ux"],[7,"bug,regression"],[8,"help"]]
-- Extended: [[1,"bug,urgent"],[2,"bug,ux"],[3,"bug,regression,urgent"],[4,"docs"],[5,"ux"],[7,"bug,regression"],[8,"help"],[9,"docs"],[10,"bug,help"],[11,"regression,urgent"]]

SELECT issue, group_concat(label, ',') AS labels
FROM (
    SELECT issue, label
    FROM tags ORDER BY issue, label
)
GROUP BY issue;
