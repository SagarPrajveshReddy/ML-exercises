import pandas as pd
df = pd.DataFrame({
    "empno":[101,102,103,104,105],
    "empname":["ram","sita","mohan","samyukta","prem"],
    "gender":["M","M","M","F","M"],
    "dept":["IT","AIML","AIML","IT","CSE"],
    "salary":[60000,36000,78000,90000,98000],
    "DOJ":pd.to_datetime(["2002-12-08","2003-09-23","2000-12-03","2007-06-08","2011-09-27"])
})
# 1)Filter employees of IT and female employees and salary >= 20000
f1 = df[(df["dept"] == "IT") & (df["gender"] == "F") & (df["salary"] >= 20000)]
print(f1)
# 2)filter the employees joining year is 2000
f2 = df[df["DOJ"].dt.year == 2000]
print(f2)
#3)With employee salary add 5000 for each employee and create a new column as total_salary
df["total_salary"] = df["salary"] + 5000
print(df)
