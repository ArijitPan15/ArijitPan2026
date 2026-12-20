-- Task: Create identifiers with prefix C and four zero-padded digits
-- Columns: ["contact_key"]
-- Order: any
-- Sample: [["C0001"],["C0002"],["C0003"],["C0004"],["C0005"],["C0006"]]
-- Extended: [["C0001"],["C0002"],["C0003"],["C0004"],["C0005"],["C0006"],["C0007"],["C0008"],["C0009"]]

SELECT printf('C%04d', id) AS contact_key
FROM contacts;
