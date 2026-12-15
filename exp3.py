import pandas as pd

df = pd.read_csv("data.csv")
print(df)
# To print the column names of the DataFrame
print(df.columns)
# To print shape of the Dataset
print(df.shape)
# To display datatypes of each column
print(df.dtypes)
# To get data who belongs to department AIML
f1 = df[df["dept"] == "AIML"]
print(f1)
# To insert the data who belongs to department AIML into a new CSV file
f1.to_csv("AIML_Dept.csv", index=False)
    