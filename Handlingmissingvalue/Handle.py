# Removing Missing value from Data set . To remove we use this function:
# .dropna(axis = 0/1 , inplace = True ) where 0 for rows and 1 for columns


import pandas as pd

data = {
    'Name' : ["Utsav", None, "Ashiyan", "sahas", "Adarsh", "Ayush", "Sudeep", "Baivabh"],
    'Age' : [20, None, 24, 21, 22, 23, 25, 23],
    'salary' : [50000, None, 30000, 20000, 25000, 35000, 45000, 55000],
    'performance_Score' : [90, None, 88, 80, 81, 89, 92, 95]
}  

df = pd.DataFrame(data)
print(df)
df.dropna(inplace= True)
print(df)