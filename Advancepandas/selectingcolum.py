"""
syntax = df["column_name"] for selecting column
"""
import pandas as pd
data = {
    'Name' : ["Utsav", None, "Ashiyan", "sahas", "Adarsh", "Ayush", "Sudeep", "Baivabh"],
    'Age' : [20, 25, 24, 21, 22, 23, None, 23],
    'salary' : [50000, 40000, 30000, 20000, 25000, 35000, 45000, 55000],
    'performance_Score' : [90, 88, 82, 80, 81, 89, 92, 95]
}  

df = pd.DataFrame(data)
# print(df)

print(df.isnull().sum())

df.loc[1,"Name"] = "parbar"
df.loc[6,"Age"] = 24
print(df)
print(df.isnull().sum())

