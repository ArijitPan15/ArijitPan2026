-- Shopping baskets
-- Prices are in rupees. Only paid orders generate revenue. Each row in lines represents one SKU in one order.

PRAGMA foreign_keys = ON;

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    buyer TEXT,
    state TEXT
);

INSERT INTO orders VALUES
    (1, 'Isha', 'paid'),
    (2, 'Dev', 'draft'),
    (3, 'Isha', 'paid'),
    (4, 'Jun', 'void'),
    (5, 'Dev', 'paid'),
    (6, 'Ari', 'draft');

CREATE TABLE lines (
    id INTEGER PRIMARY KEY,
    basket INTEGER REFERENCES orders(id),
    sku TEXT,
    qty INTEGER,
    price INTEGER
);

INSERT INTO lines VALUES
    (1, 1, 'mug', 2, 80),
    (2, 1, 'tea', 1, 150),
    (3, 2, 'pot', 1, 500),
    (4, 3, 'tea', 2, 140),
    (5, 3, 'bag', 1, 60),
    (6, 4, 'mug', 1, 80),
    (7, 5, 'bag', 3, 60),
    (8, 5, 'mug', 1, 90);
