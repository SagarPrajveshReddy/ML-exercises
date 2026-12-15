import pandas as pd
df = pd.DataFrame({
    "rollno":[101,102,103,104,105],
    "name":["ram","ravi","mohan","sagar","prem"],
    "dept":["IT","AIML","AIML","IT","CSE"],
    "mark":[60,36,78,90,98],
    "DOB":pd.to_datetime(["2002-12-08","2003-09-23","2009-12-03","2007-06-08","2011-09-27"])
})

print(df)
  # To print the first 3 rows of the DataFrame, you can use the `head()` method. Here is the code to do that:
print(df.head(3))
  # To print the last 3 rows of the DataFrame, you can use the `tail()` method. Here is the code to do that:
print(df.tail(3))
  # To print the "rollno" column of the DataFrame, you can use the following code:
print(df["rollno"])
  #  To print the "rollno","name","dept" column of the DataFrame, you can use the following code:
print(df[["rollno","name","dept"]])
  # To include the extra column "status" in the DataFrame, you can use the following code:
df["status"] = ["pass","fail","pass","pass","pass"]
print(df)
  # To add a new column "birthyear","birthmonth","birthday" to the DataFrame, you can use the following code:
df["birthyear"] = df["DOB"].dt.year
df["birthmonth"] = df["DOB"].dt.month
df["birthday"] = df["DOB"].dt.day
print(df)
  # Filter by row based on a condition :
f1 =df[df["dept"] == "AIML"]
print(f1)
  # Filter the record based on mark>=45:
f2 = df[df["mark"] >= 45]
print(f2)

# Filter the records based on multiple conditions:
f3 = df[(df["dept"] == "AIML") & (df["mark"] >= 45)]
print(f3)


