USE hr_analytics;

-- Q1: Overall KPIs
SELECT COUNT(*) AS total_employees,
       SUM(attrition_flag) AS employees_left,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct,
       ROUND(AVG(monthly_income), 0) AS avg_monthly_income,
       ROUND(AVG(job_satisfaction), 2) AS avg_job_satisfaction
FROM hr_clean;

-- Q2: Attrition by department
SELECT department, COUNT(*) AS employees,
       SUM(attrition_flag) AS left_count,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY department
ORDER BY attrition_rate_pct DESC;

-- Q3: Attrition by job role (top 5)
SELECT job_role, COUNT(*) AS employees,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY job_role
ORDER BY attrition_rate_pct DESC
LIMIT 5;

-- Q4: Overtime impact
SELECT overtime, COUNT(*) AS employees,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY overtime;

-- Q5: Job satisfaction impact
SELECT job_satisfaction, COUNT(*) AS employees,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY job_satisfaction
ORDER BY job_satisfaction;

-- Q6: Tenure group impact
SELECT tenure_group, COUNT(*) AS employees,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY tenure_group
ORDER BY attrition_rate_pct DESC;

-- Q7: Age group impact
SELECT age_group, COUNT(*) AS employees,
       ROUND(AVG(attrition_flag) * 100, 2) AS attrition_rate_pct
FROM hr_clean
GROUP BY age_group
ORDER BY age_group;

-- Q8: Income of leavers vs stayers
SELECT attrition, ROUND(AVG(monthly_income), 0) AS avg_income
FROM hr_clean
GROUP BY attrition;