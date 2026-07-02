USE dc_stock_v2;

CREATE TABLE product (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    product_name VARCHAR(200) NOT NULL,
    `condition` VARCHAR(20) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_count INT NOT NULL DEFAULT 0,
    created_by VARCHAR(50) NOT NULL,
    image_path VARCHAR(255)
);
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL
);

INSERT INTO users(username,password,role)
VALUES ('admin','admin123','ADMIN');

CREATE TABLE activity_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    activity TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

SHOW TABLES;