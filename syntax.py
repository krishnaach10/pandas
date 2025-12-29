# Syntax used in pandas:
"""
To read a file in pandas:
pd.read_excel/csv/json("file name wiht their extension")
df.to_csv("output.csv", index = False)
df["columns_Name"] = data
df.insert(index, "columns_Name", inplace= True)
df.drop(columns=["columns_Name"], inplace= True)
df.loc[index, "column_name"] = "Data"
df[df["column_Name"]: conditons]
df["column_Name"]
df.isnull()
df.dropna(axis = , inplace=True)
df.fillna(value, inplace= True)
df["column_Name] = df["column_Name"].interpolate(method="method_name")
merged = pd.merge(df1, df2, on= "column_name", how="inner/outer/left/right")
pd.concate(df1,df2,axis=, ignore_index=)
df.groupby([columns1,columns].aggregation)
df.sort_values(by = ["columns_name"], ascending = True/False, inplace=True)
"""