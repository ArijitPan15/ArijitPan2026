-- Directory cleanup
-- Contacts are synthetic. A null handle is missing. Some names have leading or trailing spaces and handle case varies.

PRAGMA foreign_keys = ON;

CREATE TABLE contacts (
    id INTEGER PRIMARY KEY,
    name TEXT,
    handle TEXT,
    city TEXT,
    joined TEXT
);

INSERT INTO contacts VALUES
    (1, ' Ria Das', 'rdas@EXAMPLE.org', 'Pune', '2025-01-12'),
    (2, 'RIA das ', 'RDAS@example.org', 'pune', '2025-02-14'),
    (3, 'Jay Li', 'jay@demo.test', 'Delhi', '2024-12-01'),
    (4, 'Max', NULL, 'Kolkata', '2025-02-28'),
    (5, 'Dee Roy', 'dee+lab@demo.test', 'Kolkata', '2025-03-01'),
    (6, 'Ajay Mal', 'ajay@sample.org', 'PUNE', '2024-02-29');
