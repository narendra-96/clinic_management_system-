CREATE DATABASE clinic_management_db;
USE clinic_management_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(100),
    role VARCHAR(50)
);

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10)
);

CREATE TABLE tokens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    token_number INT,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);

CREATE TABLE prescriptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    details TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);

CREATE TABLE billing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    amount DECIMAL(10,2),
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);
