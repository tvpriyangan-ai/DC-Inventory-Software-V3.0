
-- ===========================================
-- DC STOCK MANAGER PRO V2
-- Database Upgrade Script
-- ===========================================

USE mydb;

-- Create category column if it does not exist
ALTER TABLE product
ADD COLUMN category VARCHAR(100) NULL AFTER id;

-- Rename stock column if your table still uses 'stock'
-- (Ignore this if you already have stock_count)
-- ALTER TABLE product CHANGE stock stock_count INT NOT NULL;

-- Create table if it does not exist
CREATE TABLE IF NOT EXISTS product (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100),
    product_name VARCHAR(200) NOT NULL,
    `condition` VARCHAR(30) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_count INT NOT NULL,
    created_by VARCHAR(100) NOT NULL
);

-- Sample Categories
UPDATE product SET category='CCTV'
WHERE category IS NULL;

-- Performance Indexes
CREATE INDEX idx_product_name ON product(product_name);
CREATE INDEX idx_category ON product(category);

-- Check Result
DESCRIBE product;

SELECT * FROM product;
