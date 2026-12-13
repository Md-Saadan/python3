-- SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS Ecommerce;
USe Ecommerce;

-- create customer table 
CREATE TABLE IF NOT EXISTS Customer(
cus_id INT AUTO_INCREMENT PRIMARY KEY,
cust_name VARCHAR(50) NOT NULL,
gender VARCHAR(30) CHECK (gender IN ('Male','Female')),
email VARCHAR(50) NOT NULL,
historys VARCHAR(40)
);

-- create order table;
CREATE TABLE IF NOT EXISTS orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
product_id INT NOT NULL,
qty SMALLINT NOT NULL,
order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- create products table
CREATE TABLE IF NOT EXISTS products(
product_id INT AUTO_INCREMENT PRIMARY KEY,
product_name VARCHAR(50) NOT NULL,
category VARCHAR(50) NOT NULL,
price DECIMAL(8,2) NOT NULL,
stock_qty SMALLINT
);
 
SHOW TABLES;
DESCRIBE Customer;
INSERT INTO Customer(cust_name,gender,email,historys) VALUES('Rahul','Male','rahul@gmail.com','Eletronic');