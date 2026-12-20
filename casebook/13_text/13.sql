-- Task: Extract the first word of each trimmed name including single-word names
-- Columns: ["id","first_word"]
-- Order: any
-- Sample: [[1,"Ria"],[2,"RIA"],[3,"Jay"],[4,"Max"],[5,"Dee"],[6,"Ajay"]]
-- Extended: [[1,"Ria"],[2,"RIA"],[3,"Jay"],[4,"Max"],[5,"Dee"],[6,"Ajay"],[7,"Kim"],[8,"Jin"],[9,"Jay"]]

SELECT id, substr(trim(name), 1, instr(trim(name)||' ', ' ')-1) AS first_word
FROM contacts;
