"""
01_generate_data.py
Generates a simulated HR dataset (~1,500 employees) for attrition analysis.
Includes intentional data quality issues (missing values, inconsistent text,
duplicates) to practise data cleaning.
"""
import os
import numpy as np
import pandas as pd

np.random.seed(42)
n = 1500

departments = ["Sales", "Research & Development", "Human Resources", "IT", "Finance"]
roles = {
    "Sales": ["Sales Executive", "Sales Manager", "Business Development"],
    "Research & Development": ["Research Scientist", "Lab Technician", "Research Manager"],
    "Human Resources": ["HR Executive", "HR Manager", "Recruiter"],
    "IT": ["Software Engineer", "Data Analyst", "System Admin"],
    "Finance": ["Accountant", "Financial Analyst", "Finance Manager"],
}

dept = np.random.choice(departments, n, p=[0.28, 0.30, 0.10, 0.20, 0.12])
job_role = [np.random.choice(roles[d]) for d in dept]
age = np.random.randint(21, 58, n)
total_working_years = np.clip(age - 22 - np.random.randint(0, 5, n), 0, None)
years_at_company = np.minimum(total_working_years, np.random.randint(0, 15, n))
monthly_income = (np.random.randint(20000, 35000, n)
                  + total_working_years * 2500
                  + np.random.randint(-3000, 3000, n))
overtime = np.random.choice(["Yes", "No"], n, p=[0.28, 0.72])
job_satisfaction = np.random.choice([1, 2, 3, 4], n, p=[0.15, 0.20, 0.35, 0.30])

# Attrition depends on overtime, satisfaction, tenure and income
prob = (0.06
        + 0.15 * (overtime == "Yes")
        + 0.08 * (job_satisfaction <= 2)
        + 0.06 * (years_at_company < 2)
        + 0.04 * (monthly_income < 30000))
attrition = np.where(np.random.rand(n) < prob, "Yes", "No")

df = pd.DataFrame({
    "employee_id": [f"EMP-{i:04d}" for i in range(1, n + 1)],
    "age": age,
    "gender": np.random.choice(["Male", "Female"], n),
    "department": dept,
    "job_role": job_role,
    "education": np.random.choice(["High School", "Bachelors", "Masters", "PhD"], n, p=[0.1, 0.5, 0.35, 0.05]),
    "monthly_income": monthly_income,
    "overtime": overtime,
    "job_satisfaction": job_satisfaction.astype(float),
    "performance_rating": np.random.choice([1, 2, 3, 4], n, p=[0.02, 0.1, 0.6, 0.28]),
    "distance_from_home": np.random.randint(1, 30, n),
    "total_working_years": total_working_years,
    "years_at_company": years_at_company,
    "attrition": attrition,
})

# ---- Add messiness on purpose ----
# 1) Missing values
df.loc[df.sample(frac=0.03, random_state=1).index, "job_satisfaction"] = np.nan
df.loc[df.sample(frac=0.03, random_state=2).index, "monthly_income"] = np.nan

# 2) Inconsistent text in department
idx1 = df.sample(frac=0.05, random_state=3).index
df.loc[idx1, "department"] = df.loc[idx1, "department"].str.lower()
idx2 = df.sample(frac=0.03, random_state=4).index
df.loc[idx2, "department"] = df.loc[idx2, "department"].str.upper() + " "

# 3) Duplicate rows
df = pd.concat([df, df.sample(30, random_state=5)], ignore_index=True)

# Save
out_dir = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(out_dir, exist_ok=True)
df.to_csv(os.path.join(out_dir, "hr_raw.csv"), index=False)

print("Rows:", len(df))
print("Attrition rate:", round((df["attrition"] == "Yes").mean() * 100, 1), "%")
print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])
