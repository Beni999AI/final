-- Table for managing administrative access
CREATE TABLE users (
    id INTEGER PRIMARY KEY,            -- SQLite auto-increments this by default
    username TEXT NOT NULL UNIQUE,     -- Ensures usernames cannot be repeated
    hash TEXT NOT NULL                 -- Stores the hashed password
);

-- Table for current inventory
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,     -- Stores price with 2 decimal places
    quantity INTEGER NOT NULL DEFAULT 0
);

-- Table for sales history
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY, 
    product_id INTEGER NOT NULL,
    quantity_sold INTEGER NOT NULL,
    total_price DECIMAL(10, 2) NOT NULL,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- Automatically sets the time of sale
    FOREIGN KEY (product_id) REFERENCES products(id)
);
