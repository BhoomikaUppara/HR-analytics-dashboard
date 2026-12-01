CREATE DATABASE IF NOT EXISTS hr_analytics;
USE hr_analytics;

DROP TABLE IF EXISTS hr_clean;

CREATE TABLE hr_clean (
    employee_id VARCHAR(10),
    age INT,
    gender VARCHAR(10),
    department VARCHAR(50),
    job_role VARCHAR(50),
    education VARCHAR(20),
    monthly_income INT,
    overtime VARCHAR(5),
    job_satisfaction INT,
    performance_rating INT,
    distance_from_home INT,
    total_working_years INT,
    years_at_company INT,
    attrition VARCHAR(5),
    age_group VARCHAR(10),
    tenure_group VARCHAR(15),
    attrition_flag INT
);