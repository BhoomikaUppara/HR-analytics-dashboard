"""
02_clean_data.py
Cleans the raw HR dataset and adds analysis columns.
Prints a cleaning log so every change is documented.
"""
import os
import pandas as pd

base = os.path.join(os.path.dirname(__file__), "..", "data")
df = pd.read_csv(os.path.join(base, "hr_raw.csv"))

log = []
log.append(f"Raw rows: {len(df)}")

# 1) Remove duplicates
before = len(df)
df = df.drop_duplicates()
log.append(f"Duplicate rows removed: {before - len(df)}")

# 2) Standardise department text
df["department"] = df["department"].str.strip().str.title()
df["department"] = df["department"].replace({"It": "IT"})
log.append(f"Departments after cleaning: {sorted(df['department'].unique())}")

# 3) Missing values
log.append(f"Missing job_satisfaction filled: {df['job_satisfaction'].isna().sum()}")
log.append(f"Missing monthly_income filled: {df['monthly_income'].isna().sum()}")
df["job_satisfaction"] = df["job_satisfaction"].fillna(df["job_satisfaction"].median()).astype(int)
df["monthly_income"] = df.groupby("job_role")["monthly_income"].transform(
    lambda s: s.fillna(s.median())
).round(0).astype(int)

# 4) New columns
df["age_group"] = pd.cut(df["age"], bins=[20, 30, 40, 50, 60],
                         labels=["21-30", "31-40", "41-50", "51-60"])
df["tenure_group"] = pd.cut(df["years_at_company"], bins=[-1, 1, 5, 10, 40],
                            labels=["0-1 yrs", "2-5 yrs", "6-10 yrs", "10+ yrs"])
df["attrition_flag"] = (df["attrition"] == "Yes").astype(int)

log.append(f"Clean rows: {len(df)}")
log.append(f"Remaining missing values: {int(df.isna().sum().sum())}")

df.to_csv(os.path.join(base, "hr_clean.csv"), index=False)

print("\n".join(log))