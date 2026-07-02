USE mydb;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(100),
    role ENUM('ADMIN','WORKER'),
    status ENUM('ACTIVE','INACTIVE') DEFAULT 'ACTIVE'
);

INSERT INTO users (username, password, role)
VALUES
('admin', 'admin123', 'ADMIN'),
('worker1', 'worker123', 'WORKER'),
('worker2', 'worker123', 'WORKER'),
('worker3', 'worker123', 'WORKER'),
('worker4', 'worker123', 'WORKER'),
('worker5', 'worker123', 'WORKER');


SELECT * FROM users;

CREATE TABLE activity_log (

    id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(50),

    action VARCHAR(50),

    product_name VARCHAR(100),

    activity_time DATETIME DEFAULT CURRENT_TIMESTAMP

);
SHOW TABLES;
SELECT * FROM users;
SELECT * FROM product;
DESCRIBE product;
ALTER TABLE product
ADD COLUMN image_path VARCHAR(255);
DESCRIBE product;
SHOW TABLES;
SHOW TABLES;
SELECT 1;

USE mydb;
SHOW CREATE TABLE product;

USE mydb;
ALTER TABLE product
ADD COLUMN image_path VARCHAR(255) NULL;


DESCRIBE product;