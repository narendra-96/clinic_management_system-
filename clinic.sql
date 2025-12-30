CREATE DATABASE IF NOT EXISTS clinic_db;
USE clinic_db;

-- DOCTORS (LOGIN)
CREATE TABLE IF NOT EXISTS doctors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    specialization VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100)
);

-- PATIENTS
CREATE TABLE IF NOT EXISTS patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10)
);

-- TOKENS
CREATE TABLE IF NOT EXISTS tokens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    token_number INT,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);

-- PRESCRIPTIONS
CREATE TABLE IF NOT EXISTS prescriptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    details TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);

-- BILLING
CREATE TABLE IF NOT EXISTS billing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    amount DECIMAL(10,2),
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);

-- INSERT TEST DOCTOR
INSERT INTO doctors (name, specialization, email, password)
VALUES ('Dr Ravi', 'General', 'doctor@clinic.com', '123');
