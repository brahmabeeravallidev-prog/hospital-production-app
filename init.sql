CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    bill_amount INT

);
INSERT INTO patients (name, department, bill_amount)
VALUES
('Ravi', 'Cardiology', 12000),
('Priya', 'Neurology', 15000),
('Kiran', 'Orthopedics', 1800);
