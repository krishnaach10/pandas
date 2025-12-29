# Grouping in pandas
"""
syntax: .groupby("column_name")["column_name"].aggregation()
"""
import pandas as pd

data = {
    "Name" : ["Utsav", "Charchit", "Ayush","Shirish", "Avas", "Rohit"],
    "Age" : [21, 22, 21, 19, 22, 19],
    "salary" : [50000, 40000, 30000, 20000, 30000, 40000]
}

df = pd.DataFrame(data)
print(df)
# grouped by single column
# grouped = df.groupby("Age")["salary"].sum()
# grouped by multiple columns
grouped = df.groupby(["Name"]).sum()
print(grouped)