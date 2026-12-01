# HR Analytics Dashboard

End-to-end HR attrition analysis using Python, SQL (MySQL) and Power BI.

## Business Problem
A company with ~1,500 employees wants to understand why employees leave and which groups are at highest risk, so HR can reduce attrition.

## Dataset
Simulated HR data generated with Python (pandas, numpy) for practice:
1,530 raw rows, with duplicates, missing values and inconsistent text added on purpose.

## Tools
Python (pandas) | MySQL | Power BI

## Project Structure
- python/ : data generation and cleaning scripts
- sql/ : table creation and analysis queries
- powerbi/ : dashboard file
- data/ : raw and clean data
- images/ : dashboard screenshots

## Data Cleaning
- Removed 30 duplicate rows (1,530 to 1,500)
- Filled 45 missing job satisfaction values (median) and 45 missing monthly income values (median by job role)
- Standardised department text (case, extra spaces)
- Added age group, tenure group and attrition flag columns

## Key KPIs
Total Employees 1,500 | Employees Left 215 | Attrition Rate 14.33% | Avg Monthly Income 65.55K

## Dashboard

### Page 1: Attrition Overview
![Dashboard Page 1](images/dashboard_page1.png)

### Page 2: What Drives Attrition
![Dashboard Page 2](images/dashboard_page2.png)

## Key Insights
- Overall attrition rate is 14.33% (215 of 1,500 employees).
- Employees working overtime leave at 24.94% vs 9.97% for others, about 2.5x higher.
- IT has the highest attrition among departments (18.54%), led by Data Analyst (21.84%) and System Admin (20.18%) roles.
- New joiners with 0-1 years of tenure have the highest attrition (19.84%) compared with 12-13% for other tenure groups.
- Employees with low job satisfaction (ratings 1-2) show 17.6-21.2% attrition vs 10-13% for ratings 3-4.
- Finance employees working overtime show the highest-risk combination (32.65%).
- Age and monthly income show little difference between leavers and stayers.

## Recommendations
- Reduce overtime, starting with IT and Finance.
- Improve onboarding and check-ins during the first year.
- Run satisfaction surveys and follow up on low scores.
- Review workload and career paths for Data Analyst and System Admin roles.

## Note
The dataset is simulated, so findings describe this dataset and not a real company.