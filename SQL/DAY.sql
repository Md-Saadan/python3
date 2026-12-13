-- Day 3
-- CREATE DATABASE IF NOT EXISTS Student_Management;
-- USE student_Management;
-- CREATE TABLE IF NOT EXISTS Students (
-- Student_Id INT PRIMARY KEY,
-- Student_Namm VARCHAR(100) NOT NULL,
-- AGE INT, City VARCHAR (50) NOT NULL,
-- Fees DECIMAL(10,2), admission_date DATE
-- );
SHOW TABLES;
CREATE TABLE IF NOT EXISTS Employee_Detail(
Emp_Id INT PRIMARY KEY AUTO_INCREMENT,
Emp_Name VARCHAR(50) NOT NULL,
Department VARCHAR(20) NOT NULL,
Salary Decimal(10,2) NOT NULL,
Joining_date DATE NOT NULL,
Mobile_no VARCHAR(14) NOT NULL,
Age INT CHECK(Age>=20 AND  Age<=55)
);
DESCRIBE Employee_detail;
-- INSERT RECORDS
INSERT INTO Employee_Datal(Emp_Name,Department,Salary,Joining_Date,Mobile_No,Age) VALUES("Aadil ","Account",6000'20263
