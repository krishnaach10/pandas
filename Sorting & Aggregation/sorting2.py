# Sorting the data
# sorting the data in one columns
# syntax : df.sort_values(by = "column_Name", True/false, inplace = True) True of sorting data in asscending order False for desending order.

import pandas as pd

data = {
    "Name" : ["Utsav", "Charchit", "Ayush"],
    "Age" : [21, 22, 20],
    "salary" : [50000, 40000, 30000]
}

df = pd.DataFrame(data)
print(df)
# sorting the data in Descending order
df.sort_values(by= ["Age", "salary"], ascending= True, inplace=True)
print(df)